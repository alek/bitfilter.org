# Demonstrations for article 4.02 (epistemic analytics over prompts, caches and model knowledge).
# Sections: openalex (research counts), mooncake (popularity index from hashed KV-cache blocks),
# cachefrag (what task type a cached fragment reveals, by layer, on Qwen2.5-0.5B),
# popqa (demand vs knowledge: Wikipedia pageviews vs a local model's accuracy and consistency).
# Usage: python3 demo50.py SECTION [SECTION...]. Results merge into demo50_out.json.
# Inputs live in their own scratch directories (MC, POPQA below), downloaded as data.
import sys, os, json, math, time, collections, random, urllib.request, urllib.parse
# Keep transformers from importing TensorFlow (its import deadlocks on this machine) and from calling the Hub.
os.environ.update(USE_TF='0', USE_FLAX='0', TRANSFORMERS_NO_TF='1', HF_HUB_OFFLINE='1', TOKENIZERS_PARALLELISM='false')
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = f'{HERE}/demo50_out.json'
SCR = '/private/tmp/claude-501/-Users-alek-apps-bitfilter-zine/a2792fa4-57e1-4754-8710-9ae4565caaa5/scratchpad'
MC = f'{SCR}/mc50'; POPQA = f'{SCR}/popqa50/test.tsv'
UA = 'bitfilter-demo/1.0 (research script)'

def load():
    return json.load(open(OUT)) if os.path.exists(OUT) else {}
def save(k, v):
    d = load(); d[k] = v; json.dump(d, open(OUT, 'w'), indent=1)

def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    return json.load(urllib.request.urlopen(req, timeout=60))

# ---------------------------------------------------------------- research counts
def openalex():
    qs = {'KV cache': '"KV cache"', 'Prefix or prompt caching': '"prefix caching" OR "prompt caching"',
          'Embedding or prompt inversion': '"embedding inversion" OR "prompt inversion" OR "language model inversion"',
          'Google Trends': '"Google Trends"', 'Generative engine optimization': '"generative engine optimization"',
          'Chatbot usage logs': '"chatbot conversations" OR "user-LLM conversations" OR "LLM usage logs"'}
    res = {}
    for name, q in qs.items():
        url = ('https://api.openalex.org/works?filter=title_and_abstract.search:' + urllib.parse.quote(q) +
               ',publication_year:2019-2026&group_by=publication_year')
        g = get(url); time.sleep(1)
        res[name] = {x['key']: x['count'] for x in g['group_by']}
    save('openalex', res); print(json.dumps(res, indent=1))

