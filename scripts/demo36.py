# Demonstrations for article 2.12 (quantitative finance research since 2021).
# python3 scripts/demo36.py -> scripts/demo36_out.json. numpy + scipy, runs in well under a minute.
# Every input is synthetic and every parameter is an assumption stated in the code.
import json, math, os, time, warnings
import numpy as np
from scipy import optimize, stats
warnings.filterwarnings('ignore')
OUT = {}; T0 = time.time()

# ---------------------------------------------------------------- 1. roughness of volatility
# Estimate H from the scaling of increments of log-volatility, as in Gatheral, Jaisson and
# Rosenbaum: m(q, D) = mean |log s(t+D) - log s(t)|^q ~ D^(q H). Three series of 4,000 "days":
#  (a) log-vol = fractional Brownian motion, H = 0.1 (rough by construction)
#  (b) log-vol = Ornstein-Uhlenbeck (Markov, H = 0.5), observed exactly
#  (c) the same OU log-vol, but observed only through daily realized variance from 78
#      five-minute returns: the proxy a real study has to use.
rng = np.random.default_rng(1)
def fgn(n, H, rng):
    # fractional Gaussian noise by circulant embedding (Davies-Harte)
    k = np.arange(n + 1)
    g = 0.5 * ((k + 1.0) ** (2 * H) - 2 * k ** (2 * H) + np.abs(k - 1.0) ** (2 * H))
    c = np.concatenate([g, g[-2:0:-1]]); lam = np.fft.fft(c).real; lam[lam < 0] = 0
    m = len(c); z = rng.normal(size=m) + 1j * rng.normal(size=m)
    return (np.fft.fft(np.sqrt(lam / m) * z).real)[:n]
def est_H(x, lags=range(1, 11), q=2.0):
    ld = np.log(list(lags)); lm = [np.log(np.mean(np.abs(x[l:] - x[:-l]) ** q)) for l in lags]
    return float(np.polyfit(ld, lm, 1)[0] / q), [float(v) for v in lm]
N = 4000
lv_rough = 0.3 * np.cumsum(fgn(N, 0.1, rng)) * N ** -0.1 * 8 + math.log(0.2)
# OU log-vol: mean reversion 0.05 per day, vol of log-vol 0.12 per sqrt day
lv_ou = np.zeros(N); lv_ou[0] = math.log(0.2)
for t in range(1, N): lv_ou[t] = lv_ou[t-1] + 0.05 * (math.log(0.2) - lv_ou[t-1]) + 0.12 * rng.normal()
# realized variance from 78 intraday returns with the day's spot vol (annualized -> per 5 min)
sig5 = np.exp(lv_ou) / math.sqrt(252 * 78)
rv = (rng.normal(size=(N, 78)) * sig5[:, None]) ** 2
lv_proxy = 0.5 * np.log(rv.sum(1) * 252)
Hs = {}
for name, x in (('fBm, H = 0.1', lv_rough), ('OU, exact', lv_ou), ('OU, via realized variance', lv_proxy)):
    Hs[name] = est_H(x)
OUT['rough'] = {k: dict(H=v[0], logm=v[1]) for k, v in Hs.items()}

# ---------------------------------------------------------------- 2. hedging with costs
# Short one at-the-money 30-day call, S0 = 100, sigma = 20%, r = 0, daily rebalancing,
# proportional cost 0.2% of traded value. Strategies: no hedge; Black-Scholes delta every day;
# delta with a no-trade band of half-width w (only trade back to the band edge), w chosen to
# minimize the 95% CVaR of the loss on a training set, then tested on fresh paths.
from scipy.stats import norm
def bs_call(S, K, tau, s):
    tau = np.maximum(tau, 1e-12); d1 = (np.log(S / K) + 0.5 * s * s * tau) / (s * np.sqrt(tau)); return S * norm.cdf(d1) - K * norm.cdf(d1 - s * np.sqrt(tau)), norm.cdf(d1)
