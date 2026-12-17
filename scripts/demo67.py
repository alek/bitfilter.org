# Demonstrations for article 5.07 (applied research in quantitative trading). Synthetic data only; no
# market data, no network. Runs in well under a minute: python3 scripts/demo67.py
# 1. Selection bias: the best Sharpe ratio among N pure-noise strategies, the Bailey-Lopez de Prado
#    expected maximum, the deflated Sharpe ratio, and the probability of backtest overfitting (CSCV).
# 2. The fundamental law: realized information ratio of a daily cross-sectional strategy with IC 0.02.
# 3. Almgren-Chriss: optimal liquidation trajectories and the cost-risk frontier; linear vs square-root cost.
# 4. Covariance estimation: out-of-sample volatility of minimum-variance portfolios built from the sample
#    covariance, Ledoit-Wolf linear shrinkage, analytical nonlinear shrinkage (Ledoit-Wolf 2020), HRP and 1/N.
import json, os, itertools, math
import numpy as np, warnings
warnings.filterwarnings('ignore', category=RuntimeWarning)  # spurious matmul warnings from numpy 2.0 with Apple Accelerate
from scipy.stats import norm, skew, kurtosis
from scipy.cluster.hierarchy import linkage, leaves_list
from scipy.spatial.distance import squareform
from sklearn.covariance import LedoitWolf

OUT = {}
rng = np.random.default_rng(67)
EG = 0.5772156649

# ---------- 1. selection bias ----------
T = 1260  # five years of daily returns
def sr_ann(r): return r.mean(axis=0) / r.std(axis=0, ddof=1) * math.sqrt(252)
def exp_max_sr(n, var):  # expected maximum of n iid N(0, var) Sharpe estimates (Bailey and Lopez de Prado 2014)
    if n == 1: return 0.0
    return math.sqrt(var) * ((1 - EG) * norm.ppf(1 - 1 / n) + EG * norm.ppf(1 - 1 / (n * math.e)))
def psr(sr_obs, sr_bench, t, g3, g4):  # per-period Sharpe ratios
    return norm.cdf((sr_obs - sr_bench) * math.sqrt(t - 1) / math.sqrt(1 - g3 * sr_obs + (g4 - 1) / 4 * sr_obs ** 2))

Ns = [1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000]
trials = 40
best = {n: [] for n in Ns}
for _ in range(trials):
    R = rng.standard_normal((T, max(Ns))) * 0.01
    s = sr_ann(R)
    for n in Ns: best[n].append(float(s[:n].max()))
var_sr_ann = 252 / T  # variance of the annualized SR estimate under the null, approx
sel = []
for n in Ns:
    sel.append({'n': n, 'best_mean': float(np.mean(best[n])), 'best_p10': float(np.percentile(best[n], 10)),
                'best_p90': float(np.percentile(best[n], 90)), 'theory': exp_max_sr(n, var_sr_ann)})
# one concrete search: 1,000 noise strategies with fat tails (t, 4 dof); deflate the winner
R = rng.standard_t(4, (T, 1000)) * 0.01 / math.sqrt(2)
s = sr_ann(R); k = int(np.argmax(s)); r = R[:, k]
sr_p = r.mean() / r.std(ddof=1)
sr0 = exp_max_sr(1000, np.var(s / math.sqrt(252), ddof=1))
OUT['selection'] = {'T': T, 'trials': trials, 'rows': sel,
    'search': {'n': 1000, 'best_sr_ann': float(s[k]), 'naive_p': float(1 - norm.cdf(sr_p * math.sqrt(T - 1))),
               'sr0_ann': sr0 * math.sqrt(252), 'skew': float(skew(r)), 'kurt': float(kurtosis(r, fisher=False)),
               'dsr': float(psr(sr_p, sr0, T, skew(r), kurtosis(r, fisher=False)))}}

