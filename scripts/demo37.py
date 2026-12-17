# Demonstrations for article 3.01 (causal inference in the age of AI).
# python3 scripts/demo37.py -> scripts/demo37_out.json. numpy, scipy and scikit-learn; about a minute.
# Every data set here is simulated; the point of each toy is stated next to it.
import json, os, time, warnings
import numpy as np
from scipy import optimize, stats
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import KFold
warnings.filterwarnings('ignore')
OUT = {}; T0 = time.time()

# ---------------------------------------------------------------- 1. double machine learning
# Partially linear model: Y = theta*D + g(X) + e,  D = m(X) + v, with nonlinear g and m sharing X.
# theta = 0.5. Compare (a) Y on D alone, (b) OLS of Y on D and linear X, (c) residual-on-residual
# with random forests fitted and evaluated on the same data (no cross-fitting), (d) DML with 5-fold
# cross-fitting. 40 replications, n = 1,000, 10 covariates.
THETA = 0.5
def gen(n, rng):
    X = rng.normal(size=(n, 10))
    m = np.tanh(2 * X[:, 0]) + 0.5 * X[:, 1] ** 2 - 0.5
    g = 1.5 * np.tanh(2 * X[:, 0]) + np.sin(2 * X[:, 1]) + X[:, 1] ** 2
    D = m + rng.normal(size=n)
    Y = THETA * D + g + rng.normal(size=n)
    return X, D, Y
def rf(): return RandomForestRegressor(n_estimators=80, min_samples_leaf=5, n_jobs=-1, random_state=0)
def rr(yres, dres):
    th = (dres @ yres) / (dres @ dres)
    eps = yres - th * dres
    se = np.sqrt(np.mean(dres**2 * eps**2) / len(dres)) / np.mean(dres**2)
    return th, se
res = {k: [] for k in ('naive', 'ols', 'no_crossfit', 'dml')}
rng = np.random.default_rng(1)
for rep in range(40):
    X, D, Y = gen(1000, rng)
    th = np.polyfit(D, Y, 1)[0]; res['naive'].append((th, np.nan))
    Z = np.column_stack([np.ones(len(D)), D, X]); b = np.linalg.lstsq(Z, Y, rcond=None)[0]
    e = Y - Z @ b; V = np.linalg.inv(Z.T @ Z) * (e @ e) / (len(Y) - Z.shape[1]); res['ols'].append((b[1], np.sqrt(V[1, 1])))
    ly = rf().fit(X, Y).predict(X); md = rf().fit(X, D).predict(X)
    res['no_crossfit'].append(rr(Y - ly, D - md))
    yr, dr = np.zeros_like(Y), np.zeros_like(D)
    for tr, te in KFold(5, shuffle=True, random_state=rep).split(X):
        yr[te] = Y[te] - rf().fit(X[tr], Y[tr]).predict(X[te])
        dr[te] = D[te] - rf().fit(X[tr], D[tr]).predict(X[te])
    res['dml'].append(rr(yr, dr))
OUT['dml'] = {}
for k, v in res.items():
    a = np.array(v)
    cov = float(np.mean(np.abs(a[:, 0] - THETA) <= 1.96 * a[:, 1])) if not np.isnan(a[0, 1]) else None
    OUT['dml'][k] = dict(mean=float(a[:, 0].mean()), sd=float(a[:, 0].std()), coverage=cov)
OUT['dml']['theta'] = THETA; OUT['dml']['reps'] = 40; OUT['dml']['n'] = 1000