def paths(n, rng, steps=30, s=0.2):
    dt = 1 / 252; z = rng.normal(size=(n, steps))
    return 100 * np.exp(np.cumsum(np.c_[np.zeros(n), (-0.5 * s * s * dt) + s * math.sqrt(dt) * z], 1))
def hedge_pnl(S, w, cost=0.002, s=0.2, hedge=True):
    n, m = S.shape; steps = m - 1; dt = 1 / 252; K = 100.0
    prem, _ = bs_call(np.array(100.0), K, steps * dt, s)
    pos = np.zeros(n); cash = np.full(n, float(prem)); tc = np.zeros(n)
    for t in range(steps):
        _, d = bs_call(S[:, t], K, (steps - t) * dt, s)
        target = np.clip(pos, d - w, d + w) if hedge else np.zeros(n)
        trade = target - pos; c = cost * np.abs(trade) * S[:, t]
        cash -= trade * S[:, t] + c; tc += c; pos = target
    pnl = cash + pos * S[:, -1] - cost * np.abs(pos) * S[:, -1] - np.maximum(S[:, -1] - K, 0)
    return pnl, tc
def cvar(p, a=0.95): l = -p; q = np.quantile(l, a); return float(l[l >= q].mean())
tr = paths(20000, np.random.default_rng(2)); te = paths(20000, np.random.default_rng(3))
grid = np.round(np.arange(0, 0.31, 0.02), 2)
cv = [cvar(hedge_pnl(tr, w)[0]) for w in grid]; wbest = float(grid[int(np.argmin(cv))])
res = {}
for lab, w, hdg in (('no hedge', 0, False), ('daily delta', 0.0, True), (f'band, w = {wbest:.2f}', wbest, True)):
    p, tc = hedge_pnl(te, w, hedge=hdg)
    res[lab] = dict(mean=float(p.mean()), std=float(p.std()), cvar95=cvar(p), costs=float(tc.mean()), hist=np.histogram(p, bins=60, range=(-8, 4))[0].tolist())
OUT['hedge'] = dict(grid=grid.tolist(), cvar_train=cv, wbest=wbest, test=res, premium=float(bs_call(np.array(100.0), 100.0, 30 / 252, 0.2)[0]))

# ---------------------------------------------------------------- 3. Hawkes order flow
# Exponential Hawkes process: intensity lam(t) = mu + sum alpha*beta*exp(-beta (t - t_i)).
# Branching ratio n = alpha = 0.8 (each event triggers 0.8 more on average). Simulate by
# Ogata thinning over 2,000 seconds, then recover parameters by maximum likelihood.
def hawkes(mu, a, b, Tend, rng):
    t, ev, lam_ex = 0.0, [], 0.0
    while True:
        lbar = mu + lam_ex
        w = rng.exponential(1 / lbar); t += w; lam_ex *= math.exp(-b * w)
        if t > Tend: break
        if rng.random() * lbar <= mu + lam_ex:
            ev.append(t); lam_ex += a * b
    return np.array(ev)
def nll(p, ev, Tend):
    mu, a, b = np.exp(p); A = 0.0; ll = 0.0; last = 0.0
    for ti in ev:
        A *= math.exp(-b * (ti - last)); ll += math.log(mu + a * b * A); A += 1; last = ti
    comp = mu * Tend + a * np.sum(1 - np.exp(-b * (Tend - ev)))
    return -(ll - comp)
