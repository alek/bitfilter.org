# Demonstration for article 6.07 (NeurIPS 2026): a data map of the accepted papers.
# Input: the public NeurIPS virtual-site data files neurips-{2024,2025,2026}-orals-posters.json (downloaded once into
# scripts/demo80_cache/), and abstracts of the 2026 orals and spotlights fetched by scripts/demo80_fetch.py.
# Output: scripts/demo80_out.json. Runs in under a minute: python3 scripts/demo80.py
import json, os, re, collections
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import NMF

HERE = os.path.dirname(os.path.abspath(__file__)); C = f'{HERE}/demo80_cache'
Y = {y: json.load(open(f'{C}/neurips-{y}-orals-posters.json' if os.path.exists(f'{C}/neurips-{y}-orals-posters.json') else f'{C}/neurips-{y}.json'))['results'] for y in (2024, 2025, 2026)}
out = {}

def papers(rows):
    # One row per paper: drop the separate oral events (each oral also has a poster entry).
    return [x for x in rows if x.get('eventtype') == 'Poster']

def track(x):
    s = x.get('sourceurl') or ''
    if 'Evaluations_and_Datasets' in s or 'Datasets_and_Benchmark' in s: return 'Evaluations & Datasets'
    if 'Position_Paper' in s: return 'Position papers'
    if 'journal' in s.lower() or 'TMLR' in s or 'Jmlr' in s or 'projecteuclid' in s: return 'Journal track'
    if 'mlrc' in s: return 'Reproducibility (MLRC)'
    if 'bridging' in s: return 'Bridging the Future'
    if '/Conference' in s: return 'Main track'
    return 'Other'

P = {y: papers(Y[y]) for y in Y}
out['counts'] = {y: {'entries': len(P[y]), 'by_track': collections.Counter(track(x) for x in P[y]).most_common()} for y in P}

# 2026: decisions, sites
p26 = P[2026]
def site(x):
    s = (x.get('session') or '')
    for k in ('Sydney', 'Atlanta', 'Paris'):
        if s.startswith(k): return k
    return 'Unassigned'
out['decisions_2026'] = collections.Counter((x.get('decision') or 'None').replace('Spotlight', 'spotlight').replace('Oral', 'oral') for x in p26).most_common()
out['sites_2026'] = collections.Counter(site(x) for x in p26).most_common()
out['site_by_track_2026'] = {s: collections.Counter(track(x) for x in p26 if site(x) == s).most_common() for s in ('Sydney', 'Atlanta', 'Paris')}
out['top_areas_2026'] = collections.Counter((x.get('topic') or 'Unlabeled').split('->')[0] for x in p26).most_common()
out['subareas_2026'] = collections.Counter(x.get('topic') or 'Unlabeled' for x in p26).most_common(40)

# Authors per paper
def nauth(x): return len(x.get('authors') or [])
for y in P:
    a = [nauth(x) for x in P[y] if track(x) == 'Main track' and nauth(x) > 0]
    out.setdefault('authors', {})[y] = {'mean': round(float(np.mean(a)), 2), 'median': float(np.median(a)), 'single': sum(1 for n in a if n == 1), 'n': len(a)}

