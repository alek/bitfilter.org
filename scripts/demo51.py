# Demonstrations for article 4.03 (memory). Runs in about a minute plus OpenAlex requests (cached).
# 1. Forgetting-curve fits to Ebbinghaus's 1885 savings data.
# 2. Half-life regression and baselines on the first 600,000 rows of Duolingo's public
#    learning-traces data (Settles and Meeder 2016; Harvard Dataverse doi:10.7910/DVN/N8XJME),
#    streamed into scripts/demo51_data/hlr_head.csv. These rows cover a short span of time, not the full 13M.
# 3. A model-based comparison of review schedules on a synthetic learner (not data).
# 4. OpenAlex works per year for research phrases (no email sent; cached in scripts/demo51_openalex.json).
import json, os, math, time, urllib.request, urllib.parse, random
import numpy as np
from scipy.optimize import minimize, curve_fit
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = {}

# ---------- 1. Ebbinghaus ----------
# Savings (%) after relearning 8 lists of 13 nonsense syllables; intervals in hours (Ebbinghaus 1885, ch. 7).
T = np.array([0.33, 1.0, 8.8, 24.0, 48.0, 144.0, 744.0]); S = np.array([58.2, 44.2, 35.8, 33.7, 27.8, 25.4, 21.1])
models = {
 'exponential': (lambda t, a, b: a * np.exp(-b * t), [60, 0.01]),
 'exponential + floor': (lambda t, a, b, c: a * np.exp(-b * t) + c, [30, 0.1, 25]),
 'power': (lambda t, a, b: a * t ** (-b), [45, 0.2]),
 'Wickelgren power': (lambda t, a, b, c: a * (1 + b * t) ** (-c), [60, 1, 0.2]),
 'logarithmic': (lambda t, a, b: a - b * np.log(t), [45, 4]),
}
fits = []
for name, (f, p0) in models.items():
    p, _ = curve_fit(f, T, S, p0=p0, maxfev=20000)
    r = S - f(T, *p); rss = float((r ** 2).sum()); k = len(p); n = len(T)
    aic = n * math.log(rss / n) + 2 * k + (2 * k * (k + 1)) / (n - k - 1)
    fits.append({'model': name, 'params': [round(float(x), 4) for x in p], 'rmse': round(math.sqrt(rss / n), 2), 'aicc': round(aic, 2)})
OUT['ebbinghaus'] = {'t_hours': T.tolist(), 'savings': S.tolist(), 'fits': sorted(fits, key=lambda x: x['aicc'])}

