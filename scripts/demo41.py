# Demonstrations for article 3.05 (normalizing unstructured and semi-structured data).
# python3 scripts/demo41.py -> scripts/demo41_out.json. Synthetic data only; runs in seconds; no network, no LLM.
import json, os, re, math, random, time, itertools
from collections import Counter, defaultdict
import numpy as np
from difflib import SequenceMatcher
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = {}; T0 = time.time()
R = random.Random(7)

# ---------------------------------------------------------------- 1. record linkage (Fellegi-Sunter + blocking)
STEMS = ['Acme', 'Northwind', 'Globex', 'Initech', 'Umbrella', 'Stark', 'Wayne', 'Wonka', 'Hooli', 'Vandelay', 'Soylent', 'Tyrell',
         'Cyberdyne', 'Gringotts', 'Oscorp', 'Pied', 'Monarch', 'Massive', 'Dunder', 'Sterling', 'Prestige', 'Bluth', 'Kramerica', 'Virtucon']
WORDS = ['Logistics', 'Foods', 'Steel', 'Labs', 'Health', 'Capital', 'Energy', 'Textiles', 'Freight', 'Pharma', 'Systems', 'Paper', 'Tools', 'Media']
SUF = ['Inc', 'Inc.', 'Incorporated', 'LLC', 'Corp', 'Corp.', 'Corporation', 'Co', 'Ltd', 'GmbH', '']
CITIES = ['Springfield', 'Riverton', 'Lakeside', 'Fairview', 'Georgetown', 'Franklin', 'Clinton', 'Madison', 'Salem', 'Ashland']
def typo(s, p=0.25):
    if R.random() > p or len(s) < 4: return s
    i = R.randrange(1, len(s) - 1); op = R.random()
    if op < 0.33: return s[:i] + s[i + 1:]
    if op < 0.66: return s[:i] + s[i + 1] + s[i] + s[i + 2:]
    return s[:i] + R.choice('aeiourstn') + s[i:]
ents = []
for k in range(1500):
    ents.append(dict(name=f"{R.choice(STEMS)} {R.choice(WORDS)}" + (f" {R.choice(['North', 'West', 'Global', 'Group'])}" if R.random() < .4 else ''),
                     city=R.choice(CITIES), zip=f"{R.randrange(10000, 99999)}", phone=f"{R.randrange(10**9, 10**10)}"))
def render(e, noisy):
    n = e['name']
    if noisy:
        n = typo(n); n = n.upper() if R.random() < .2 else n
    suf = R.choice(SUF)
    return dict(name=(n + (' ' + suf if suf else '')).strip(), city=e['city'] if not noisy or R.random() > .05 else R.choice(CITIES),
                zip=e['zip'] if not noisy or R.random() > .1 else e['zip'][:4] + str(R.randrange(10)),
                phone=e['phone'] if not noisy or R.random() > .3 else '')
A = [render(e, False) | {'id': i} for i, e in enumerate(ents)]
B = [render(e, True) | {'id': i} for i, e in enumerate(ents) if R.random() < 0.8]          # 80% overlap
B += [render(dict(name=f"{R.choice(STEMS)} {R.choice(WORDS)}", city=R.choice(CITIES), zip=f"{R.randrange(10000, 99999)}", phone=f"{R.randrange(10**9, 10**10)}"), True) | {'id': -1 - j} for j in range(400)]
SUFRE = re.compile(r'\b(inc|incorporated|llc|corp|corporation|co|ltd|gmbh)\b\.?', re.I)
def norm(n): return ' '.join(SUFRE.sub('', n.lower()).replace('.', ' ').split())
def comp(a, b):
    s = SequenceMatcher(None, norm(a['name']), norm(b['name'])).ratio()
    return (2 if s > .92 else 1 if s > .8 else 0, int(a['city'] == b['city']), int(a['zip'] == b['zip']),
            2 if not a['phone'] or not b['phone'] else int(a['phone'] == b['phone']))
total_pairs = len(A) * len(B); n_true = sum(1 for b in B if b['id'] >= 0)
blocks = {}
for name, key in (('first 3 letters of normalized name', lambda r: norm(r['name'])[:3]), ('ZIP code', lambda r: r['zip']),
                  ('name prefix OR ZIP (union)', None)):
    if key is None: continue
    idx = defaultdict(list)
    for j, b in enumerate(B): idx[key(b)].append(j)
    cand = {(i, j) for i, a in enumerate(A) for j in idx.get(key(a), [])}
    blocks[name] = cand