# ---------------------------------------------------------------- popularity from hashed blocks
def mooncake():
    import numpy as np
    res = {}
    for wl in ('conversation', 'toolagent'):
        R = [json.loads(l) for l in open(f'{MC}/{wl}_trace.jsonl')]
        R.sort(key=lambda r: r['timestamp'])
        overlap = None
        if wl == 'toolagent':
            # Observation: the requests under root block 0 in this file match conversation-trace requests
            # one-for-one by (input_length, output_length); analyze the remaining tool/agent requests only.
            A = collections.Counter((json.loads(l)['input_length'], json.loads(l)['output_length']) for l in open(f'{MC}/conversation_trace.jsonl'))
            B = collections.Counter((r['input_length'], r['output_length']) for r in R if r['hash_ids'][0] == 0)
            overlap = {'root0_requests': sum(B.values()), 'matching_conversation_lengths': sum((A & B).values())}
            R = [r for r in R if r['hash_ids'][0] != 0]
        cnt = collections.Counter(); first = {}
        hits = 0; total = 0; seen = set(); hit_tokens = 0; in_tokens = 0
        depth_of = {}
        for r in R:
            ids = r['hash_ids']; total += len(ids); in_tokens += r['input_length']
            pref = 0
            for i, b in enumerate(ids):
                cnt[b] += 1; depth_of[b] = i
                if b in seen and pref == i: pref += 1
                seen.add(b)
            hits += pref; hit_tokens += min(pref * 512, r['input_length'])
        c = np.array(sorted(cnt.values(), reverse=True), dtype=float)
        reuse = c - 1; reuse_total = reuse.sum()
        top10 = reuse[:max(1, len(c) // 10)].sum() / reuse_total
        top1 = reuse[:max(1, len(c) // 100)].sum() / reuse_total
        # Zipf exponent: log-log fit of rank-frequency over blocks seen at least twice
        m = c >= 2; rk = np.arange(1, len(c) + 1)[m]
        s = -np.polyfit(np.log(rk), np.log(c[m]), 1)[0]
        # Trends-style publication thresholds on prefixes (a block id identifies its whole prefix)
        thr = {}
        for k in (2, 10, 50, 100):
            surv = c[c >= k]
            thr[k] = {'prefixes': int(len(surv)), 'share_of_block_occurrences': float(surv.sum() / c.sum())}
        # Depth: popularity by block position
        dep = collections.defaultdict(list)
        for b, n in cnt.items(): dep[depth_of[b]].append(n)
        depth = {d: {'blocks': len(v), 'reused_share': float(np.mean([n > 1 for n in v])), 'max': int(max(v))}
                 for d, v in sorted(dep.items()) if d in (0, 1, 2, 4, 8, 16, 32)}
        # Time series: 12 five-minute windows; top prefixes by count, with a rising/falling index
        W = 12; dur = R[-1]['timestamp'] + 1
        ts = collections.defaultdict(lambda: [0] * W)
        for r in R:
            w = min(W - 1, int(r['timestamp'] * W / dur))
            for b in r['hash_ids']: ts[b][w] += 1
        top = [b for b, _ in cnt.most_common(400)]
        # skip the shared depth-0 system-prompt-like blocks to find movers at depth >= 1
        movers = []
        for b in top:
            v = ts[b]
            if depth_of[b] < 1 or sum(v) < 50: continue
            a1, a2 = sum(v[:6]), sum(v[6:])
            movers.append((b, depth_of[b], sum(v), (a2 - a1) / (a2 + a1), v))
        rising = sorted(movers, key=lambda x: -x[3])[:3]; falling = sorted(movers, key=lambda x: x[3])[:3]
        # Indexed 0-100 like Trends for the top 5 non-root prefixes
        idx = []
        for b, d, n, ch, v in sorted(movers, key=lambda x: -x[2])[:5]:
            mx = max(v); idx.append({'depth': d, 'n': n, 'index': [round(100 * x / mx) for x in v]})
        # Differentially private release of depth-d prefix histograms (each request contributes one count)
        rng = np.random.default_rng(0)
        dp = {}
        for d in (1, 3):
            h = collections.Counter(r['hash_ids'][d] for r in R if len(r['hash_ids']) > d)
            keys = [k for k, _ in h.most_common()]
            true = np.array([h[k] for k in keys], float)
            out = {}
            for eps in (1.0, 0.1):
                agree = []; kept = []
                for trial in range(50):
                    noisy = true + rng.laplace(0, 1 / eps, len(true))
                    # partition selection: release only noisy counts above a threshold (delta ~ 1e-6)
                    T = 1 + math.log(1 / (2 * 1e-6)) / eps
                    rel = [keys[i] for i in np.argsort(-noisy) if noisy[i] > T]
                    kept.append(len(rel))
                    top_true = set(keys[:10]); top_rel = set(rel[:10])
                    agree.append(len(top_true & top_rel) / 10)
                out[str(eps)] = {'threshold': round(T, 1), 'released_mean': float(np.mean(kept)), 'top10_overlap': float(np.mean(agree))}
            dp[d] = {'distinct_prefixes': len(keys), 'requests': int(true.sum()), 'over_threshold_true': {}, 'release': out}
        # Sessions: chained hashes mean a depth-1 block fixes the whole start of a request, so requests
        # sharing their first two blocks are (almost certainly) turns of one conversation or one template.
        roots = collections.Counter(r['hash_ids'][0] for r in R)
        d1 = sorted(collections.Counter(tuple(r['hash_ids'][:2]) for r in R if len(r['hash_ids']) > 1).values(), reverse=True)
        pub = sum(sum(1 for b in r['hash_ids'] if cnt[b] >= 50) for r in R)
        # Template series: distinct (deduplicated) series of the most-used prefixes beyond the root
        seen_series = set(); templ = []
        for b, n in cnt.most_common(2000):
            v = tuple(ts[b])
            if depth_of[b] < 1 or n < 50 or v in seen_series: continue
            seen_series.add(v); mx = max(v)
            templ.append({'depth': depth_of[b], 'n': n, 'index': [round(100 * x / mx) for x in v]})
        sessions = {'roots': len(roots), 'root_counts': [n for _, n in roots.most_common(4)], 'groups': len(d1),
                    'top_groups': d1[:6], 'groups_ge10': sum(x >= 10 for x in d1), 'single': sum(x == 1 for x in d1),
                    'public_block_share': pub / c.sum(), 'templates': templ[:6]}
        res[wl] = {'requests': len(R), 'overlap': overlap, 'sessions': sessions, 'minutes': round(dur / 60000, 1), 'block_occurrences': int(c.sum()), 'distinct_blocks': len(c),
                   'prefix_hit_block_share': hits / total, 'prefix_hit_token_share': hit_tokens / in_tokens,
                   'top10pct_reuse_share': float(top10), 'top1pct_reuse_share': float(top1), 'zipf_s': float(s),
                   'max_count': int(c[0]), 'thresholds': thr, 'depth': depth, 'trend_index': idx,
                   'rising': [(d, n, round(ch, 2), v) for b, d, n, ch, v in rising],
                   'falling': [(d, n, round(ch, 2), v) for b, d, n, ch, v in falling], 'dp': dp}
        print(wl, json.dumps({k: v for k, v in res[wl].items() if k not in ('trend_index',)}, default=str)[:1500])
    save('mooncake', res)

# ---------------------------------------------------------------- what a cached fragment reveals
def cachefrag():
    import numpy as np, torch
    from transformers import AutoTokenizer, AutoModelForCausalLM
    from sklearn.linear_model import LogisticRegression
    from sklearn.model_selection import cross_val_score
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    from sklearn.feature_extraction.text import CountVectorizer
    import glob
    path = glob.glob(os.path.expanduser('~/.cache/huggingface/hub/datasets--databricks--databricks-dolly-15k/snapshots/*/databricks-dolly-15k.jsonl'))[0]
    rows = [json.loads(l) for l in open(path)]
    name = 'Qwen/Qwen2.5-0.5B'
    tok = AutoTokenizer.from_pretrained(name)
    model = AutoModelForCausalLM.from_pretrained(name, dtype=torch.float32).eval()
    random.seed(0)
    by = collections.defaultdict(list)
    for r in rows:
        ids = tok(r['instruction'])['input_ids']
        if 16 <= len(ids) <= 64: by[r['category']].append(ids)
    cats = sorted(by); N = 120
    data = []
    for ci, c in enumerate(cats):
        random.shuffle(by[c]); data += [(ids, ci) for ids in by[c][:N]]
    L = model.config.num_hidden_layers; F = 8  # fragment = last 8 tokens of the prompt
    feats = {l: [] for l in range(L)}; qfeats = {l: [] for l in range(L)}; nfeats = {l: [] for l in range(L)}
    frag_text = []; full_text = []; y = []
    def q4(x):  # symmetric per-row 4-bit quantization
        s = x.abs().amax(-1, keepdim=True) / 7 + 1e-8
        return (x / s).round().clamp(-8, 7) * s
    g = torch.Generator().manual_seed(0)
    t0 = time.time()
    with torch.no_grad():
        for ids, ci in data:
            out = model(torch.tensor([ids]), use_cache=True)
            pkv = out.past_key_values
            for l in range(L):
                k = pkv.layers[l].keys[0] if hasattr(pkv, 'layers') else pkv.key_cache[l][0]
                v = pkv.layers[l].values[0] if hasattr(pkv, 'layers') else pkv.value_cache[l][0]
                kv = torch.cat([k[:, -F:, :], v[:, -F:, :]], 0)  # (2*heads, F, d)
                feats[l].append(kv.mean(1).flatten().numpy())
                qfeats[l].append(q4(kv).mean(1).flatten().numpy())
                sd = kv.std(-1, keepdim=True)
                nfeats[l].append((kv + torch.randn(kv.shape, generator=g) * sd).mean(1).flatten().numpy())
            frag_text.append(' '.join(map(str, ids[-F:]))); full_text.append(' '.join(map(str, ids))); y.append(ci)
    y = np.array(y)
    clf = lambda: make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000, C=0.1))
    def cv(X): return float(cross_val_score(clf(), np.array(X), y, cv=5).mean())
    bow = lambda T: CountVectorizer(token_pattern=r'\S+').fit_transform(T).toarray()
    res = {'model': name, 'categories': cats, 'per_category': N, 'fragment_tokens': F, 'layers': L,
           'chance': 1 / len(cats), 'frag_tokens_bow': cv(bow(frag_text)), 'full_prompt_bow': cv(bow(full_text)),
           'by_layer': {}}
    for l in range(L):
        res['by_layer'][l] = {'kv': cv(feats[l]), 'int4': cv(qfeats[l]), 'noise1x': cv(nfeats[l])}
        print(l, res['by_layer'][l], flush=True)
    res['seconds'] = round(time.time() - t0)
    print(json.dumps({k: v for k, v in res.items() if k != 'by_layer'}))
    save('cachefrag', res)

# ---------------------------------------------------------------- demand vs knowledge
def norm(s):
    import re
    return re.sub(r'[^a-z0-9 ]', ' ', s.lower()).split()
def popqa():
    import csv, numpy as np, torch
    from transformers import AutoTokenizer, AutoModelForCausalLM
    rows = list(csv.DictReader(open(POPQA), delimiter='\t'))
    random.seed(1)
    pick = []
    for prop in ('capital', 'author', 'director', 'country'):
        rs = [r for r in rows if r['prop'] == prop and int(r['s_pop']) > 0]
        rs.sort(key=lambda r: int(r['s_pop']))
        # stratify: 30 per property across the popularity range (equal steps in rank)
        step = len(rs) / 30
        pick += [rs[int(i * step + random.random() * step)] for i in range(30)]
    # Fresh demand: Wikipedia pageviews (all-access, user agents) for the 12 months to November 2026
    pv_cache = f'{SCR}/popqa50/pageviews.json'
    pv = json.load(open(pv_cache)) if os.path.exists(pv_cache) else {}
    for r in pick:
        t = r['s_wiki_title']
        if t in pv: continue
        url = ('https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia/all-access/user/' +
               urllib.parse.quote(t.replace(' ', '_'), safe='') + '/monthly/2025120100/2026113000')
        try: pv[t] = sum(x['views'] for x in get(url)['items'])
        except Exception as e:
            pv[t] = None
            if getattr(e, 'code', None) == 429: print('pageviews: rate-limited, using PopQA popularity only'); break
        time.sleep(2)
    json.dump(pv, open(pv_cache, 'w'))
    name = 'Qwen/Qwen2.5-1.5B-Instruct'
    tok = AutoTokenizer.from_pretrained(name)
    dev = 'mps' if torch.backends.mps.is_available() else 'cpu'
    model = AutoModelForCausalLM.from_pretrained(name, dtype=torch.float16).to(dev).eval()
    torch.manual_seed(0)
    def ask(q, sample):
        msgs = [{'role': 'system', 'content': 'Answer with a short name or phrase only.'}, {'role': 'user', 'content': q}]
        x = tok.apply_chat_template(msgs, add_generation_prompt=True, return_tensors='pt').to(dev)
        kw = dict(do_sample=True, temperature=0.8, top_p=0.95) if sample else dict(do_sample=False)
        o = model.generate(x, max_new_tokens=16, pad_token_id=tok.eos_token_id, **kw)
        return tok.decode(o[0, x.shape[1]:], skip_special_tokens=True).strip()
    def correct(ans, poss):
        a = ' ' + ' '.join(norm(ans)) + ' '
        return any(' ' + ' '.join(norm(p)) + ' ' in a for p in poss if norm(p))
    out = []; t0 = time.time()
    for r in pick:
        poss = json.loads(r['possible_answers'])
        g = ask(r['question'], False)
        smp = [ask(r['question'], True) for _ in range(5)]
        key = lambda s: ' '.join(norm(s))[:40]
        cons = collections.Counter(key(s) for s in smp + [g]).most_common(1)[0][1] / 6
        out.append({'prop': r['prop'], 'subj': r['subj'], 'title': r['s_wiki_title'], 's_pop': int(r['s_pop']),
                    'pv12': pv.get(r['s_wiki_title']), 'answer': g, 'correct': correct(g, poss),
                    'sample_correct': sum(correct(s, poss) for s in smp) / 5, 'consistency': cons})
        print(len(out), r['prop'], r['subj'], int(r['s_pop']), pv.get(r['s_wiki_title']), '|', g, out[-1]['correct'], round(cons, 2), flush=True)
    # Summaries by demand tercile. Demand is PopQA's s_pop (monthly pageviews, 2022); 2026 pageviews,
    # where the API answered, are used only to check that popularity is stable.
    for o in out: o['demand'] = o['s_pop']  # one consistent measure; 2026 pageviews only for the drift check
    valid = out
    pvs = sorted(o['demand'] for o in valid)
    cuts = [pvs[len(pvs) // 3], pvs[2 * len(pvs) // 3]]
    terc = {}
    for i, lab in enumerate(('low', 'mid', 'high')):
        grp = [o for o in valid if (i == 0 and o['demand'] < cuts[0]) or (i == 1 and cuts[0] <= o['demand'] < cuts[1]) or (i == 2 and o['demand'] >= cuts[1])]
        terc[lab] = {'n': len(grp), 'median_demand': int(np.median([o['demand'] for o in grp])), 'acc': float(np.mean([o['correct'] for o in grp])),
                     'consistency': float(np.mean([o['consistency'] for o in grp]))}
    from scipy.stats import spearmanr
    both = [o for o in out if o['pv12']]
    rho = float(spearmanr(np.log10([o['s_pop'] for o in both]), np.log10([o['pv12'] for o in both]))[0]) if len(both) > 5 else None
    cons = np.array([o['consistency'] for o in out]); corr = np.array([o['correct'] for o in out])
    res = {'model': name, 'n': len(out), 'with_pageviews': len(both), 'terciles': terc,
           'rho_pop2022_pv2026': rho, 'rho_demand_correct': float(spearmanr([o['demand'] for o in out], [o['correct'] for o in out])[0]),
           'acc_overall': float(corr.mean()),
           'acc_if_consistent': float(corr[cons >= 5 / 6].mean()) if (cons >= 5 / 6).any() else None,
           'acc_if_inconsistent': float(corr[cons <= 0.5].mean()) if (cons <= 0.5).any() else None,
           'share_consistent': float((cons >= 5 / 6).mean()), 'share_inconsistent': float((cons <= 0.5).mean()),
           'by_prop': {p: float(np.mean([o['correct'] for o in out if o['prop'] == p])) for p in ('capital', 'author', 'director', 'country')},
           'hotspots': sorted([o for o in valid if not o['correct'] and o['consistency'] >= 5 / 6], key=lambda o: -o['demand'])[:8],
           'rows': out, 'seconds': round(time.time() - t0)}
    print(json.dumps({k: v for k, v in res.items() if k != 'rows'}, indent=1, default=str))
    save('popqa', res)


# ---------------------------------------------------------------- re-summarize popqa without rerunning the model
def popqa_post():
    import numpy as np
    from scipy.stats import spearmanr
    d = load(); P = d['popqa']; rows = P['rows']
    out = {}
    for props in (('capital', 'country'), ('capital',), ('country',)):
        rs = sorted([r for r in rows if r['prop'] in props], key=lambda r: r['s_pop'])
        k = len(rs) // 3
        g = [rs[:k], rs[k:2 * k], rs[2 * k:]]
        out['+'.join(props)] = {'n': len(rs), 'acc_by_tercile': [float(np.mean([r['correct'] for r in x])) for x in g],
                                'median_pop': [int(np.median([r['s_pop'] for r in x])) for x in g],
                                'rho': float(spearmanr([r['s_pop'] for r in rs], [r['correct'] for r in rs])[0])}
    P['within'] = out; save('popqa', P); print(json.dumps(out, indent=1))

if __name__ == '__main__':
    for s in sys.argv[1:]: globals()[s]()
