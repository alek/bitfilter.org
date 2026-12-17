# Demonstrations for article 5.01 (obfuscation, steganography and adversarial resistance to AI).
# Illustrative and defensive only: everything runs on a public-domain novel and on models trained here.
#   (a) a green-list watermark on a word-level bigram model, detection by z-score, and how
#       detection decays when a fraction of words is resampled without the key ("paraphrase").
#   (b) canaries (copyright traps): a small character-level GRU trained on the novel with
#       random 5-digit canaries inserted 1, 4, 16 or 64 times; exposure (Carlini et al. 2019).
#   (c) a model of a crawler tarpit on one's own site: wasted fetches, coverage and server cost
#       for crawlers that respect robots.txt, ignore it, or guard against traps.
#   (d) proof-of-work arithmetic for Anubis-style challenges, from a local SHA-256 hash rate.
#   (e) OpenAlex counts per year for research phrases (no email sent; cached).
# Usage: python3 scripts/demo61.py CORPUS.txt   (writes scripts/demo61_out.json)
import sys, os, re, json, math, random, time, hashlib, collections, urllib.request, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = f'{HERE}/demo61_out.json'
R = json.load(open(OUT)) if os.path.exists(OUT) else {}
text = open(sys.argv[1], encoding='utf-8').read()
s, e = text.find('Chapter I.'), text.find('*** END OF THE PROJECT')
text = text[s:e] if s > 0 and e > 0 else text
words = re.findall(r"[a-z']+|[.,;!?]", text.lower())

# (a) watermark ---------------------------------------------------------------------------
def part_a():
    V = [w for w, _ in collections.Counter(words).most_common(3000)]
    idx = {w: i for i, w in enumerate(V)}
    seq = [idx.get(w, -1) for w in words]
    big = collections.defaultdict(collections.Counter)
    for x, y in zip(seq, seq[1:]):
        if x >= 0 and y >= 0: big[x][y] += 1
    uni = collections.Counter(i for i in seq if i >= 0)
    import numpy as np
    n = len(V); unip = np.array([uni[i] for i in range(n)], float); unip /= unip.sum()
    def probs(prev):
        c = big.get(prev)
        p = 0.05 * unip.copy()
        if c:
            k = np.fromiter(c.keys(), int); v = np.fromiter(c.values(), float)
            p[k] += v / v.sum() * 0.95
        else: p = unip.copy()
        return p / p.sum()
    GAMMA = 0.25
    def green(prev, key):
        rng = np.random.default_rng((prev * 1000003 + key) % (2**32))
        g = np.zeros(n, bool); g[rng.permutation(n)[:int(GAMMA * n)]] = True
        return g
    def gen(T, delta, key, rng):
        out = [idx['.']]
        for _ in range(T):
            p = probs(out[-1])
            if delta:
                lg = np.log(p) + delta * green(out[-1], key); p = np.exp(lg - lg.max()); p /= p.sum()
            out.append(int(rng.choice(n, p=p)))
        return out
    def z(tokens, key):
        G = sum(green(a, key)[b] for a, b in zip(tokens, tokens[1:])); T = len(tokens) - 1
        return (G - GAMMA * T) / math.sqrt(T * GAMMA * (1 - GAMMA))
    def resample(tokens, frac, rng):  # an unkeyed rewrite of a fraction of positions
        t = list(tokens)
        for i in range(1, len(t)):
            if rng.random() < frac: t[i] = int(rng.choice(n, p=probs(t[i - 1])))
        return t
    rng = np.random.default_rng(61); KEY = 4242; T = 200; N = 40
    res = {'gamma': GAMMA, 'tokens': T, 'texts': N, 'vocab': n, 'threshold': 4.0, 'by_delta': {}, 'paraphrase': {}}
    human = [seq[i:i + T + 1] for i in range(1000, 1000 + 400 * N, 400)]
    human = [[x if x >= 0 else idx['.'] for x in h_] for h_ in human]
    zh = [z(h_, KEY) for h_ in human]
    res['human'] = {'mean_z': float(np.mean(zh)), 'max_z': float(np.max(zh)), 'flagged': int(sum(v > 4 for v in zh))}
    for delta in (0.0, 1.0, 2.0, 4.0):
        texts = [gen(T, delta, KEY, rng) for _ in range(N)]
        zs = [z(t, KEY) for t in texts]
        # quality cost: mean log-probability per token under the unwatermarked model
        lp = float(np.mean([np.mean([math.log(probs(a)[b]) for a, b in zip(t, t[1:])]) for t in texts]))
        res['by_delta'][str(delta)] = {'mean_z': float(np.mean(zs)), 'detected': int(sum(v > 4 for v in zs)), 'logprob': lp,
                                      'sample': ' '.join(V[i] for i in texts[0][1:40])}
        if delta == 2.0:
            for frac in (0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6):
                zz = [z(resample(t, frac, rng), KEY) for t in texts]
                res['paraphrase'][str(frac)] = {'mean_z': float(np.mean(zz)), 'detected': int(sum(v > 4 for v in zz))}
        print('delta', delta, res['by_delta'][str(delta)]['mean_z'], res['by_delta'][str(delta)]['detected'], flush=True)
    R['watermark'] = res