# Title keyword trends: share of main-track + E&D titles that match each pattern, by year.
TERMS = [
 ('Language models (LLM, language model)', r'\bllms?\b|language models?|\bmllms?\b|\bvlms?\b'),
 ('Reasoning', r'reason'),
 ('Agents', r'\bagent'),
 ('Reinforcement learning', r'reinforcement|\brl\b|policy optim|\bgrpo\b|rlvr|rlhf'),
 ('Verifiable rewards, GRPO, RLVR', r'\bgrpo\b|rlvr|verifiable reward'),
 ('Test-time (compute, scaling, training)', r'test-time|test time|inference-time|inference time'),
 ('Chain of thought, thinking', r'chain-of-thought|chain of thought|\bcot\b|thinking|overthink'),
 ('Diffusion', r'diffusion'),
 ('Flow matching, flows', r'flow matching|flow map|rectified flow|flow-based'),
 ('Benchmarks', r'benchmark'),
 ('World models', r'world model'),
 ('Video', r'\bvideo'),
 ('3D, Gaussian splatting', r'\b3d\b|gaussian splat|nerf\b'),
 ('Robots, embodied, VLA', r'robot|embodied|vision-language-action|\bvla\b|manipulation'),
 ('Safety, jailbreaks, alignment', r'safety|jailbreak|alignment|harmful|red.?team'),
 ('Interpretability, sparse autoencoders', r'interpretab|sparse autoencoder|\bsaes?\b|mechanistic|circuit'),
 ('Unlearning', r'unlearn'),
 ('Efficiency: quantization, pruning, KV cache', r'quantiz|pruning|\bprune|kv.?cache|sparsit|speculative'),
 ('Mixture of experts', r'mixture.of.experts|\bmoe\b'),
 ('State-space and linear-attention models', r'state.space|mamba|linear attention|\bssms?\b|recurren'),
 ('Graphs and GNNs', r'\bgraph'),
 ('Federated learning', r'federated'),
 ('Time series', r'time.series|forecast'),
 ('Proteins, molecules, biology', r'protein|molecul|\bdrug|\bcell|genom|\bdna\b|\brna\b'),
 ('Theory words (bounds, regret, convergence)', r'\bbound|regret|convergence|minimax|sample complexity|learnab'),
 ('Uncertainty, conformal, calibration', r'uncertaint|conformal|calibrat'),
 ('Code, programs', r'\bcode\b|program|software'),
 ('Mathematics, theorem proving', r'theorem|\bproof|\bmath|lean\b|olympiad'),
 ('Multimodal', r'multimodal|multi-modal|vision-language|vision language'),
 ('Tokens and tokenization', r'\btoken'),
]
def corpus(y): return [x['name'] for x in P[y] if track(x) in ('Main track', 'Evaluations & Datasets')]
trend = []
for name, pat in TERMS:
    r = re.compile(pat, re.I)
    row = {'term': name}
    for y in P:
        t = corpus(y); row[y] = round(sum(1 for s in t if r.search(s)) / len(t), 4)
    trend.append(row)
out['terms'] = trend
out['corpus_sizes'] = {y: len(corpus(y)) for y in P}

# Topic model of 2026 titles: TF-IDF + NMF with 24 topics; label each topic by its top words; count papers per topic.
titles = corpus(2026)
stop = 'via towards toward using based learning model models neural network networks deep large efficient approach method new framework analysis data task tasks through beyond without from with for and the of in on to a an is are we our can do does when what how not under by at as its into'.split()
vec = TfidfVectorizer(stop_words=list(set(stop)) + list(TfidfVectorizer(stop_words='english').get_stop_words()), ngram_range=(1, 2), min_df=5, max_df=0.2, sublinear_tf=True)
X = vec.fit_transform(titles)
K = 24
nmf = NMF(n_components=K, init='nndsvda', random_state=0, max_iter=600)
W = nmf.fit_transform(X); H = nmf.components_
terms = np.array(vec.get_feature_names_out())
assign = W.argmax(1); strength = W.max(1)
topics = []
for k in range(K):
    idx = np.where((assign == k) & (strength > 0))[0]
    ex = [titles[i] for i in idx[np.argsort(-W[idx, k])][:4]]
    topics.append({'k': k, 'words': terms[np.argsort(-H[k])[:8]].tolist(), 'papers': int(len(idx)), 'examples': ex})
topics.sort(key=lambda t: -t['papers'])
out['nmf'] = {'k': K, 'vocabulary': int(len(terms)), 'unassigned': int((strength == 0).sum()), 'topics': topics}

