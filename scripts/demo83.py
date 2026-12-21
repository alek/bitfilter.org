# Demonstrations for article 6.10 (site operators against AI crawlers and agents). Three parts, all cached in demo83_cache/:
#  1. robots.txt survey: how the 1,000 most popular sites (Tranco list) address AI crawlers and agents. Fetches only
#     /robots.txt, once per site, with a neutral User-Agent, 8 at a time, 10 s timeout.
#  2. Can a training pipeline tell tarpit babble from prose? Real pages are excerpts of public-domain novels;
#     tarpit pages are word-level Markov chains of order 1-3 (the Nepenthes/iocaine technique) and text sampled
#     from a small language model (the AI Labyrinth idea: plausible, irrelevant prose). Detectors: Gopher-style
#     quality rules, gzip ratio, GPT-2 perplexity, and 8-gram overlap with the public corpus the babble came from.
#  3. Slow-drip tarpits against a crawler scheduler: a discrete-event model of how much crawl throughput a share of
#     tarpit hosts removes, under different crawler timeouts and per-host connection caps, and what the sites pay.
# Run: python3 scripts/demo83.py  (about 10 minutes on first run; GPT-2 and SmolLM2-135M from the local HF cache).
import os, sys, re, io, json, csv, gzip, time, math, random, zipfile, statistics, urllib.request, urllib.robotparser
import concurrent.futures as cf
HERE = os.path.dirname(os.path.abspath(__file__)); C = os.path.join(HERE, 'demo83_cache'); os.makedirs(C, exist_ok=True)
OUT = os.path.join(HERE, 'demo83_out.json')
out = json.load(open(OUT)) if os.path.exists(OUT) else {}
T0 = time.time()
UA = 'bitfilter-research-robots-survey/1.0 (+https://bitfilter.org/)'

# ------------------------------------------------------------------ 1. robots.txt survey
AGENTS = {   # token: (operator, purpose as the operator documents it)
 'GPTBot': ('OpenAI', 'training'), 'ClaudeBot': ('Anthropic', 'training'), 'CCBot': ('Common Crawl', 'training'),
 'Google-Extended': ('Google', 'training'), 'Applebot-Extended': ('Apple', 'training'),
 'meta-externalagent': ('Meta', 'training'), 'Bytespider': ('ByteDance', 'training'), 'anthropic-ai': ('Anthropic (old token)', 'training'),
 'cohere-ai': ('Cohere', 'training'), 'Amazonbot': ('Amazon', 'mixed'), 'PerplexityBot': ('Perplexity', 'search'),
 'OAI-SearchBot': ('OpenAI', 'search'), 'Claude-SearchBot': ('Anthropic', 'search'), 'ChatGPT-User': ('OpenAI', 'user agent'),
 'Claude-User': ('Anthropic', 'user agent'), 'Perplexity-User': ('Perplexity', 'user agent'), 'Googlebot': ('Google', 'search'),
 'Bingbot': ('Microsoft', 'search')}

def fetch_robots(domain):
    p = os.path.join(C, 'robots', domain.replace('/', '_') + '.txt')
    if os.path.exists(p): return domain, json.load(open(p))
    r = {'status': None, 'text': ''}
    for url in (f'https://{domain}/robots.txt', f'https://www.{domain}/robots.txt'):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=10) as f:
                body = f.read(512 * 1024)
                r = {'status': f.status, 'text': body.decode('utf-8', 'replace'), 'url': f.geturl()}
                break
        except urllib.error.HTTPError as e: r = {'status': e.code, 'text': ''}
        except Exception as e: r = {'status': 'error', 'text': '', 'err': type(e).__name__}
        if r['status'] in (401, 403, 404, 410): break
    json.dump(r, open(p, 'w'))
    return domain, r

