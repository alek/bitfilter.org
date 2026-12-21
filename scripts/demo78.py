# Demonstrations for article 6.05 (the Hacker News "predictions for 2027" thread, read against the research).
# Run: python3 scripts/demo78.py   (about 6 minutes on first run, mostly the rate-limited NVD API; cached after that)
# Inputs, all public and cached in scripts/demo78_cache/ (gitignored):
#   1. The thread (HN item 50977627) and its fifteen predecessors (2010-2026), via the HN Algolia API.
#   2. METR's Time Horizon 1.1 results (benchmark_results_1_1.yaml, CC BY 4.0).
#   3. CVE publication counts per quarter from the NVD CVE API 2.0 (totalResults only), 2016-2026.
#   4. CISA's Known Exploited Vulnerabilities catalog (JSON feed).
#   5. Year-by-year grading totals published by hnpredictions.com (read from a cached copy of its home page).
# Output: scripts/demo78_out.json. No comment text is written to the output, only counts, ids and usernames.
import json, os, re, html, time, math, random, urllib.request, datetime as dt
import numpy as np, yaml

HERE = os.path.dirname(os.path.abspath(__file__)); C = f'{HERE}/demo78_cache'; os.makedirs(C, exist_ok=True)
UA = {'User-Agent': 'bitfilter-research-demo/1.0'}

def get(url, path, sleep=0.0):
    if not os.path.exists(path):
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=60) as r: open(path, 'wb').write(r.read())
        time.sleep(sleep)
    return open(path, 'rb').read()

def clean(t):
    t = t or ''
    t = re.sub(r'<p>', '\n', t); t = re.sub(r'<a href="([^"]+)"[^>]*>[^<]*</a>', r'\1', t); t = re.sub(r'<[^>]+>', '', t)
    return html.unescape(t).strip()

def walk(node, depth=0):
    for c in node.get('children', []):
        yield c, depth
        yield from walk(c, depth + 1)

OUT = {}

# ---- 1. The thread ------------------------------------------------------------------------------------------
TID = 50977627
T = json.loads(get(f'https://hn.algolia.com/api/v1/items/{TID}', f'{C}/thread.json'))
allc = [(c, d) for c, d in walk(T) if c.get('text')]
top = [c for c in T['children'] if c.get('text')]
def n_desc(c): return sum(1 for _ in walk(c))
OUT['thread'] = {
    'id': TID, 'title': T['title'], 'author': T['author'], 'created_at': T['created_at'], 'points': T.get('points'),
    'comments': len(allc), 'top_level': len(top), 'authors': len({c['author'] for c, _ in allc}),
    'max_depth': max(d for _, d in allc) + 1, 'words': sum(len(clean(c['text']).split()) for c, _ in allc),
    'top_words': sum(len(clean(c['text']).split()) for c in top),
    'largest_subthreads': sorted([(c['author'], n_desc(c)) for c in top], key=lambda x: -x[1])[:8]}

# Split top-level comments into individual predictions: list items, numbered items, or lines.
def items(text):
    lines = [l.strip() for l in clean(text).split('\n') if l.strip()]
    out = []
    for l in lines:
        parts = re.split(r'(?:^|\s)(?:[-*•>]|\d{1,2}[.)])\s+', l)
        out += [p.strip() for p in parts if len(p.strip()) >= 12]
    return out or [clean(text)]
PRED = [(c['author'], it) for c in top for it in items(c['text'])]
OUT['thread']['prediction_items'] = len(PRED)

AI = re.compile(r'\bAI\b|\bA\.I\.|LLM|GPT|Claude|Anthropic|OpenAI|\bmodels?\b|agent|Gemini|DeepSeek|\bAGI\b|\bASI\b|\bRSI\b|'
                r'superintelligen|machine learning|neural|vibe.?cod|Skydive|Opus|Fable|Astra|Mythos|Qwen|chatbot|datacent|data cent', re.I)