# Institutions: papers with at least one author at each organization (crude substring canonicalization).
ORGS = [
 ('Tsinghua University', r'tsinghua'), ('Peking University', r'peking university|\bpku\b'), ('Shanghai Jiao Tong University', r'shanghai jiao ?tong'),
 ('Zhejiang University', r'zhejiang university'), ('Fudan University', r'fudan'), ('University of Science and Technology of China', r'science and technology of china|\bustc\b'),
 ('Chinese Academy of Sciences', r'chinese academy of sciences|\bcas\b|institute of automation'), ('Nanjing University', r'^nanjing university|nanjing university(?! of)'),
 ('Shanghai AI Laboratory', r'shanghai (ai|artificial intelligence) lab'), ('Alibaba', r'alibaba|qwen|tongyi'), ('ByteDance', r'bytedance|tiktok'), ('Tencent', r'tencent'), ('Huawei', r'huawei'),
 ('Google and Google DeepMind', r'google|deepmind'), ('Microsoft', r'microsoft'), ('Meta', r'\bmeta\b|facebook|fair\b'), ('NVIDIA', r'nvidia'), ('Apple', r'\bapple\b'), ('Amazon', r'amazon|\baws\b'),
 ('Stanford University', r'stanford'), ('MIT', r'massachusetts institute of technology|\bmit\b'), ('Carnegie Mellon University', r'carnegie mellon|\bcmu\b'), ('UC Berkeley', r'berkeley'),
 ('Harvard University', r'harvard'), ('Princeton University', r'princeton'), ('New York University', r'new york university|\bnyu\b'), ('University of Washington', r'university of washington'),
 ('National University of Singapore', r'national university of singapore|\bnus\b'), ('Nanyang Technological University', r'nanyang'), ('KAIST', r'kaist|korea advanced institute'), ('Seoul National University', r'seoul national'),
 ('University of Oxford', r'oxford'), ('University of Cambridge', r'cambridge(?!, ma| ma)'), ('ETH Zurich', r'eth z|ethz|swiss federal institute of technology'), ('EPFL', r'epfl|lausanne'), ('Inria', r'inria'), ('Mila', r'\bmila\b|montreal institute'),
 ('University of Toronto', r'university of toronto'), ('University of Tokyo', r'university of tokyo'), ('Max Planck Institutes', r'max planck|max-planck'),
 ('The University of Sydney and other Australian universities', r'sydney|melbourne|monash|australian national|queensland|adelaide|new south wales|\bunsw\b|csiro'),
]
CN = r'china|chinese|beijing|shanghai|shenzhen|hangzhou|nanjing|wuhan|tsinghua|peking|zhejiang|fudan|tianjin|sichuan|xi.?an|harbin|sun yat-sen|xiamen|chongqing|beihang|renmin|westlake|alibaba|tencent|baidu|bytedance|huawei|kuaishou|meituan|sensetime|deepseek|\bustc\b|hong kong|jiao ?tong|soochow|nankai|dalian|shandong|jilin|tongji|hunan|south china|guangdong|macau'
US = r'stanford|massachusetts|\bmit\b|carnegie|berkeley|harvard|princeton|yale|columbia|cornell|new york|university of california|\bucla\b|ucsd|san diego|georgia|texas|illinois|michigan|wisconsin|purdue|maryland|southern california|duke|pennsylvania|upenn|brown university|rice university|northwestern|university of chicago|toyota technological|washington|johns hopkins|caltech|california institute|utah|arizona|virginia|north carolina|ohio state|minnesota|rutgers|boston|emory|vanderbilt|notre dame|dartmouth|google|openai|anthropic|nvidia|microsoft|meta|apple|amazon|ibm|adobe|salesforce|allen institute'
def insts(x): return [((a.get('institution') or '').lower()) for a in (x.get('authors') or [])]
org_rows = []
for name, pat in ORGS:
    r = re.compile(pat, re.I); row = {'org': name}
    for y in P:
        row[y] = sum(1 for x in P[y] if track(x) in ('Main track', 'Evaluations & Datasets') and any(r.search(s) for s in insts(x)))
    org_rows.append(row)
org_rows.sort(key=lambda r: -r[2026])
out['orgs'] = org_rows
rcn, rus = re.compile(CN, re.I), re.compile(US, re.I)
geo = {}
for y in P:
    t = [x for x in P[y] if track(x) in ('Main track', 'Evaluations & Datasets')]
    cn = [any(rcn.search(s) for s in insts(x)) for x in t]; us = [any(rus.search(s) for s in insts(x)) for x in t]
    geo[y] = {'n': len(t), 'any_cn': round(sum(cn) / len(t), 3), 'any_us': round(sum(us) / len(t), 3), 'both': round(sum(a and b for a, b in zip(cn, us)) / len(t), 3)}
out['geo'] = geo
# Where Chinese- and US-affiliated papers were presented (2026, crude flags as above).
gs = {}
for s in ('Sydney', 'Atlanta', 'Paris'):
    t = [x for x in p26 if site(x) == s and track(x) in ('Main track', 'Evaluations & Datasets')]
    gs[s] = {'n': len(t), 'any_cn': round(sum(any(rcn.search(z) for z in insts(x)) for x in t) / len(t), 3), 'any_us': round(sum(any(rus.search(z) for z in insts(x)) for x in t) / len(t), 3)}