blocks['name prefix OR ZIP (union)'] = blocks['first 3 letters of normalized name'] | blocks['ZIP code']
def recall(c): return sum(1 for i, j in c if A[i]['id'] == B[j]['id']) / n_true
OUT['blocking'] = {k: dict(pairs=len(v), reduction=total_pairs / len(v), recall=recall(v)) for k, v in blocks.items()}
OUT['blocking']['all pairs'] = dict(pairs=total_pairs, reduction=1.0, recall=1.0)
cand = sorted(blocks['name prefix OR ZIP (union)'])
X = [comp(A[i], B[j]) for i, j in cand]; Y = np.array([A[i]['id'] == B[j]['id'] for i, j in cand])
# EM for Fellegi-Sunter with conditionally independent fields (no labels used)
levels = [3, 2, 2, 3]; Xa = np.array(X)
p = 0.01; m = [np.ones(l) / l for l in levels]; u = [np.ones(l) / l for l in levels]
m = [np.array([.05, .15, .8]), np.array([.1, .9]), np.array([.1, .9]), np.array([.1, .6, .3])]
for it in range(50):
    lm = np.log(p) + sum(np.log(m[f][Xa[:, f]]) for f in range(4)); lu = np.log(1 - p) + sum(np.log(u[f][Xa[:, f]]) for f in range(4))
    g = 1 / (1 + np.exp(lu - lm)); p = g.mean()
    m = [np.array([(g * (Xa[:, f] == v)).sum() for v in range(levels[f])]) / g.sum() + 1e-6 for f in range(4)]
    u = [np.array([((1 - g) * (Xa[:, f] == v)).sum() for v in range(levels[f])]) / (1 - g).sum() + 1e-6 for f in range(4)]
W = sum(np.log(m[f][Xa[:, f]] / u[f][Xa[:, f]]) for f in range(4))
def prf(pred):
    tp = int((pred & Y).sum()); fp = int((pred & ~Y).sum()); fn = n_true - tp
    return dict(precision=tp / max(1, tp + fp), recall=tp / n_true, f1=2 * tp / max(1, 2 * tp + fp + fn))
exact = np.array([A[i]['name'] == B[j]['name'] for i, j in cand]); normexact = np.array([norm(A[i]['name']) == norm(B[j]['name']) for i, j in cand])
# one-to-one: keep best-scoring candidate per B record above threshold
def one2one(score, thr):
    best = {}
    for k, (i, j) in enumerate(cand):
        if score[k] > thr and (j not in best or score[k] > score[best[j]]): best[j] = k
    pred = np.zeros(len(cand), bool); pred[list(best.values())] = True; return pred
OUT['linkage'] = dict(records_A=len(A), records_B=len(B), true_matches=n_true, candidates=len(cand),
    exact_name=prf(exact), normalized_name=prf(normexact), fellegi_sunter=prf(one2one(W, 0.0)),
    m={f: m[k].round(3).tolist() for k, f in enumerate(['name', 'city', 'zip', 'phone'])},
    u={f: u[k].round(4).tolist() for k, f in enumerate(['name', 'city', 'zip', 'phone'])},
    weights_match=np.histogram(W[Y], bins=24, range=(-20, 20))[0].tolist(), weights_non=np.histogram(W[~Y], bins=24, range=(-20, 20))[0].tolist())