TOPICS = [
 ('capability', 'Capability, RSI and AGI', r'\bRSI\b|\bAGI\b|\bASI\b|superintelligen|singularity|recursive|self.improv|plateau|exponential|saturat|continual learning|world model|transformer|architecture|JEPA|diffusion LLM|bitter lesson|frontier model'),
 ('math', 'Mathematics, proof and complexity', r'P ?(?:!=|=|≠|==|vs\.?|versus) ?NP|\bP=NP|Riemann|Millennium|\bLean\b|\bproofs?\b|theorem|mathemat|\bmaths?\b|Collatz|Yang.?Mills|conjecture|factor'),
 ('science', 'Science, medicine and energy', r'physics|biolog|\bdrugs?\b|medic|\bcures?\b|cancer|Alzheimer|materials?\b|superconduct|fusion|chemist|clinical|disease|longevity|genetic|wet lab|antibiotic'),
 ('security', 'Cybersecurity', r'cyber|hack|\bCVEs?\b|vulnerab|breach|exploit|\bworm|security|ransomware|0.?day|zero.day|infosec|\bKEV'),
 ('crypto', 'Cryptography', r'cryptograph|\bRSA\b|\bECC\b|elliptic|P-256|secp256|SHA.?256|encryption|post.quantum|\bPQC\b|one.way function|Minicrypt|homomorphic'),
 ('local', 'Local and open-weight models', r'local (?:LLM|model|AI|inference)|open.weight|open.source (?:AI|model|LLM)|consumer (?:hardware|GPU)|on.device|self.host|abliterat|Strix|Macbook'),
 ('hardware', 'Chips, memory, energy and data centers', r'\bGPUs?\b|DRAM|\bRAM\b|memory|\bchips?\b|Nvidia|\bTPUs?\b|ASIC|data ?cent|datacent|semiconductor|lithograph|EUV|power grid|optical|analog comput|in space'),
 ('economy', 'The AI economy and the bubble', r'bubble|\bIPO|valuation|bail.?out|recession|stock|market cap|neocloud|\bdebt|crash|\bANT\b|profit|revenue|Oracle|S&P|NASDAQ|token price|pricing|subsid'),
 ('labor', 'Jobs and software engineering', r'layoff|\bjobs?\b|unemploy|hiring|\bSDEs?\b|developer|software engineer|white.collar|\bSaaS|SaSS|vibe.?cod|career|junior|entry.level|workforce|outsourc'),
 ('agents', 'Agents and interfaces', r'\bagents?\b|agentic|Skydive|\bvoice\b|\bMCP\b|computer.use|assistant|harness|dictation|\bGUI\b|interface|keyboard'),
 ('robotics', 'Robots, vehicles and drones', r'robot|humanoid|self.driving|robotaxi|\bFSD\b|drone|Waymo|lab automation|autonomous lab'),
 ('information', 'Scams, slop, identity and trust', r'slop|scam|deepfake|\bfake|dead internet|identity|\bIDs?\b|age verification|surveillance|social media|misinformation|Pangram|propaganda|human.made|authentic|phishing'),
 ('governance', 'Regulation and governance of AI', r'regulat|\bban(?:s|ned)?\b|legislat|\blaws?\b|licen[cs]|export control|\bWMDs?\b|treaty|Congress|outlaw|KYC|criminaliz|capture'),
 ('safety', 'Catastrophe, alignment and misuse', r'catastroph|alignment|misalign|bioterror|pandemic|mass casualty|Skynet|rogue|Chernobyl|escape|deceptive|psychosis|sycophan'),
 ('culture', 'Media and culture', r'music|\bfilms?\b|movie|\bgames?\b|novel|Hollywood|anime|\bart\b|video gen|entertainment'),
 ('geopolitics', 'Politics and geopolitics (not about AI)', r'Russia|Ukraine|Taiwan|\bIran|Cuba|Trump|NATO|Israel|Gaza|\bwar\b|impeach|Putin|Xi\b|election|Baltic'),
]
TRX = [(k, n, re.compile(p, re.I)) for k, n, p in TOPICS]
cnt = {k: 0 for k, _, _ in TOPICS}; cnt_ai = {k: 0 for k, _, _ in TOPICS}; examples = {k: [] for k, _, _ in TOPICS}
for a, it in PRED:
    for k, _, rx in TRX:
        if rx.search(it):
            cnt[k] += 1
            if AI.search(it): cnt_ai[k] += 1
            if len(examples[k]) < 400: examples[k].append(a)
n_ai_items = sum(1 for _, it in PRED if AI.search(it))
OUT['topics'] = [{'key': k, 'name': n, 'items': cnt[k], 'items_mentioning_ai': cnt_ai[k], 'authors': len(set(examples[k]))} for k, n, _ in TOPICS]
OUT['thread']['items_mentioning_ai'] = n_ai_items
OUT['thread']['top_level_mentioning_ai'] = sum(1 for c in top if AI.search(clean(c['text'])))
# Verifiability: share of prediction items that contain a number, a percentage, a currency amount or a date.
NUM = re.compile(r'\d')
OUT['thread']['items_with_number'] = sum(1 for _, it in PRED if NUM.search(it))
OUT['thread']['items_hedged'] = sum(1 for _, it in PRED if re.search(r'\b(?:maybe|might|could|possibly|probably|perhaps|likely|I think|I suspect|hopefully)\b', it, re.I))