# probability of backtest overfitting by combinatorially symmetric cross-validation (Bailey et al. 2016)
def pbo(M, S=16):
    t = M.shape[0] // S * S; blocks = np.array_split(M[:t], S)
    logits = []; deg = []
    for c in itertools.combinations(range(S), S // 2):
        tr = np.vstack([blocks[i] for i in c]); te = np.vstack([blocks[i] for i in range(S) if i not in c])
        s_tr = tr.mean(0) / tr.std(0); s_te = te.mean(0) / te.std(0)
        n = int(np.argmax(s_tr)); rank = (s_te < s_te[n]).sum() + 0.5
        w = rank / M.shape[1]; logits.append(math.log(w / (1 - w))); deg.append((float(s_tr[n]), float(s_te[n])))
    logits = np.array(logits)
    return float((logits <= 0).mean()), deg
Mn = rng.standard_normal((T, 200)) * 0.01
p_noise, deg_noise = pbo(Mn)
Ms = Mn.copy(); Ms[:, 0] += 0.01 * 1.0 / math.sqrt(252)  # one true strategy, annualized SR 1
p_sig, _ = pbo(Ms)
Ms2 = Mn.copy(); Ms2[:, 0] += 0.01 * 2.0 / math.sqrt(252)
p_sig2, _ = pbo(Ms2)
OUT['pbo'] = {'n_strats': 200, 'S': 16, 'combos': len(deg_noise), 'pbo_noise': p_noise, 'pbo_sr1': p_sig, 'pbo_sr2': p_sig2,
              'is_oos_noise': [[a * math.sqrt(252), b * math.sqrt(252)] for a, b in deg_noise[::7]]}

# ---------- 2. fundamental law ----------
fl = []
for n_assets in [10, 30, 100, 300, 1000, 3000]:
    ic = 0.02; irs = []
    for _ in range(20):
        days = 252 * 3; pnl = np.empty(days)
        for d in range(days):
            z = rng.standard_normal(n_assets); f = ic * z + math.sqrt(1 - ic ** 2) * rng.standard_normal(n_assets)
            w = f - f.mean(); w /= np.abs(w).sum()
            pnl[d] = w @ z
        irs.append(pnl.mean() / pnl.std() * math.sqrt(252))
    fl.append({'n': n_assets, 'ir': float(np.mean(irs)), 'ir_sd': float(np.std(irs)), 'law': ic * math.sqrt(n_assets * 252)})
OUT['fundamental'] = {'ic': 0.02, 'rows': fl}

# ---------- 3. Almgren-Chriss ----------
X, Tdays, steps = 1_000_000, 1.0, 50
sigma = 0.02 * 50  # daily vol of 2% on a $50 stock, in dollars per share
eta = 5e-8         # temporary impact, dollars per share per (share/day): a one-day TWAP costs about 10 bp
tau = Tdays / steps
def ac_traj(lam):
    if lam == 0: return np.linspace(X, 0, steps + 1)
    kt = math.sqrt(lam * sigma ** 2 / eta)  # continuous-time approximation
    t = np.linspace(0, Tdays, steps + 1)
    return X * np.sinh(kt * (Tdays - t)) / math.sinh(kt * Tdays)
def cost_var(x):
    v = -np.diff(x) / tau
    return float(eta * (v ** 2).sum() * tau), float(sigma ** 2 * tau * (x[1:] ** 2).sum())
ac = []
for lam in [0, 5e-9, 2e-8, 5e-8, 2e-7, 5e-7, 2e-6, 5e-6]:
    x = ac_traj(lam); e, v = cost_var(x)
    ac.append({'lam': lam, 'cost': e, 'sd': math.sqrt(v), 'traj': [float(y) for y in x[::5]], 'half': float(np.interp(X / 2, x[::-1], np.linspace(0, Tdays, steps + 1)[::-1]))})
# linear vs square-root impact cost per share, as a function of participation Q/V (Y = 0.7, daily vol 2%)
qv = np.array([0.001, 0.003, 0.01, 0.03, 0.1, 0.2])
OUT['ac'] = {'X': X, 'sigma': sigma, 'eta': eta, 'rows': ac,
             'sqrt_bps': [float(1e4 * 0.7 * 0.02 * math.sqrt(q)) for q in qv],
             'lin_bps': [float(1e4 * 0.7 * 0.02 * math.sqrt(0.01) * q / 0.01) for q in qv], 'qv': qv.tolist()}

# ---------- 4. covariance estimation for minimum-variance portfolios ----------
def nl_shrink(Xd):
    n, p = Xd.shape; n -= 1  # demeaned data: n - 1 effective observations, as in Ledoit and Wolf (2020)
    S = Xd.T @ Xd / n
    lam, U = np.linalg.eigh(S)
    lam = np.maximum(lam[max(0, p - n):], 1e-12)
    m = min(p, n)
    L = np.tile(lam[:, None], (1, m)); h = n ** (-1 / 3); H = h * L.T
    x = (L - L.T) / H
    ft = (3 / 4 / math.sqrt(5)) * np.mean(np.maximum(1 - x ** 2 / 5, 0) / H, axis=1)
    with np.errstate(divide='ignore', invalid='ignore'):
        Hf = (-3 / 10 / math.pi) * x + (3 / 4 / math.sqrt(5) / math.pi) * (1 - x ** 2 / 5) * np.log(np.abs((math.sqrt(5) - x) / (math.sqrt(5) + x)))
    edge = np.isclose(np.abs(x), math.sqrt(5)); Hf[edge] = (-3 / 10 / math.pi) * x[edge]
    Hft = np.mean(Hf / H, axis=1)
    c = p / n
    if p <= n:
        d = lam / ((math.pi * c * lam * ft) ** 2 + (1 - c - math.pi * c * lam * Hft) ** 2)
    else:  # the p > n branch of Ledoit and Wolf (2020): null eigenvalues get one common value
        Hf0 = (1 / math.pi) * (3 / 10 / h ** 2 + 3 / 4 / math.sqrt(5) / h * (1 - 1 / 5 / h ** 2) * math.log((1 + math.sqrt(5) * h) / (1 - math.sqrt(5) * h))) * np.mean(1 / lam)
        d0 = 1 / (math.pi * (p - n) / n * Hf0)
        d = np.concatenate([np.full(p - n, d0), lam / (math.pi ** 2 * lam ** 2 * (ft ** 2 + Hft ** 2))])
    return (U * d) @ U.T
def gmv(C):
    w = np.linalg.solve(C, np.ones(len(C))); return w / w.sum()
def hrp(C):
    sd = np.sqrt(np.diag(C)); corr = C / np.outer(sd, sd)
    dist = np.sqrt(np.clip((1 - corr) / 2, 0, None)); np.fill_diagonal(dist, 0)
    order = leaves_list(linkage(squareform(dist, checks=False), 'single'))
    w = np.ones(len(C)); items = [list(order)]
    while items:
        items = [i[j:k] for i in items for j, k in ((0, len(i) // 2), (len(i) // 2, len(i))) if len(i) > 1]
        for a in range(0, len(items), 2):
            c0, c1 = items[a], items[a + 1]
            def cv(ix):
                sub = C[np.ix_(ix, ix)]; iv = 1 / np.diag(sub); iv /= iv.sum(); return iv @ sub @ iv
            v0, v1 = cv(c0), cv(c1); al = 1 - v0 / (v0 + v1)
            w[c0] *= al; w[c1] *= 1 - al
    return w / w.sum()
# true covariance: a market factor, 10 sector factors, heterogeneous idiosyncratic vol (daily units)
p = 200
B = np.column_stack([rng.normal(1, 0.3, p), np.kron(np.eye(10), np.ones((20, 1))) * rng.normal(0.6, 0.2, (p, 1))])
F = np.diag([0.01 ** 2] + [0.006 ** 2] * 10)
D = np.diag(rng.uniform(0.01, 0.03, p) ** 2)
Sig = B @ F @ B.T + D
Lc = np.linalg.cholesky(Sig)
cov_rows = []
for n_obs in [150, 250, 500, 1000]:
    res = {k: [] for k in ['sample', 'lw_linear', 'lw_nonlinear', 'hrp', 'equal', 'oracle']}
    for _ in range(10):
        Xs = (Lc @ rng.standard_normal((p, n_obs))).T; Xd = Xs - Xs.mean(0)
        ests = {'lw_linear': LedoitWolf().fit(Xd).covariance_, 'lw_nonlinear': nl_shrink(Xd)}
        if n_obs > p: ests['sample'] = Xd.T @ Xd / (n_obs - 1)
        W = {k: gmv(v) for k, v in ests.items()}
        W['hrp'] = hrp(Xd.T @ Xd / (n_obs - 1)); W['equal'] = np.ones(p) / p; W['oracle'] = gmv(Sig)
        for k, w in W.items(): res[k].append(math.sqrt(w @ Sig @ w * 252))
    cov_rows.append({'n_obs': n_obs, **{k: (float(np.mean(v)) if v else None) for k, v in res.items()}})
OUT['cov'] = {'p': p, 'rows': cov_rows}

json.dump(OUT, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'demo67_out.json'), 'w'), indent=1)
print(json.dumps({k: OUT[k] for k in ['pbo']}, indent=None)[:400])
print('selection', [(r['n'], round(r['best_mean'], 2), round(r['theory'], 2)) for r in sel])
print('search', OUT['selection']['search'])
print('fundamental', [(r['n'], round(r['ir'], 2), round(r['law'], 2)) for r in fl])
print('ac', [(r['lam'], round(r['cost']), round(r['sd']), round(r['half'], 2)) for r in ac])
print('cov', cov_rows)