# ---------------------------------------------------------------- 2. normalizing mentions to a toy terminology
ONT = {
 'C01 myocardial infarction': ['myocardial infarction', 'heart attack', 'mi', 'acute myocardial infarction', 'stemi'],
 'C02 hypertension': ['hypertension', 'high blood pressure', 'htn', 'elevated blood pressure'],
 'C03 type 2 diabetes mellitus': ['type 2 diabetes mellitus', 'type 2 diabetes', 't2dm', 'diabetes type ii', 'adult-onset diabetes'],
 'C04 chronic obstructive pulmonary disease': ['chronic obstructive pulmonary disease', 'copd', 'chronic obstructive lung disease'],
 'C05 atrial fibrillation': ['atrial fibrillation', 'afib', 'a-fib', 'af'],
 'C06 congestive heart failure': ['congestive heart failure', 'chf', 'heart failure', 'cardiac failure'],
 'C07 pneumonia': ['pneumonia', 'lung infection', 'pna'],
 'C08 chronic kidney disease': ['chronic kidney disease', 'ckd', 'chronic renal failure', 'chronic renal insufficiency'],
 'C09 cerebrovascular accident': ['cerebrovascular accident', 'stroke', 'cva', 'brain attack'],
 'C10 gastroesophageal reflux disease': ['gastroesophageal reflux disease', 'gerd', 'acid reflux', 'reflux'],
 'C11 hyperlipidemia': ['hyperlipidemia', 'high cholesterol', 'dyslipidemia', 'hld'],
 'C12 deep vein thrombosis': ['deep vein thrombosis', 'dvt', 'blood clot in leg', 'deep venous thrombosis'],
}
syn = [(s, c) for c, ss in ONT.items() for s in ss]
# mentions as they appear in notes: case, punctuation, typos, word order, abbreviations with periods, and some unseen paraphrases
mentions = [
 ('Acute MI', 'C01'), ('heart atack', 'C01'), ('S/P myocardial infarct', 'C01'), ('N-STEMI', 'C01'), ('M.I.', 'C01'),
 ('HTN', 'C02'), ('hypertensive', 'C02'), ('Hypertension, essential', 'C02'), ('high BP', 'C02'), ('elevated b.p.', 'C02'),
 ('DM2', 'C03'), ('T2DM', 'C03'), ('diabetes mellitus type 2', 'C03'), ('type II diabetes', 'C03'), ('NIDDM', 'C03'),
 ('COPD exacerbation', 'C04'), ('C.O.P.D.', 'C04'), ('chronic obstructive lung dz', 'C04'), ('emphysema/COPD', 'C04'),
 ('A fib', 'C05'), ('afib w/ RVR', 'C05'), ('atrial fibrilation', 'C05'), ('paroxysmal AF', 'C05'),
 ('CHF', 'C06'), ('heart failure w/ reduced EF', 'C06'), ('congestive cardiac failure', 'C06'), ('HFrEF', 'C06'),
 ('pneumonia, community acquired', 'C07'), ('CAP', 'C07'), ('pneumona', 'C07'), ('RLL infection', 'C07'),
 ('CKD stage 3', 'C08'), ('chronic renal disease', 'C08'), ('CKD', 'C08'), ('chronic kidney dz', 'C08'),
 ('CVA', 'C09'), ('stroke, ischemic', 'C09'), ('cerebral vascular accident', 'C09'), ('s/p CVA', 'C09'),
 ('GERD', 'C10'), ('acid reflux disease', 'C10'), ('reflux esophagitis', 'C10'),
 ('high cholesterol', 'C11'), ('hypercholesterolemia', 'C11'), ('HLD', 'C11'), ('dyslipidaemia', 'C11'),
 ('DVT', 'C12'), ('LLE DVT', 'C12'), ('deep venous thrombus', 'C12'), ('clot in left leg', 'C12')]
def clean(s): return ' '.join(re.sub(r'[^a-z0-9 ]', ' ', s.lower().replace('.', '')).split())
def exact(m): return next((c[:3] for s, c in syn if s == m), None)
def normexact(m): return next((c[:3] for s, c in syn if clean(s) == clean(m)), None)
from sklearn.feature_extraction.text import TfidfVectorizer
vec = TfidfVectorizer(analyzer='char_wb', ngram_range=(2, 4)).fit([clean(s) for s, _ in syn])   # fit on the terminology only
S = vec.transform([clean(s) for s, _ in syn])
def ngram(m, thr=0.0):
    sims = (vec.transform([clean(m)]) @ S.T).toarray()[0]; k = sims.argmax()
    return syn[k][1][:3] if sims[k] > thr else None
def token_ngram(m):
    # try each token span too, so 'COPD exacerbation' can match 'copd'
    toks = clean(m).split(); best, bs = None, 0
    for a in range(len(toks)):
        for b in range(a + 1, len(toks) + 1):
            sims = (vec.transform([' '.join(toks[a:b])]) @ S.T).toarray()[0]; k = sims.argmax()
            if sims[k] > bs: best, bs = syn[k][1][:3], sims[k]
    return best