def robots_survey(n=1000):
    os.makedirs(os.path.join(C, 'robots'), exist_ok=True)
    with zipfile.ZipFile(os.path.join(C, 'tranco.zip')) as z:
        rows = list(csv.reader(io.TextIOWrapper(z.open('top-1m.csv'))))[:n]
    domains = [d for _, d in rows]
    with cf.ThreadPoolExecutor(8) as ex: res = dict(ex.map(fetch_robots, domains))
    ok = {d: r for d, r in res.items() if r['status'] == 200 and 'user-agent' in r['text'].lower()}
    stats = {'domains': len(domains), 'fetched_ok': len(ok), 'tranco_list': 'LGNZ4'}
    per = {}
    for tok in AGENTS:
        named = blocked = 0
        for d, r in ok.items():
            txt = r['text']
            if re.search(r'(?im)^\s*user-agent\s*:\s*' + re.escape(tok) + r'\s*$', txt): named += 1
            rp = urllib.robotparser.RobotFileParser(); rp.parse(txt.splitlines())
            if not rp.can_fetch(tok, f'https://{d}/') : blocked += 1
        per[tok] = {'named': named, 'blocked_root': blocked}
    # wildcard group disallowing everything
    wild = sum(1 for d, r in ok.items() if not _can(r['text'], 'SomeNewCrawler', d))
    any_ai = sum(1 for d, r in ok.items() if any(not _can(r['text'], t, d) for t, (_, pur) in AGENTS.items() if pur == 'training'))
    sig = sum(1 for r in ok.values() if re.search(r'(?im)^\s*content-signal\s*:', r['text']))
    usage = sum(1 for r in ok.values() if re.search(r'(?im)^\s*content-usage\s*:', r['text']))
    llms = sum(1 for r in ok.values() if 'llms.txt' in r['text'].lower())
    aitrain_words = sum(1 for r in ok.values() if re.search(r'(?i)\b(ai|artificial intelligence|machine learning|llm)\b', ' '.join(l for l in r['text'].splitlines() if l.strip().startswith('#'))))
    # training crawlers blocked while a user-triggered agent of the same operator is allowed
    split = sum(1 for d, r in ok.items() if not _can(r['text'], 'GPTBot', d) and _can(r['text'], 'ChatGPT-User', d))
    # by rank band
    bands = {}
    for lo, hi in ((1, 100), (101, 250), (251, 500), (501, 1000)):
        ds = [d for i, d in enumerate(domains, 1) if lo <= i <= hi and d in ok]
        bands[f'{lo}-{hi}'] = {'ok': len(ds), 'gptbot_blocked': sum(1 for d in ds if not _can(ok[d]['text'], 'GPTBot', d)),
                               'any_training_blocked': sum(1 for d in ds if any(not _can(ok[d]['text'], t, d) for t, (_, pur) in AGENTS.items() if pur == 'training'))}
    sizes = sorted(len(r['text']) for r in ok.values())
    stats.update({'per_agent': per, 'wildcard_blocks_unknown': wild, 'any_training_blocked': any_ai, 'content_signal': sig,
                  'content_usage': usage, 'mentions_llms_txt': llms, 'ai_in_comments': aitrain_words,
                  'gptbot_blocked_chatgpt_user_allowed': split, 'bands': bands, 'median_bytes': sizes[len(sizes) // 2],
                  'status_counts': _counts([str(r['status']) for r in res.values()])})
    return stats

def _can(txt, agent, d):
    rp = urllib.robotparser.RobotFileParser(); rp.parse(txt.splitlines()); return rp.can_fetch(agent, f'https://{d}/')
def _counts(xs):
    o = {}
    for x in xs: o[x] = o.get(x, 0) + 1
    return o

# ------------------------------------------------------------------ 2. babble versus prose
BOOKS_REAL = {1342: 'Pride and Prejudice', 84: 'Frankenstein', 98: 'A Tale of Two Cities', 2701: 'Moby-Dick'}
BOOKS_SRC = {11: "Alice's Adventures in Wonderland", 1661: 'The Adventures of Sherlock Holmes', 345: 'Dracula', 174: 'The Picture of Dorian Gray'}
def gutenberg(i):
    p = os.path.join(C, f'pg{i}.txt')
    if not os.path.exists(p):
        u = f'https://www.gutenberg.org/cache/epub/{i}/pg{i}.txt'
        open(p, 'wb').write(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': UA}), timeout=60).read()); time.sleep(2)
    t = open(p, encoding='utf-8', errors='replace').read()
    a = t.find('*** START'); b = t.find('*** END')
    t = t[t.find('\n', a) + 1:b] if a >= 0 and b > a else t
    return re.sub(r'\s+', ' ', t).strip()

def pages_from(text, n, words=300, rng=None):
    w = text.split(); out = []
    starts = sorted(rng.sample(range(2000, len(w) - words - 1), n))
    for s in starts: out.append(' '.join(w[s:s + words]))
    return out

def markov(text, order, n, words=300, rng=None):
    w = text.split(); table = {}
    for i in range(len(w) - order):
        table.setdefault(tuple(w[i:i + order]), []).append(w[i + order])
    keys = list(table); out = []
    for _ in range(n):
        st = list(rng.choice(keys)); seq = list(st)
        while len(seq) < words:
            nxt = table.get(tuple(seq[-order:]))
            if not nxt: seq += list(rng.choice(keys)); continue
            seq.append(rng.choice(nxt))
        out.append(' '.join(seq[:words]))
    return out

STOP = {'the', 'be', 'to', 'of', 'and', 'that', 'have', 'with'}
def gopher_ok(t):
    w = t.split(); n = len(w)
    if not 50 <= n <= 100000: return False
    ml = sum(len(x) for x in w) / n
    if not 3 <= ml <= 10: return False
    if (t.count('#') + t.count('...') + t.count('…')) / n > 0.1: return False
    if sum(1 for x in w if re.search('[A-Za-z]', x)) / n < 0.8: return False
    if len(STOP & {x.lower().strip('.,;:!?"\'') for x in w}) < 2: return False
    return True
def gz(t): b = t.encode(); return len(gzip.compress(b)) / len(b)
def shingles(t, k=8):
    w = [x.lower().strip('.,;:!?"\'()') for x in t.split()]
    return {' '.join(w[i:i + k]) for i in range(len(w) - k + 1)}

def auroc(pos, neg):   # P(score(pos) > score(neg)); pos = babble
    allv = sorted([(v, 1) for v in pos] + [(v, 0) for v in neg]); r = 0; ranks = {}
    i = 0
    while i < len(allv):
        j = i
        while j < len(allv) and allv[j][0] == allv[i][0]: j += 1
        avg = (i + j + 1) / 2
        for k in range(i, j): ranks.setdefault(k, avg)
        i = j
    sp = sum(ranks[k] for k, (_, y) in enumerate(allv) if y == 1)
    return (sp - len(pos) * (len(pos) + 1) / 2) / (len(pos) * len(neg))
def tpr_at(pos, neg, fpr=0.01):
    thr = sorted(neg)[int(math.ceil((1 - fpr) * len(neg))) - 1]
    return sum(1 for v in pos if v > thr) / len(pos)

def babble_experiment(n=120):
    rng = random.Random(610)
    real_text = {k: gutenberg(k) for k in BOOKS_REAL}; src_text = ' '.join(gutenberg(k) for k in BOOKS_SRC)
    real = [p for k in BOOKS_REAL for p in pages_from(real_text[k], n // 4, rng=rng)]
    sets = {'markov1': markov(src_text, 1, n, rng=rng), 'markov2': markov(src_text, 2, n, rng=rng), 'markov3': markov(src_text, 3, n, rng=rng)}
    os.environ['USE_TF'] = '0'
    import torch
    from transformers import AutoTokenizer, AutoModelForCausalLM
    dev = 'mps' if torch.backends.mps.is_available() else 'cpu'
    # LLM "labyrinth" pages: continuations sampled from SmolLM2-135M, prompted with the first sentence of a page
    lp = os.path.join(C, 'llm_pages.json')
    if os.path.exists(lp): sets['llm'] = json.load(open(lp))
    else:
        tk = AutoTokenizer.from_pretrained('HuggingFaceTB/SmolLM2-135M'); m = AutoModelForCausalLM.from_pretrained('HuggingFaceTB/SmolLM2-135M', torch_dtype=torch.float32).to('cpu').eval()   # sampling on MPS produced NaNs
        torch.manual_seed(610); llm = []
        prompts = pages_from(src_text, n, words=20, rng=rng)
        for i in range(0, n, 8):
            batch = prompts[i:i + 8]; tk.pad_token = tk.eos_token; tk.padding_side = 'left'
            enc = tk(batch, return_tensors='pt', padding=True)
            with torch.no_grad():
                g = m.generate(**enc, max_new_tokens=420, do_sample=True, top_p=0.95, temperature=1.0, pad_token_id=tk.eos_token_id)
            for row in g: llm.append(' '.join(tk.decode(row, skip_special_tokens=True).split()[:300]))
        json.dump(llm, open(lp, 'w')); sets['llm'] = llm; del m
    # GPT-2 perplexity (a stand-in for the perplexity filters of CCNet-style pipelines)
    tk = AutoTokenizer.from_pretrained('gpt2'); m = AutoModelForCausalLM.from_pretrained('gpt2').to(dev).eval()
    def ppl(t):
        ids = tk(t, return_tensors='pt').input_ids[:, :512].to(dev)
        with torch.no_grad(): return math.exp(m(ids, labels=ids).loss.item())
    pc = os.path.join(C, 'ppl.json'); cache = json.load(open(pc)) if os.path.exists(pc) else {}
    def P(t):
        k = str(hash(t) & 0xffffffffffff)
        if k not in cache: cache[k] = ppl(t)
        return cache[k]
    src_sh = shingles(src_text)
    feats = lambda ps: {'gopher_pass': [gopher_ok(p) for p in ps], 'gzip': [gz(p) for p in ps], 'ppl': [P(p) for p in ps],
                        'overlap8': [len(shingles(p) & src_sh) / max(1, len(shingles(p))) for p in ps]}
    F = {'real': feats(real)}
    for k, ps in sets.items(): F[k] = feats(ps)
    json.dump(cache, open(pc, 'w'))
    res = {'n_real': len(real), 'n_each': n, 'words': 300, 'real_books': list(BOOKS_REAL.values()), 'source_books': list(BOOKS_SRC.values())}
    for k in ['real'] + list(sets):
        f = F[k]
        res[k] = {'gopher_pass': sum(f['gopher_pass']) / len(f['gopher_pass']), 'gzip_median': statistics.median(f['gzip']),
                  'ppl_median': statistics.median(f['ppl']), 'overlap8_median': statistics.median(f['overlap8'])}
        if k != 'real':
            res[k]['auroc'] = {'gzip_low': auroc([-x for x in f['gzip']], [-x for x in F['real']['gzip']]),
                               'ppl_high': auroc(f['ppl'], F['real']['ppl']), 'overlap8': auroc(f['overlap8'], F['real']['overlap8'])}
            res[k]['tpr_at_1pct_fpr'] = {'ppl_high': tpr_at(f['ppl'], F['real']['ppl']), 'overlap8': tpr_at(f['overlap8'], F['real']['overlap8'])}
    res['ppl_values'] = {k: sorted(F[k]['ppl']) for k in F}
    res['samples'] = {k: sets[k][0][:260] for k in sets}
    return res

# ------------------------------------------------------------------ 3. tarpits against a crawler scheduler
import heapq, collections
def crawl(policy, design, f, T, S=200, H=2000, k=2, horizon=3600.0, normal=0.4, seed=610):
    # Discrete-event model. S connection slots; H hosts, a share f of them tarpits. A normal host has 2,000 pages,
    # each fetch takes `normal` seconds and reveals one new page of the same host. A tarpit page reveals ten new
    # tarpit pages. A 'fast maze' tarpit answers in 0.05 s; a 'slow drip' tarpit trickles bytes and holds the
    # connection until the crawler's timeout T (at most 600 s).
    # Policies: 'naive' = one global first-in-first-out frontier, no per-host limits;
    # 'polite' = round-robin over hosts with at most k connections per host (Mercator-style back queues);
    # 'page_budget' = polite plus at most 1,000 pages per host per crawl;
    # 'time_budget' = polite plus at most 400 s of connection time per host (1,000 normal fetches' worth).
    rng = random.Random(seed)
    tar = set(rng.sample(range(H), max(1, int(round(f * H))))) if f > 0 else set()
    left = [10 ** 9 if h in tar else 2000 for h in range(H)]
    known = [1] * H      # discovered, unfetched URLs per host
    inflight = [0] * H; fetched = [0] * H; used = [0.0] * H
    rr = collections.deque(range(H)); rng.shuffle(rr)
    fifo = collections.deque(rr)
    def eligible(h):
        if known[h] <= 0 or inflight[h] >= k: return False
        if policy in ('page_budget', 'time_budget') and fetched[h] + inflight[h] >= 1000: return False
        if policy == 'time_budget' and used[h] >= 400.0: return False
        return True
    def dur(h):
        if h not in tar: return normal
        return 0.05 if design == 'fast_maze' else min(T, 600.0)
    ev = []; real = trap = 0; trap_slot = 0.0
    def launch(t, h):
        d = dur(h); inflight[h] += 1; known[h] -= 1; heapq.heappush(ev, (t + d, h, d))
    def start(t):
        if policy == 'naive':
            if not fifo: return False
            launch(t, fifo.popleft()); return True
        for _ in range(len(rr)):
            h = rr[0]; rr.rotate(-1)
            if eligible(h): launch(t, h); return True
        return False
    for _ in range(S): start(0.0)
    while ev:
        t, h, d = heapq.heappop(ev)
        if t > horizon: break
        inflight[h] -= 1; fetched[h] += 1; used[h] += d
        new = 10 if h in tar else (1 if fetched[h] + known[h] < left[h] else 0)
        known[h] += new
        if policy == 'naive': fifo.extend([h] * new)
        if h in tar: trap += 1; trap_slot += d
        else: real += 1
        start(t)
    return {'real_pages': real, 'trap_pages': trap, 'trap_share_of_slot_time': round(trap_slot / (S * horizon), 4),
            'site_socket_seconds': round(trap_slot), 'trap_share_of_pages': round(trap / max(1, real + trap), 4)}

def tarpit_model():
    res = {'setup': {'slots': 200, 'hosts': 2000, 'per_host_connections': 2, 'horizon_s': 3600, 'normal_fetch_s': 0.4,
                     'normal_host_pages': 2000, 'page_budget': 1000, 'time_budget_s': 400, 'maze_links_per_page': 10}}
    res['clean'] = {p: crawl(p, 'fast_maze', 0.0, 60) for p in ('naive', 'polite', 'page_budget', 'time_budget')}
    for design in ('fast_maze', 'slow_drip'):
        for f in (0.005, 0.02, 0.05):
            for T in ((60,) if design == 'fast_maze' else (10, 60, 300)):
                for policy in ('naive', 'polite', 'page_budget', 'time_budget'):
                    res[f'{design}|{f}|{T}|{policy}'] = crawl(policy, design, f, T)
    return res

if __name__ == '__main__':
    if 'robots' not in out:
        out['robots'] = robots_survey(); json.dump(out, open(OUT, 'w'), indent=1)
        print('robots', json.dumps(out['robots'])[:1500])
    if 'babble' not in out:
        out['babble'] = babble_experiment(); json.dump(out, open(OUT, 'w'), indent=1)
    print('babble', json.dumps({k: v for k, v in out['babble'].items() if k not in ('ppl_values', 'samples')}, indent=1))
    out['tarpit'] = tarpit_model()
    out['seconds'] = round(time.time() - T0 + out.get('seconds', 0), 1)
    json.dump(out, open(OUT, 'w'), indent=1)
    print('done', out['seconds'])