# ---- 2. Fifteen earlier threads ----------------------------------------------------------------------------
HIST = {2010: 1025681, 2011: 1970023, 2012: 3395201, 2014: 6994370, 2015: 8822723, 2016: 10809767, 2018: 16007988,
        2019: 18753859, 2020: 21802596, 2021: 25594068, 2022: 29746236, 2023: 34125628, 2024: 38777115, 2025: 42490343,
        2026: 46297348, 2027: TID}
AI_STRICT = re.compile(r'\bAI\b|\bA\.I\.|artificial intelligence|LLM|GPT|ChatGPT|Claude|Anthropic|OpenAI|machine learning|deep learning|'
                       r'neural net|\bAGI\b|\bRSI\b|superintelligen|language model|Gemini|DeepSeek|chatbot', re.I)
hist = []
for yr, iid in sorted(HIST.items()):
    J = T if iid == TID else json.loads(get(f'https://hn.algolia.com/api/v1/items/{iid}', f'{C}/hist_{iid}.json', 1.0))
    tl = [c for c in J.get('children', []) if c.get('text') and len(clean(c['text'])) >= 20]
    ai = sum(1 for c in tl if AI_STRICT.search(clean(c['text'])))
    sec = sum(1 for c in tl if re.search(r'cyber|hack|security|breach|vulnerab', clean(c['text']), re.I))
    cr = sum(1 for c in tl if re.search(r'bitcoin|crypto(?!graph)|blockchain|ethereum|NFT', clean(c['text']), re.I))
    hist.append({'year': yr, 'id': iid, 'top_level': len(tl), 'all': sum(1 for c, _ in walk(J) if c.get('text')),
                 'ai_share': ai / len(tl) if tl else None, 'security_share': sec / len(tl) if tl else None,
                 'crypto_share': cr / len(tl) if tl else None})
OUT['history'] = hist

# ---- 3. METR time horizons: trend, bootstrap and a cautious extrapolation ---------------------------------------
M = yaml.safe_load(get('https://metr.org/assets/benchmark_results_1_1.yaml', f'{C}/metr_bench_1_1.yaml'))
rows = []
for name, r in M['results'].items():
    m = r['metrics']; p = m['p50_horizon_length']
    d = r['release_date']; d = d if isinstance(d, dt.date) else dt.date.fromisoformat(str(d))
    rows.append({'model': name, 'date': d.isoformat(), 'sota': bool(m.get('is_sota')), 'p50_min': p['estimate'],
                 'lo': p.get('ci_low'), 'hi': p.get('ci_high'),
                 'p80_min': m.get('p80_horizon_length', {}).get('estimate')})
rows.sort(key=lambda r: r['date'])
def yrs(d): d = dt.date.fromisoformat(d); return d.year + (d.timetuple().tm_yday - 1) / 365.25
fit = [r for r in rows if r['sota'] and r['date'] >= '2023-01-01' and r['p50_min'] <= 16 * 60]
X = np.array([yrs(r['date']) for r in fit]); Y = np.log2([r['p50_min'] for r in fit])
b, a0 = np.polyfit(X, Y, 1)
rng = np.random.default_rng(605)
boots = []
for _ in range(4000):
    idx = rng.integers(0, len(fit), len(fit))
    if len(set(X[idx])) < 3: continue
    ys = []
    for i in idx:   # resample each point inside its own CI (log-normal, CI read as a 90% interval)
        r = fit[i]; lo, hi = math.log2(max(r['lo'], 1e-3)), math.log2(r['hi'])
        ys.append(rng.normal(Y[i], max(hi - lo, 1e-6) / (2 * 1.645)))
    bb, aa = np.polyfit(X[idx], ys, 1)
    if bb > 0: boots.append((bb, aa))
B = np.array(boots)
dbl_days = 365.25 / B[:, 0]
def proj(t): v = 2 ** (B[:, 1] + B[:, 0] * t) / 60; return [float(np.percentile(v, q)) for q in (10, 50, 90)]
OUT['metr'] = {'points': rows, 'fit_n': len(fit), 'doubling_days_point': 365.25 / b,
               'doubling_days_p10_p50_p90': [float(np.percentile(dbl_days, q)) for q in (10, 50, 90)],
               'metr_published': M['doubling_time_in_days'],
               'horizon_hours_end2026': proj(2027.0), 'horizon_hours_mid2027': proj(2027.5), 'horizon_hours_end2027': proj(2028.0),
               # If the doubling time is instead 3.6 months (METR, combined TH1.1+TH2 suite, November 2026):
               'factor_per_year_at_3p6_months': 2 ** (12 / 3.6), 'factor_per_year_at_fit': 2 ** b}