res = {}
for name, f in (('exact string match', exact), ('normalized exact match', normexact), ('character n-gram nearest synonym', ngram),
                ('n-gram over sub-spans', token_ngram)):
    preds = [f(m) for m, _ in mentions]
    res[name] = dict(acc=sum(p == g for p, (_, g) in zip(preds, mentions)) / len(mentions), abstain=sum(p is None for p in preds) / len(mentions),
                     wrong=[m for p, (m, g) in zip(preds, mentions) if p is not None and p != g][:6])
OUT['linking'] = dict(concepts=len(ONT), synonyms=len(syn), mentions=len(mentions), methods=res,
                      still_wrong=[m for m, g in mentions if token_ngram(m) != g])

# ---------------------------------------------------------------- 3. dates and quantities: rules and their ambiguity
MON = {m: i + 1 for i, m in enumerate(['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'])}
def gen_date():
    y, mo, d = R.randrange(1990, 2027), R.randrange(1, 13), R.randrange(1, 29)
    f = R.randrange(7); mn = list(MON)[mo - 1]
    s = [f"{y}-{mo:02d}-{d:02d}", f"{mo}/{d}/{y}", f"{d}/{mo}/{y}", f"{mn.capitalize()} {d}, {y}", f"{d} {mn.capitalize()} {y}",
         f"{d}.{mo}.{y}", f"{mo}/{d}/{str(y)[2:]}"][f]
    return s, (y, mo, d), f
def parse_date(s, prefer='US'):
    m = re.fullmatch(r'(\d{4})-(\d{2})-(\d{2})', s)
    if m: return [(int(m[1]), int(m[2]), int(m[3]))]
    m = re.fullmatch(r'([A-Za-z]{3})\w* (\d{1,2}), (\d{4})', s) or None
    if m: return [(int(m[3]), MON[m[1].lower()], int(m[2]))]
    m = re.fullmatch(r'(\d{1,2}) ([A-Za-z]{3})\w* (\d{4})', s)
    if m: return [(int(m[3]), MON[m[2].lower()], int(m[1]))]
    m = re.fullmatch(r'(\d{1,2})[/.](\d{1,2})[/.](\d{2,4})', s)
    if m:
        a, b, y = int(m[1]), int(m[2]), int(m[3]); y = y + (2000 if y < 30 else 1900) if y < 100 else y
        out = []
        if a <= 12: out.append((y, a, b))
        if b <= 12 and a != b: out.append((y, b, a))
        if '.' in s: out = sorted(out, key=lambda t: t != (y, b, a))   # dotted dates: day first
        return out
    return []
N = 2000; amb = corr = 0; byfmt = Counter(); ambfmt = Counter()
for _ in range(N):
    s, truth, f = gen_date(); c = parse_date(s); byfmt[f] += 1
    if len(c) > 1: amb += 1; ambfmt[f] += 1
    corr += bool(c) and c[0] == truth
OUT['dates'] = dict(n=N, parsed_first_choice_correct=corr / N, ambiguous=amb / N,
                    ambiguous_slash_share=sum(ambfmt[k] for k in (1, 2, 6)) / sum(byfmt[k] for k in (1, 2, 6)))
UNITS = {'g': 1, 'gram': 1, 'grams': 1, 'kg': 1000, 'kilo': 1000, 'kilogram': 1000, 'kilograms': 1000, 'lb': 453.592, 'lbs': 453.592, 'pound': 453.592,
         'pounds': 453.592, 'oz': 28.3495, 'ounce': 28.3495, 'ounces': 28.3495, 'mg': 0.001}
qs = ['5 lbs', '2.3kg', '16 oz', '1,250 g', '0.5 kilograms', '3 lb 4 oz', '12 ozs', 'two pounds', '1.5e3 mg', '7 st', '4,5 kg', '500gr']
def parse_q(s):
    m = re.fullmatch(r'([\d.,eE]+)\s*([A-Za-z]+)', s.strip())
    if not m or m[2].lower() not in UNITS: return None
    num = m[1].replace(',', '') ;
    try: return float(num) * UNITS[m[2].lower()]
    except ValueError: return None
OUT['quantities'] = {q: parse_q(q) for q in qs}