out['geo_by_site_2026'] = gs

# Orals: session names; abstracts fetched for orals and spotlights.
out['oral_sessions'] = sorted(set(x['session'] for x in Y[2026] if x.get('eventtype') == 'Oral'))
ab = json.load(open(f'{C}/abstracts.json')) if os.path.exists(f'{C}/abstracts.json') else {}
out['abstracts_fetched'] = {'n': len(ab), 'with_text': sum(1 for v in ab.values() if v['abstract'])}
# Words that are over-represented in oral/spotlight abstracts relative to their titles' corpus are not computed; instead
# count simple method mentions in the fetched abstracts.
ABT = [v['abstract'] for v in ab.values() if v['abstract']]
MENT = [('GRPO', r'\bgrpo\b'), ('RLVR or verifiable rewards', r'rlvr|verifiable reward'), ('DPO', r'\bdpo\b'), ('Sparse autoencoder', r'sparse autoencoder|\bsaes?\b'),
        ('Flow matching', r'flow matching'), ('Diffusion', r'diffusion'), ('Transformer', r'transformer'), ('Mixture of experts', r'mixture.of.experts|\bmoe\b'),
        ('Lean', r'\blean\b'), ('Qwen', r'qwen'), ('Llama', r'llama'), ('DeepSeek', r'deepseek'), ('GPT', r'\bgpt'), ('Claude', r'\bclaude\b'), ('Gemini', r'gemini'),
        ('Open-source code released', r'code (is|are)? ?(publicly )?available|github\.com|open-source|open source|we release')]
out['abstract_mentions'] = [{'what': n, 'abstracts': sum(1 for a in ABT if re.search(p, a, re.I))} for n, p in MENT]
# Main-track submissions and acceptances, 2000-2026, as compiled by csconfstats.xoveexu.com (December 21, 2026);
# 2025 and 2026 agree with the program chairs' blog posts.
HIST = [(2000, 152, 514), (2002, 207, 694), (2003, 198, 717), (2004, 207, 823), (2005, 206, 752), (2006, 204, 833), (2007, 217, 975),
 (2008, 250, 1016), (2009, 263, 1105), (2010, 292, 1219), (2011, 306, 1400), (2012, 370, 1452), (2013, 360, 1420), (2014, 414, 1678),
 (2015, 403, 1838), (2016, 568, 2406), (2017, 678, 3240), (2018, 1011, 4856), (2019, 1428, 6743), (2020, 1898, 9467), (2021, 2334, 9122),
 (2022, 2672, 10411), (2023, 3218, 12343), (2024, 4043, 15671), (2025, 5290, 21575), (2026, 7899, 30709)]
out['history'] = [{'year': y, 'accepted': a, 'submitted': s, 'rate': round(a / s, 3)} for y, a, s in HIST]
g = [(HIST[i][2] / HIST[i - 1][2]) for i in range(len(HIST) - 6, len(HIST))]
out['growth_last6'] = [round(x, 3) for x in g]
# Cover layout: one dot per paper (main track and E&D), in three clouds (sites); angle by NMF topic, radius random.
rng = np.random.default_rng(607)
t26 = [x for x in P[2026] if track(x) in ('Main track', 'Evaluations & Datasets')]
tid = {titles[i]: int(assign[i]) for i in range(len(titles))}
order = {t['k']: j for j, t in enumerate(topics)}
out['cover_points'] = [[{'Sydney': 0, 'Paris': 1, 'Atlanta': 2}.get(site(x), 3), order.get(tid.get(x['name'], 0), 0), round(float(rng.random()), 3)] for x in t26]
json.dump(out, open(f'{HERE}/demo80_out.json', 'w'), indent=1)
print(json.dumps({k: out[k] for k in ('counts', 'decisions_2026', 'sites_2026', 'authors', 'geo', 'geo_by_site_2026', 'abstracts_fetched')}, indent=0)[:4000])
for t in out['terms']: print(t)
for t in topics: print(t['papers'], t['words'][:6], t['examples'][:1])
for r in org_rows[:25]: print(r)
print(out['abstract_mentions'])