# ---- 4. CVE volume per quarter (NVD) and known-exploited vulnerabilities (CISA KEV) ----------------------------
nvd = []
today = dt.date(2026, 12, 21)
for y in range(2016, 2027):
    for q in range(4):
        s = dt.date(y, 3 * q + 1, 1); e = (dt.date(y + (q == 3), (3 * q + 3) % 12 + 1, 1) - dt.timedelta(days=1))
        if s > today: continue
        e = min(e, today)
        url = ('https://services.nvd.nist.gov/rest/json/cves/2.0?resultsPerPage=1'
               f'&pubStartDate={s.isoformat()}T00:00:00.000&pubEndDate={e.isoformat()}T23:59:59.999')
        path = f'{C}/nvd_{y}q{q + 1}.json'
        for attempt in range(4):
            try: J = json.loads(get(url, path, 6.5)); break
            except Exception as ex:
                if os.path.exists(path): os.remove(path)
                time.sleep(15)
        else: raise RuntimeError(url)
        nvd.append({'quarter': f'{y}Q{q + 1}', 'published': J['totalResults'], 'partial': e < (dt.date(y + (q == 3), (3 * q + 3) % 12 + 1, 1) - dt.timedelta(days=1))})
OUT['nvd_quarterly'] = nvd
OUT['nvd_yearly'] = {str(y): sum(r['published'] for r in nvd if r['quarter'].startswith(str(y))) for y in range(2016, 2027)}
K = json.loads(get('https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json', f'{C}/kev.json'))
kev = {}
for v in K['vulnerabilities']:
    kev[v['dateAdded'][:4]] = kev.get(v['dateAdded'][:4], 0) + 1
OUT['kev_yearly'] = dict(sorted(kev.items())); OUT['kev_catalog'] = {'version': K.get('catalogVersion'), 'released': K.get('dateReleased'), 'count': K.get('count')}
# KEV entries whose CVE was published in the same year (a rough measure of how fast new bugs are exploited)
same = {}
for v in K['vulnerabilities']:
    m = re.match(r'CVE-(\d{4})-', v['cveID']); y = v['dateAdded'][:4]
    if m and m.group(1) == y: same[y] = same.get(y, 0) + 1
OUT['kev_same_year_cve'] = dict(sorted(same.items()))

# ---- 5. The track record of HN predictions, as graded by hnpredictions.com ----------------------------------
hp = open(f'{C}/pred_b7051f89.html', errors='ignore').read()
hp = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<script.*?</script>|<style.*?</style>', '', hp, flags=re.S))))
rec = []
for m in re.finditer(r'(\d{4}): (\d+) total \((\d+) came true, (\d+) partially true, (\d+) did not come true, (\d+) unresolvable, (\d+) pending\)', hp):
    y, tot, t_, p_, f_, u_, pe = map(int, m.groups())
    g = t_ + p_ + f_
    if g >= 30 and pe < 0.2 * tot:
        z = 1.96; ph = t_ / g; den = 1 + z * z / g
        c = (ph + z * z / (2 * g)) / den; hw = z * math.sqrt(ph * (1 - ph) / g + z * z / (4 * g * g)) / den
        rec.append({'year': y, 'graded': g, 'true': t_, 'partial': p_, 'false': f_, 'clean_rate': ph,
                    'half_credit_rate': (t_ + 0.5 * p_) / g, 'wilson95': [c - hw, c + hw]})
OUT['track_record_hnpredictions'] = rec

json.dump(OUT, open(f'{HERE}/demo78_out.json', 'w'), indent=1, default=str)
T_ = OUT['thread']
print(f"thread: {T_['comments']} comments, {T_['top_level']} top-level, {T_['authors']} authors, {T_['prediction_items']} items, "
      f"{T_['items_mentioning_ai']} mention AI, {T_['items_with_number']} contain a number")
for t in sorted(OUT['topics'], key=lambda t: -t['items']): print(f"  {t['name']:45s} {t['items']:4d} ({t['items_mentioning_ai']} AI)")
print('history:', [(h['year'], h['top_level'], round(h['ai_share'] or 0, 2)) for h in hist])
print('METR fit doubling (days):', round(OUT['metr']['doubling_days_point']), [round(x) for x in OUT['metr']['doubling_days_p10_p50_p90']],
      'end-2027 horizon (h, TH1.1 extrapolation):', [round(x, 1) for x in OUT['metr']['horizon_hours_end2027']])
print('NVD yearly:', OUT['nvd_yearly']); print('KEV yearly:', OUT['kev_yearly'])
print('track record:', [(r['year'], r['graded'], round(r['clean_rate'], 3)) for r in rec])