# ---------------------------------------------------------------- 4. constrained decoding: valid by construction, but whose distribution?
# A toy "model" over four complete outputs for a field restricted to codes {"A1","A2","B7"}. Tokens: A, B, 1, 2, 7, X.
# The model's own probabilities over sequences, restricted to valid ones and renormalized, are the target.
P1 = {'A': .30, 'B': .10, 'X': .60}                    # first token
P2 = {'A': {'1': .05, '2': .05, '9': .90}, 'B': {'7': .90, '1': .10}, 'X': {'1': 1.0}}
valid = {'A1', 'A2', 'B7'}
seq = {a + b: P1[a] * p for a, d in P2.items() for b, p in d.items()}
target = {s: seq[s] / sum(seq[v] for v in valid) for s in valid}
# token-level masking: at each step keep only tokens that can still lead to a valid string, renormalize locally
def masked():
    out = {}
    first = {t: P1[t] for t in P1 if any(v.startswith(t) for v in valid)}; z1 = sum(first.values())
    for a, pa in first.items():
        nxt = {b: p for b, p in P2[a].items() if a + b in valid}; z2 = sum(nxt.values())
        for b, pb in nxt.items(): out[a + b] = pa / z1 * pb / z2
    return out
mk = masked()
unconstrained_valid = sum(seq[v] for v in valid)
OUT['constrained'] = dict(unconstrained_valid_rate=unconstrained_valid, target=target, token_masking=mk,
                          kl=sum(target[s] * math.log(target[s] / mk[s]) for s in valid))

# ---------------------------------------------------------------- 5. weak supervision: label model vs majority vote
rng = np.random.default_rng(3); n = 5000; y = rng.choice([-1, 1], n, p=[.7, .3])
# five labeling functions: (accuracy, coverage); LFs 3 and 4 are near-copies of LF 2 (correlated, mediocre)
spec = [(.92, .25), (.85, .45), (.62, .7), (None, None), (None, None), (.75, .35)]
L = np.zeros((n, 6), int)
for j, (acc, cov) in enumerate(spec):
    if acc is None: continue
    hit = rng.random(n) < cov; ok = rng.random(n) < acc
    L[hit, j] = np.where(ok[hit], y[hit], -y[hit])
for j in (3, 4):                                       # copies of LF 2 with 5% independent flips
    L[:, j] = L[:, 2] * np.where(rng.random(n) < .05, -1, 1)
def majority(L):
    s = L.sum(1); return np.where(s > 0, 1, np.where(s < 0, -1, 0))
def dawid_skene(L, iters=50):
    k = L.shape[1]; acc = np.full(k, .7); prior = .5
    for _ in range(iters):
        lo = np.log(prior / (1 - prior)) + (L * np.log(acc / (1 - acc))).sum(1)
        q = 1 / (1 + np.exp(-lo))                      # P(y=+1)
        for j in range(k):
            c = L[:, j] != 0
            acc[j] = np.clip(((q * (L[:, j] == 1) + (1 - q) * (L[:, j] == -1))[c]).sum() / c.sum(), .51, .99)
        prior = q.mean()
    return np.where(q > .5, 1, -1), acc
def score(pred):
    c = pred != 0; return dict(accuracy=float((pred[c] == y[c]).mean()), coverage=float(c.mean()), accuracy_all=float((np.where(pred == 0, -1, pred) == y).mean()))
dsp, dsacc = dawid_skene(L)
cov = (L != 0).any(1)
OUT['weak'] = dict(n=n, positives=float((y == 1).mean()), majority=score(majority(L)), label_model=score(np.where(cov, dsp, 0)),
                   majority_without_copies=score(majority(L[:, [0, 1, 2, 5]])),
                   label_model_without_copies=score(np.where(cov, dawid_skene(L[:, [0, 1, 2, 5]])[0], 0)),
                   estimated_acc=dsacc.round(3).tolist(), true_acc=[float((L[L[:, j] != 0, j] == y[L[:, j] != 0]).mean()) for j in range(6)])
OUT['seconds'] = round(time.time() - T0, 1)
json.dump(OUT, open(f'{HERE}/demo41_out.json', 'w'), indent=1)
for k in ('blocking', 'linkage', 'linking', 'dates', 'quantities', 'constrained', 'weak', 'seconds'):
    v = OUT[k]
    if k == 'linkage': v = {a: b for a, b in v.items() if not a.startswith('weights')}
    print(k, json.dumps(v)[:900])