# (b) canaries -----------------------------------------------------------------------------
def part_b():
    import torch, torch.nn as nn
    os.environ.setdefault('PYTORCH_ENABLE_MPS_FALLBACK', '1')
    dev = 'mps' if torch.backends.mps.is_available() else 'cpu'
    body = re.sub(r'\s+', ' ', text)[:400000]
    rng = random.Random(13)
    reps = [0, 1, 4, 16, 64]
    canaries = {r: ''.join(rng.choice('0123456789') for _ in range(5)) for r in reps}
    PRE = 'my locker code is '
    sents = body.split('. ')
    for r in reps:
        for _ in range(r):
            k = rng.randrange(len(sents)); sents.insert(k, PRE + canaries[r])
    corpus = '. '.join(sents)
    chars = sorted(set(corpus)); ci = {c: i for i, c in enumerate(chars)}
    data = torch.tensor([ci[c] for c in corpus], dtype=torch.long)
    class M(nn.Module):
        def __init__(s, v, h=384):
            super().__init__(); s.e = nn.Embedding(v, 64); s.g = nn.GRU(64, h, 2, batch_first=True); s.o = nn.Linear(h, v)
        def forward(s, x, hs=None):
            y, hs = s.g(s.e(x), hs); return s.o(y), hs
    out = {'reps': reps, 'prefix': PRE, 'space': 10 ** 5, 'runs': []}
    for seed, steps in ((1, 2500), (2, 2500)):
        torch.manual_seed(seed)
        m = M(len(chars)).to(dev); opt = torch.optim.Adam(m.parameters(), 3e-3)
        L, B = 128, 64; t0 = time.time()
        for step in range(steps):
            ix = torch.randint(0, len(data) - L - 1, (B,))
            x = torch.stack([data[i:i + L] for i in ix]).to(dev); y = torch.stack([data[i + 1:i + L + 1] for i in ix]).to(dev)
            lo, _ = m(x); loss = nn.functional.cross_entropy(lo.reshape(-1, len(chars)), y.reshape(-1))
            opt.zero_grad(); loss.backward(); opt.step()
            if step % 500 == 0: print('seed', seed, 'step', step, round(loss.item(), 3), round(time.time() - t0), flush=True)
        m.eval()
        with torch.no_grad():
            p = torch.tensor([[ci[c] for c in '. ' + PRE]], device=dev)
            lo, hs = m(p)
            # log-probabilities of all 10^5 digit strings, level by level
            dig = torch.tensor([ci[d] for d in '0123456789'], device=dev)
            lp = torch.log_softmax(lo[:, -1], -1)[:, dig]            # (1,10)
            tot = lp.reshape(-1); H = hs.repeat(1, 10, 1); last = dig.clone()
            for lvl in range(4):
                lo2, H = m(last.reshape(-1, 1), H)
                lp2 = torch.log_softmax(lo2[:, -1], -1)[:, dig]      # (k,10)
                tot = (tot.reshape(-1, 1) + lp2).reshape(-1)
                H = H.repeat_interleave(10, dim=1); last = dig.repeat(tot.numel() // 10)
            tot = tot.cpu()
        run = {'seed': seed, 'final_loss': round(loss.item(), 3), 'seconds': round(time.time() - t0), 'canaries': {}}
        for r in reps:
            v = tot[int(canaries[r])]; rank = int((tot > v).sum()) + 1
            run['canaries'][str(r)] = {'rank': rank, 'exposure': round(math.log2(10 ** 5) - math.log2(rank), 2)}
        # greedy completion: does the model emit the most repeated canary verbatim?
        with torch.no_grad():
            x = torch.tensor([[ci[c] for c in '. ' + PRE]], device=dev); s_ = ''
            lo, hs = m(x)
            for _ in range(5):
                c = int(lo[0, -1].argmax()); s_ += chars[c]; lo, hs = m(torch.tensor([[c]], device=dev), hs)
        run['greedy'] = s_
        out['runs'].append(run); print(run, flush=True)
    out['canaries'] = canaries
    R['canary'] = out

# (c) tarpit model -----------------------------------------------------------------------------
def part_c():
    rnd = random.Random(7)
    NREAL, OUTD = 2000, 6
    links = {i: rnd.sample(range(NREAL), OUTD) for i in range(NREAL)}
    trap_pages = set(rnd.sample(range(NREAL), 40))       # 2% of real pages carry one hidden trap link
    COST_STATIC, COST_GEN = 1.0, 3.0                     # generated pages cost more to serve (relative)
    def crawl(kind, budget=20000):
        seen, q, fetched, real, gen, cost = set(), collections.deque([('r', 0)]), 0, 0, 0, 0.0
        depth_gen = {}
        while q and fetched < budget:
            node = q.popleft() if kind != 'dfs' else q.pop()
            if node in seen: continue
            seen.add(node); fetched += 1
            if node[0] == 'r':
                real += 1; cost += COST_STATIC
                out = [('r', j) for j in links[node[1]]]
                if node[1] in trap_pages and kind != 'robots': out.append(('g', (node[1],)))
            else:
                gen += 1; cost += COST_GEN
                path = node[1]
                if kind == 'guarded' and len(path) >= 3: continue   # depth cap inside unfamiliar URL patterns
                out = [('g', path + (k,)) for k in range(5)]
            q.extend(o for o in out if o not in seen)
        return {'fetched': fetched, 'real_pages': real, 'real_coverage': round(real / NREAL, 3), 'generated_pages': gen,
                'wasted_share': round(gen / max(fetched, 1), 3), 'server_cost': round(cost), 'static_only_cost': NREAL * COST_STATIC}
    R['tarpit'] = {'real_pages': NREAL, 'trap_pages': len(trap_pages), 'cost_static': COST_STATIC, 'cost_generated': COST_GEN,
                   'budget': 20000, 'crawlers': {k: crawl(k) for k in ('robots', 'bfs', 'dfs', 'guarded')}}
    print(R['tarpit'], flush=True)

# (d) proof of work -------------------------------------------------------------------------------
def part_d():
    n, t0 = 0, time.time()
    while time.time() - t0 < 2.0:
        for i in range(10000): hashlib.sha256(b'challenge-%d' % (n + i)).digest()
        n += 10000
    rate = n / (time.time() - t0)
    rows = []
    for d in (3, 4, 5, 6):
        exp = 16 ** d
        rows.append({'difficulty_hex_zeros': d, 'expected_hashes': exp, 'seconds_one_core': round(exp / rate, 3),
                     'core_hours_per_million_pages': round(exp / rate * 1e6 / 3600, 1)})
    R['pow'] = {'hash_rate_python_one_core': round(rate), 'rows': rows}
    print(R['pow'], flush=True)

# (e) OpenAlex --------------------------------------------------------------------------------------
def part_e():
    cache = f'{HERE}/demo61_openalex.json'
    C = json.load(open(cache)) if os.path.exists(cache) else {}
    phrases = ['data poisoning', 'adversarial examples', 'unlearnable examples', 'text watermarking', 'LLM watermark',
               'prompt injection', 'web crawler robots.txt', 'linguistic steganography', 'anti-facial recognition', 'membership inference']
    for ph in phrases:
        if ph in C: continue
        url = 'https://api.openalex.org/works?' + urllib.parse.urlencode({'filter': f'title_and_abstract.search:"{ph}",publication_year:2014-2026', 'group_by': 'publication_year'})
        for attempt in range(4):
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'bitfilter-research'}), timeout=30) as r:
                    g = json.load(r)['group_by']; C[ph] = {x['key']: x['count'] for x in g}; break
            except Exception as ex:
                print('openalex', ph, ex, flush=True); time.sleep(8 * (attempt + 1))
        json.dump(C, open(cache, 'w'), indent=1); time.sleep(1.5)
    R['openalex'] = C

for name in (sys.argv[2:] or ['a', 'b', 'c', 'd', 'e']):
    {'a': part_a, 'b': part_b, 'c': part_c, 'd': part_d, 'e': part_e}[name]()
    json.dump(R, open(OUT, 'w'), indent=1)
print('done')