# ---------------------------------------------------------------- 2. staggered difference-in-differences
# 10 periods, two cohorts of 50 units: early (treated from t=3) and late (treated from t=8); nobody is
# never treated. The effect grows by 1 each period after adoption (dynamic effects). Unit and time
# fixed effects plus noise. Two-way fixed effects (TWFE) vs a Callaway–Sant'Anna-style estimator that
# compares each cohort only with not-yet-treated units, then averages ATT(g,t) over treated cells.
rng = np.random.default_rng(2)
Tn, G = 10, {3: 50, 8: 50}
rows = []
for g, n in G.items():
    for i in range(n):
        a = rng.normal()
        for t in range(1, Tn + 1):
            eff = (t - g + 1) * 1.0 if t >= g else 0.0
            rows.append((len(rows) // Tn, g, t, a + 0.3 * t + eff + rng.normal(0, 0.5), eff))
R = np.array(rows); unit, coh, tt, y, eff = R[:, 0].astype(int), R[:, 1], R[:, 2], R[:, 3], R[:, 4]
treated = (tt >= coh).astype(float)
# TWFE: regress y on treated + unit dummies + time dummies (via double demeaning on a balanced panel)
def demean2(v):
    m_u = np.bincount(unit, v) / np.bincount(unit); m_t = np.array([v[tt == s].mean() for s in range(1, Tn + 1)])
    return v - m_u[unit] - m_t[(tt - 1).astype(int)] + v.mean()
yd, dd = demean2(y), demean2(treated)
twfe = float(dd @ yd / (dd @ dd))
true_att = float(eff[treated == 1].mean())
# CS-style ATT(g,t) with not-yet-treated controls and base period g-1
def ybar(mask, t): return y[mask & (tt == t)].mean()
cells = []
for g in G:
    for t in range(g, Tn + 1):
        ctrl = coh > t                       # not yet treated at t
        if not ctrl.any(): continue
        tr = coh == g
        att = (ybar(tr, t) - ybar(tr, g - 1)) - (ybar(ctrl, t) - ybar(ctrl, g - 1))
        cells.append((g, t, att, float(eff[tr & (tt == t)].mean())))
cs = float(np.mean([c[2] for c in cells])); cs_true = float(np.mean([c[3] for c in cells]))
OUT['did'] = dict(twfe=twfe, true_att_all=true_att, cs=cs, cs_true=cs_true, cells=len(cells),
                  note='CS-style average covers only cells with a not-yet-treated comparison group (late cohort has none after t=7)')

# ---------------------------------------------------------------- 3. varsortability
# Random linear structural equation models on 10 variables (Erdos-Renyi DAG, expected 2 parents each),
# edge weights uniform in +-[0.5, 2], unit-variance Gaussian noise. "Discovery" by sorting variables
# by marginal variance: count edges whose direction agrees with the sort. Repeat after standardizing.
def sem(rng, d=10, p=0.4, n=2000):
    order = rng.permutation(d); A = np.zeros((d, d))
    for i in range(d):
        for j in range(i + 1, d):
            if rng.random() < p: A[order[i], order[j]] = rng.uniform(0.5, 2) * rng.choice([-1, 1])
    X = np.zeros((n, d))
    for k in order: X[:, k] = X @ A[:, k] + rng.normal(size=n)
    return A, X
def agree(A, X):
    v = X.var(0); e = np.argwhere(A != 0)
    return np.mean([v[i] < v[j] for i, j in e]) if len(e) else np.nan
rng = np.random.default_rng(3); raw, std = [], []
for _ in range(200):
    A, X = sem(rng); raw.append(agree(A, X)); std.append(agree(A, X / X.std(0) * (1 + 1e-9 * rng.normal(size=X.shape[1]))))
OUT['varsort'] = dict(raw=float(np.nanmean(raw)), standardized=float(np.nanmean(std)), graphs=200)

# ---------------------------------------------------------------- 4. prediction-powered inference
# Estimate a population mean (share of documents with some property, true 0.30). 300 human labels;
# 20,000 unlabeled items scored by a model that is 85% accurate but over-predicts positives.
# Compare: labels only (classical), model predictions only (naive), and PPI (Angelopoulos et al. 2023):
# mean of predictions on the unlabeled set, corrected by the mean label-minus-prediction on labeled data.
rng = np.random.default_rng(4); p = 0.30; n, N = 300, 20000
def predict(yv):
    flip = rng.random(len(yv)) < np.where(yv == 1, 0.05, 0.20)   # misses 5% of positives, flags 20% of negatives
    return np.where(flip, 1 - yv, yv).astype(float)
cov = {k: [] for k in ('classical', 'naive', 'ppi')}; wid = {k: [] for k in cov}
for _ in range(1000):
    yl = (rng.random(n) < p).astype(float); fl = predict(yl)
    yu = (rng.random(N) < p).astype(float); fu = predict(yu)
    est = {'classical': (yl.mean(), yl.std(ddof=1) / np.sqrt(n)),
           'naive': (fu.mean(), fu.std(ddof=1) / np.sqrt(N)),
           'ppi': (fu.mean() + (yl - fl).mean(), np.sqrt(fu.var(ddof=1) / N + (yl - fl).var(ddof=1) / n))}
    for k, (m, s) in est.items():
        cov[k].append(abs(m - p) <= 1.96 * s); wid[k].append(2 * 1.96 * s)
OUT['ppi'] = {k: dict(coverage=float(np.mean(cov[k])), width=float(np.mean(wid[k]))) for k in cov}
OUT['ppi'].update(true=p, n=n, N=N, reps=1000)

# ---------------------------------------------------------------- 5. synthetic control
# Factor model: 30 donor units and one treated unit, 40 periods, treatment at period 31 with effect -2.
# The treated unit loads more heavily on a common factor that trends upward, so plain difference-in-
# differences against the donor average is biased; synthetic control reweights donors to match the
# pre-period path. Weights nonnegative and summing to one (SLSQP).
rng = np.random.default_rng(5); J, Tp, T = 30, 30, 40
f = np.column_stack([np.linspace(0, 3, T), np.sin(np.arange(T) / 3)])
L = rng.uniform(0, 1.5, (J, 2)); L1 = np.array([1.3, 1.0])
Yd = L @ f.T + rng.normal(0, 0.15, (J, T)) + rng.normal(0, 0.5, (J, 1))
y1 = L1 @ f.T + rng.normal(0, 0.15, T) + 0.3; y1[Tp:] += -2.0
obj = lambda w: np.sum((y1[:Tp] - w @ Yd[:, :Tp]) ** 2)
w = optimize.minimize(obj, np.full(J, 1 / J), bounds=[(0, 1)] * J, constraints=[{'type': 'eq', 'fun': lambda w: w.sum() - 1}], method='SLSQP').x
sc = float(np.mean(y1[Tp:] - w @ Yd[:, Tp:]))
did = float((y1[Tp:].mean() - y1[:Tp].mean()) - (Yd[:, Tp:].mean() - Yd[:, :Tp].mean()))
OUT['synth'] = dict(true=-2.0, sc=sc, did=did, donors_used=int((w > 0.01).sum()),
                    pre_rmse=float(np.sqrt(obj(w) / Tp)), path=[[float(a), float(b)] for a, b in zip(y1, w @ Yd)],
                    donor_mean=[float(v) for v in Yd.mean(0)])

OUT['seconds'] = round(time.time() - T0, 1)
json.dump(OUT, open(os.path.join(os.path.dirname(__file__), 'demo37_out.json'), 'w'), indent=1)
print(json.dumps({k: v for k, v in OUT.items() if k != 'synth'}, indent=1))
print('synth', {k: v for k, v in OUT['synth'].items() if k not in ('path', 'donor_mean')})