# ---------- 2. Duolingo half-life regression ----------
import csv
rows = list(csv.DictReader(open(f'{HERE}/demo51_data/hlr_head.csv')))
p = np.array([float(r['p_recall']) for r in rows]); dt = np.array([float(r['delta']) for r in rows]) / 86400
seen = np.array([float(r['history_seen']) for r in rows]); corr = np.array([float(r['history_correct']) for r in rows])
wrong = seen - corr; users = np.array([r['user_id'] for r in rows]); langs = [r['learning_language'] for r in rows]
ts = np.array([int(r['timestamp']) for r in rows])
dt = np.maximum(dt, 1 / 86400 * 60)
rng = np.random.default_rng(51); uu = np.unique(users); test_u = set(rng.choice(uu, size=len(uu) // 5, replace=False))
te = np.array([u in test_u for u in users]); tr = ~te
X = np.stack([np.sqrt(1 + corr), np.sqrt(1 + wrong), np.ones_like(p)], 1)
hmin, hmax = 15 / 1440, 274.0
def hl_target(pp, d): return np.clip(-d / np.log2(np.clip(pp, 1e-4, 0.9999)), hmin, hmax)
def fit(kind, alpha=0.01, lam=0.1):
    def pred(th, idx):
        h = np.clip(2 ** (X[idx] @ th[:3]), hmin, hmax)
        if kind == 'hlr': return np.clip(2 ** (-dt[idx] / h), 1e-4, 0.9999), h
        c = math.exp(th[3]); return np.clip((1 + dt[idx] / (c * h)) ** (-c), 1e-4, 0.9999), h  # power-law, p(h)=... not exactly 0.5
    def loss(th):
        pp, h = pred(th, tr)
        return np.mean((pp - p[tr]) ** 2) + alpha * np.mean((np.log2(h) - np.log2(hl_target(p[tr], dt[tr]))) ** 2) + lam * np.sum(th[:3] ** 2) / tr.sum()
    th0 = np.zeros(3 if kind == 'hlr' else 4)
    th = minimize(loss, th0, method='L-BFGS-B').x
    return th, pred(th, te)[0]
def auc(y, s):
    o = np.argsort(s); r = np.empty(len(s)); r[o] = np.arange(1, len(s) + 1)
    pos = y == 1; n1 = pos.sum(); n0 = len(y) - n1
    return float((r[pos].sum() - n1 * (n1 + 1) / 2) / (n1 * n0))
yb = (p[te] > 0.5).astype(int)  # binarized, as in Settles and Meeder's AUC
res = []
const = np.full(te.sum(), p[tr].mean())
res.append({'model': 'constant (training mean)', 'mae': float(np.abs(const - p[te]).mean()), 'auc': 0.5})
lh = np.clip(2.0 ** (corr - wrong), hmin, hmax)[te]; lp = 2 ** (-dt[te] / lh)
res.append({'model': 'Leitner (h = 2^(correct - wrong) days)', 'mae': float(np.abs(lp - p[te]).mean()), 'auc': auc(yb, lp)})
ph = np.clip(2.0 ** (2.35 * seen - 16.46), hmin, hmax)[te]; pp_ = 2 ** (-dt[te] / ph)
res.append({'model': 'Pimsleur (h = 2^(2.35 seen - 16.46))', 'mae': float(np.abs(pp_ - p[te]).mean()), 'auc': auc(yb, pp_)})
th, hp = fit('hlr'); res.append({'model': 'half-life regression (3 features)', 'mae': float(np.abs(hp - p[te]).mean()), 'auc': auc(yb, hp), 'theta': th.round(3).tolist()})
th2, pp2 = fit('pow'); res.append({'model': 'power-law variant (4 parameters)', 'mae': float(np.abs(pp2 - p[te]).mean()), 'auc': auc(yb, pp2), 'theta': th2.round(3).tolist()})
for r in res: r['mae'] = round(r['mae'], 4); r['auc'] = round(r['auc'], 4)
# aggregate retention by elapsed time
bins = [0, 1/24, 1, 3, 7, 30, 90, 10000]; agg = []
for a_, b_ in zip(bins, bins[1:]):
    m = (dt >= a_) & (dt < b_); agg.append({'from_days': a_, 'to_days': b_, 'n': int(m.sum()), 'mean_recall': round(float(p[m].mean()), 4) if m.sum() else None})
OUT['duolingo'] = {'rows': len(rows), 'users': int(len(uu)), 'test_users': len(test_u), 'test_rows': int(te.sum()),
    'languages': sorted(set(langs)), 'span_hours': round((ts.max() - ts.min()) / 3600, 1), 'mean_recall': round(float(p.mean()), 4),
    'share_perfect': round(float((p == 1).mean()), 4), 'models': res, 'by_delta': agg}

# ---------- 3. Schedules on a synthetic learner (model-based) ----------
# Memory model: recall probability p = 2^(-t/h). On a successful review the half-life h is multiplied by
# 1 + G * (1 - p_at_review) * D (bigger gains when recall was harder: a "desirable difficulty"), with G = 4
# and item difficulty multiplier D ~ U(0.5, 1.5); on failure h drops to max(0.5, 0.3 h).
# Initial h after first study: 1 day. Horizon 365 days, then 30 days without review.
def simulate(policy, n=2000, days=365, seed=51):
    rnd = random.Random(seed); reviews = 0; end_p = []; later_p = []; fails = 0
    for i in range(n):
        D = rnd.uniform(0.5, 1.5); h = 1.0; t = 0.0; state = {'box': 0, 'ef': 2.5, 'n': 0, 'iv': 1.0}
        nxt = policy(state, h, None)
        while t + nxt <= days:
            t += nxt; pr = 2 ** (-nxt / h); ok = rnd.random() < pr; reviews += 1
            if ok: h *= 1 + 4 * (1 - pr) * D
            else: h = max(0.5, 0.3 * h); fails += 1
            nxt = policy(state, h, ok)
        gap = days - t; end_p.append(2 ** (-gap / h)); later_p.append(2 ** (-(gap + 30) / h))
    return {'reviews_per_item': round(reviews / n, 2), 'recall_day365': round(sum(end_p) / n, 3), 'recall_day395': round(sum(later_p) / n, 3), 'lapse_rate': round(fails / max(reviews, 1), 3)}
def fixed(k):
    return lambda s, h, ok: k
def leitner(s, h, ok):
    if ok is None: return 1
    s['box'] = min(s['box'] + 1, 7) if ok else 0
    return 2 ** s['box']
def sm2(s, h, ok):
    if ok is None: return 1
    q = 4 if ok else 1
    if q < 3: s['n'] = 0; s['iv'] = 1
    else:
        s['n'] += 1; s['iv'] = 1 if s['n'] == 1 else 6 if s['n'] == 2 else round(s['iv'] * s['ef'])
    s['ef'] = max(1.3, s['ef'] + 0.1 - (5 - q) * (0.08 + (5 - q) * 0.02))
    return s['iv']
def target(R):  # knows the true half-life: an upper bound for a fitted model such as HLR or FSRS
    return lambda s, h, ok: max(1.0, -h * math.log2(R))
pol = [('every 3 days', fixed(3)), ('every 14 days', fixed(14)), ('Leitner (1, 2, 4, ... 128 days)', leitner), ('SM-2', sm2),
       ('target 90% recall (true h)', target(0.9)), ('target 80% recall (true h)', target(0.8)), ('target 70% recall (true h)', target(0.7))]
OUT['schedules'] = [{'policy': n_, **simulate(f)} for n_, f in pol]

# ---------- 4. OpenAlex ----------
CACHE = f'{HERE}/demo51_openalex.json'
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
def oa(phrase):
    if phrase in cache: return cache[phrase]
    u = 'https://api.openalex.org/works?group_by=publication_year&filter=title_and_abstract.search:' + urllib.parse.quote('"' + phrase + '"') + ',publication_year:2005-2025'
    for k in range(4):
        try:
            d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'bitfilter-demo51'}), timeout=30)); break
        except Exception as e: time.sleep(3 + 3 * k)
    cache[phrase] = {g['key']: g['count'] for g in d['group_by']}; json.dump(cache, open(CACHE, 'w'), indent=0); time.sleep(1)
    return cache[phrase]
PH = ['retrieval practice', 'testing effect', 'spaced repetition', 'spacing effect', 'interleaved practice', 'method of loci',
      'targeted memory reactivation', 'closed-loop auditory stimulation', 'cognitive offloading', 'transactive memory',
      'memory rehabilitation', 'errorless learning', 'knowledge tracing', 'lifelogging']
def win(d, a_, b_): return sum(v for k, v in d.items() if a_ <= int(k) <= b_)
cnt = []
for ph in PH:
    d = oa(ph); cnt.append({'phrase': ph, 'rate_2010s': round(win(d, 2010, 2019) / 10, 1), 'rate_2020s': round(win(d, 2020, 2025) / 6, 1), 'by_year': d})
OUT['counts'] = {'retrieved': time.strftime('%B %-d, %Y'), 'phrases': cnt}
json.dump(OUT, open(f'{HERE}/demo51_out.json', 'w'), indent=1)
print(json.dumps({k: v for k, v in OUT.items() if k != 'counts'}, indent=1))
for c_ in cnt: print(c_['phrase'], c_['rate_2010s'], c_['rate_2020s'])