hr = np.random.default_rng(4); Tend = 2000.0
ev = hawkes(0.5, 0.8, 2.0, Tend, hr)
fit = optimize.minimize(nll, np.log([1.0, 0.5, 1.0]), args=(ev, Tend), method='Nelder-Mead', options=dict(maxiter=600))
mu_h, a_h, b_h = np.exp(fit.x)
pois = np.sort(hr.uniform(0, Tend, len(ev)))
def fano(e, win=10.0): c = np.histogram(e, bins=np.arange(0, Tend + win, win))[0]; return float(c.var() / c.mean())
grid_t = np.linspace(0, 120, 600)
lam_path = [0.5 + sum(0.8 * 2.0 * math.exp(-2.0 * (g - s)) for s in ev[(ev < g) & (ev > g - 10)]) for g in grid_t]
OUT['hawkes'] = dict(n_events=int(len(ev)), true=dict(mu=0.5, n=0.8, beta=2.0), fit=dict(mu=float(mu_h), n=float(a_h), beta=float(b_h)),
                     fano_hawkes=fano(ev), fano_poisson=fano(pois), expected_rate=0.5 / (1 - 0.8), rate=len(ev) / Tend,
                     lam_path=[round(float(x), 3) for x in lam_path], events_120=[float(x) for x in ev[ev < 120]])

# ---------------------------------------------------------------- 4. the factor zoo
# 2,000 candidate factors tested on 50 years of monthly data. 1,900 have no premium; 100
# have a true Sharpe ratio of 0.4 per year. Count discoveries under three rules.
fz = np.random.default_rng(5); Tm = 600; nf, nt = 2000, 100
sr = np.r_[np.zeros(nf - nt), np.full(nt, 0.4 / math.sqrt(12))]
tst = sr * math.sqrt(Tm) + fz.normal(size=nf)
pv = 2 * (1 - stats.norm.cdf(np.abs(tst)))
def bhy(p, q=0.05):
    m = len(p); c = np.sum(1 / np.arange(1, m + 1)); o = np.argsort(p); thr = q * np.arange(1, m + 1) / (m * c)
    ok = p[o] <= thr; k = np.max(np.nonzero(ok)[0]) + 1 if ok.any() else 0; s = np.zeros(m, bool); s[o[:k]] = True; return s
rules = {'t > 1.96': np.abs(tst) > 1.96, 't > 3.0': np.abs(tst) > 3.0, 'BHY, 5% FDR': bhy(pv)}
istrue = np.r_[np.zeros(nf - nt, bool), np.ones(nt, bool)]
OUT['zoo'] = dict(nf=nf, nt=nt, months=Tm, rules={k: dict(found=int(v.sum()), false=int((v & ~istrue).sum()), true=int((v & istrue).sum())) for k, v in rules.items()},
                  hist_null=np.histogram(tst[~istrue], bins=40, range=(-5, 8))[0].tolist(), hist_true=np.histogram(tst[istrue], bins=40, range=(-5, 8))[0].tolist())

# ---------------------------------------------------------------- 5. the virtue of complexity
# Returns depend weakly and nonlinearly on 15 persistent predictors (true out-of-sample R^2 of the
# best possible forecast: about 1%). Forecast with ridge regression on P random Fourier features,
# trained on a rolling 120-month window over 1,200 months; c = P / 120 is "complexity".
# Two shrinkage levels: nearly ridgeless (1e-3) and moderate (1). Mean over 5 independent worlds.
def world(seed):
    cz = np.random.default_rng(seed); Ttot, d = 1200, 15
    X = np.zeros((Ttot, d)); X[0] = cz.normal(size=d)
    for t in range(1, Ttot): X[t] = 0.9 * X[t-1] + math.sqrt(1 - 0.81) * cz.normal(size=d)
    wv = cz.normal(size=d) / math.sqrt(d)
    f = 0.25 * np.sin(X @ wv * 1.5) + 0.15 * np.tanh(X[:, 0] * X[:, 1])
    R = np.r_[0.6 * f[:-1] + cz.normal(size=Ttot - 1), 0.0]
    Wf = cz.normal(size=(d, 12000)) * 0.6; bf = cz.uniform(0, 2 * math.pi, 12000)
    return X, R, Wf, bf
Win = 120; Ps = (2, 6, 12, 30, 60, 120, 240, 600, 1200, 3000, 12000)
comp = {1e-3: [], 1.0: []}
worlds = [world(60 + k) for k in range(5)]
for lam in comp:
    for P in Ps:
        r2s, shs = [], []
        for X, R, Wf, bf in worlds:
            Z = math.sqrt(2) * np.cos(X @ Wf[:, :P] + bf[:P]); preds, rets = [], []
            for t in range(Win, len(R) - 1):
                Zt = Z[t - Win:t]; al = np.linalg.solve(Zt @ Zt.T / P + lam * np.eye(Win), R[t - Win:t])
                preds.append(float(Z[t] @ Zt.T @ al / P)); rets.append(R[t])
            preds, rets = np.array(preds), np.array(rets); s_ = preds * rets
            r2s.append(1 - np.sum((rets - preds) ** 2) / np.sum(rets ** 2)); shs.append(s_.mean() / s_.std() * math.sqrt(12))
        comp[lam].append(dict(P=P, c=P / Win, r2=float(np.mean(r2s)), sharpe=float(np.mean(shs)), sharpe_sd=float(np.std(shs))))
OUT['complexity'] = {str(k): v for k, v in comp.items()}

# ---------------------------------------------------------------- 6. loss-versus-rebalancing
# A constant-product pool (x*y = k) holding a risky asset and cash. The price follows a
# geometric Brownian motion with 80% annual volatility; after every 12-second block an
# arbitrageur trades the pool back to the market price (no fees). LVR = the arbitrageur's
# profit, i.e. what the liquidity providers lose against holding a rebalancing portfolio.
# Theory (Milionis et al.): instantaneous LVR rate = sigma^2 / 8 of pool value.
lr = np.random.default_rng(7); s_ann = 0.8; blocks_per_year = 365 * 24 * 300; dtb = 1 / blocks_per_year
nb = 300 * 24 * 30   # 30 days of blocks
paths_lvr = []
for rep in range(20):
    z = lr.normal(size=nb); logp = np.cumsum(-0.5 * s_ann ** 2 * dtb + s_ann * math.sqrt(dtb) * z)
    p = 1000 * np.exp(np.r_[0, logp]); L = 1.0   # liquidity: x = L/sqrt(P), y = L*sqrt(P)
    x0, y0 = L / np.sqrt(p[:-1]), L * np.sqrt(p[:-1]); x1, y1 = L / np.sqrt(p[1:]), L * np.sqrt(p[1:])
    # arbitrageur buys (x0 - x1) of the asset from the pool for (y1 - y0) cash, values it at p[1:]
    lvr = (x0 - x1) * p[1:] - (y1 - y0)
    V = 2 * L * np.sqrt(p[:-1])
    paths_lvr.append(dict(cum=np.cumsum(lvr / V)[:: 300 * 24].tolist(), total=float(np.sum(lvr / V))))
theory_30d = s_ann ** 2 / 8 * 30 / 365
OUT['lvr'] = dict(sigma=s_ann, mean_30d=float(np.mean([q['total'] for q in paths_lvr])), sd_30d=float(np.std([q['total'] for q in paths_lvr])),
                  theory_30d=theory_30d, annual_theory=s_ann ** 2 / 8, curves=[q['cum'] for q in paths_lvr[:8]])

OUT['seconds'] = round(time.time() - T0, 1)
json.dump(OUT, open(os.path.join(os.path.dirname(__file__), 'demo36_out.json'), 'w'), indent=1)
print('rough', {k: round(v['H'], 3) for k, v in OUT['rough'].items()})
print('hedge', OUT['hedge']['wbest'], {k: {a: round(b, 3) for a, b in v.items() if a != 'hist'} for k, v in OUT['hedge']['test'].items()})
print('hawkes', OUT['hawkes']['n_events'], OUT['hawkes']['fit'], round(OUT['hawkes']['fano_hawkes'], 2), round(OUT['hawkes']['fano_poisson'], 2))
print('zoo', OUT['zoo']['rules'])
for k, v in OUT['complexity'].items(): print('complexity', k, [(c['P'], round(c['r2'], 3), round(c['sharpe'], 2)) for c in v])
print('lvr', OUT['lvr']['mean_30d'], OUT['lvr']['sd_30d'], OUT['lvr']['theory_30d'], 'seconds', OUT['seconds'])
