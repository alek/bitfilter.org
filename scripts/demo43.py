# Demonstrations for article 3.07 (theoretical limits of large language models).
# python3 scripts/demo43.py -> scripts/demo43_out.json. numpy only; toys with stated assumptions; seconds.
import json, os, time, math, itertools, warnings
import numpy as np
warnings.filterwarnings('ignore')   # numpy+Accelerate on Apple silicon emits spurious matmul warnings
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = {}; T0 = time.time()

# ---------------------------------------------------------------- 1. sensitivity, and learning parity vs majority
n = 16
X = ((np.arange(2**n)[:, None] >> np.arange(n)) & 1).astype(np.int8)
funcs = {
    'parity': lambda X: X.sum(1) % 2,
    'majority': lambda X: (X.sum(1) * 2 > X.shape[1]).astype(int),
    'first = last': lambda X: (X[:, 0] == X[:, -1]).astype(int),
    'AND of all bits': lambda X: X.all(1).astype(int),
}
sens = {}
for name, f in funcs.items():
    y = f(X); s = 0
    for i in range(n):
        s += (y != f(X ^ (np.arange(n) == i))).mean()   # flip bit i on every input
    sens[name] = float(s)
OUT['sensitivity'] = dict(n=n, avg=sens)

def train_mlp(nbits, target, steps=3000, hidden=128, seed=0):
    r = np.random.default_rng(seed)
    W1 = r.normal(0, 1 / math.sqrt(nbits), (nbits, hidden)); b1 = np.zeros(hidden)
    W2 = r.normal(0, 1 / math.sqrt(hidden), hidden); b2 = 0.0
    P = [W1, b1, W2]; m = [np.zeros_like(p) for p in P]; v = [np.zeros_like(p) for p in P]; mb, vb = 0.0, 0.0
    lr, B = 3e-3, 256
    for t in range(1, steps + 1):
        x = r.integers(0, 2, (B, nbits)).astype(float); y = target(x.astype(int)).astype(float)
        xs = 2 * x - 1
        h = np.maximum(xs @ W1 + b1, 0); z = h @ W2 + b2; p = 1 / (1 + np.exp(-z)); g = (p - y) / B
        gW2 = h.T @ g; gb2 = g.sum(); gh = np.outer(g, W2) * (h > 0); gW1 = xs.T @ gh; gb1 = gh.sum(0)
        for k, gr in enumerate((gW1, gb1, gW2)):
            m[k] = 0.9 * m[k] + 0.1 * gr; v[k] = 0.999 * v[k] + 0.001 * gr ** 2
            P[k] -= lr * (m[k] / (1 - 0.9 ** t)) / (np.sqrt(v[k] / (1 - 0.999 ** t)) + 1e-8)
        mb = 0.9 * mb + 0.1 * gb2; vb = 0.999 * vb + 0.001 * gb2 ** 2; b2 -= lr * (mb / (1 - 0.9 ** t)) / (math.sqrt(vb / (1 - 0.999 ** t)) + 1e-8)
        W1, b1, W2 = P
    xt = r.integers(0, 2, (4000, nbits)); zt = np.maximum((2 * xt - 1) @ W1 + b1, 0) @ W2 + b2
    return float(((zt > 0).astype(int) == target(xt)).mean())
learn = {}
for nb in (4, 8, 12, 16, 20, 24):
    learn[nb] = dict(parity=train_mlp(nb, lambda x: x.sum(1) % 2),
                     majority=train_mlp(nb + (1 - nb % 2), lambda x: (x.sum(1) * 2 > x.shape[1]).astype(int)))
OUT['learn'] = dict(steps=3000, batch=256, hidden=128, rows=learn)

# ---------------------------------------------------------------- 2. softmax bottleneck: rank of log-probabilities
r = np.random.default_rng(1)
d, V, C = 64, 5000, 400
H = r.normal(0, 1, (C, d)); Wout = r.normal(0, 1 / math.sqrt(d), (d, V))
logits = H @ Wout; logp = logits - np.log(np.exp(logits - logits.max(1, keepdims=True)).sum(1, keepdims=True)) - logits.max(1, keepdims=True)
sv = np.linalg.svd(logp, compute_uv=False)
OUT['bottleneck'] = dict(hidden=d, vocab=V, contexts=C, numerical_rank=int((sv > sv[0] * 1e-9).sum()),
                         sv_ratio_at_d_plus_1=float(sv[d] / sv[0]), sv_ratio_at_d_plus_2=float(sv[d + 1] / sv[0]))

# ---------------------------------------------------------------- 3. calibrated models must hallucinate (Good-Turing toy)
# 200,000 people, each with one birthday (an arbitrary fact). A corpus mentions people with Zipf-like
# popularity. A model that is calibrated in Kalai and Vempala's sense must put about the Good-Turing
# missing mass of its probability on statements about people it never saw, and for those it can only guess.
P = 200_000; pop = 1 / np.arange(1, P + 1) ** 1.1; pop /= pop.sum()
gt = []
for M in (20_000, 100_000, 500_000, 2_500_000):
    counts = np.bincount(r.choice(P, M, p=pop), minlength=P)
    mono = (counts == 1).sum() / M                     # fraction of mentions that are singletons
    unseen_mass = pop[counts == 0].sum()                # true probability of an unseen person
    halluc = unseen_mass * (364 / 365)                  # calibrated generator guessing birthdays of unseen people
    gt.append(dict(M=M, monofact=float(mono), unseen_mass=float(unseen_mass), hallucination=float(halluc)))
OUT['goodturing'] = gt

# ---------------------------------------------------------------- 4. scaling-law extrapolation
# Synthetic losses L(N) = E + A N^-alpha with E=1.69, A=406, alpha=0.34 (Chinchilla-like) and 1% noise.
# Fit on N in [1e7, 1e9]; predict at 1e11 and 1e12; bootstrap the fit.
E0, A0, a0 = 1.69, 406.4, 0.34
Ns = np.logspace(7, 9, 12)
def fit(N, L):
    Eg = np.linspace(0.8, 2.2, 141)[:, None]; best = None
    for a in np.linspace(0.1, 0.7, 241):
        y = L[None, :] - Eg; ok = (y > 0).all(1)
        A = np.exp(np.mean(np.log(np.where(y > 0, y, 1)) + a * np.log(N)[None, :], 1))
        err = ((Eg + A[:, None] * N[None, :] ** -a - L[None, :]) ** 2).sum(1); err[~ok] = np.inf
        k = int(np.argmin(err))
        if best is None or err[k] < best[0]: best = (err[k], float(Eg[k, 0]), float(A[k]), float(a))
    return best[1:]
Lobs = E0 + A0 * Ns ** -a0; Lobs = Lobs * (1 + 0.01 * r.normal(0, 1, len(Ns)))
boot = []
for b in range(200):
    idx = r.integers(0, len(Ns), len(Ns))
    E, A, a = fit(Ns[idx], Lobs[idx]); boot.append((E, A, a))
boot = np.array(boot)
pred = {f'{x:.0e}': [float(np.percentile(boot[:, 0] + boot[:, 1] * x ** -boot[:, 2], q)) for q in (5, 50, 95)] for x in (1e9, 1e11, 1e12)}
truth = {f'{x:.0e}': float(E0 + A0 * x ** -a0) for x in (1e9, 1e11, 1e12)}
OUT['scaling'] = dict(true=dict(E=E0, A=A0, alpha=a0), alpha_ci=[float(np.percentile(boot[:, 2], q)) for q in (5, 95)],
                      E_ci=[float(np.percentile(boot[:, 0], q)) for q in (5, 95)], corr_E_alpha=float(np.corrcoef(boot[:, 0], boot[:, 2])[0, 1]),
                      pred=pred, truth=truth, Ns=Ns.tolist(), Lobs=Lobs.tolist())

# ---------------------------------------------------------------- 5. model collapse: replace vs accumulate
G, nper, runs = 300, 50, 200
def gauss(acc):
    sd = np.zeros((runs, G + 1)); sd[:, 0] = 1.0
    for k in range(runs):
        rr = np.random.default_rng(100 + k); data = rr.normal(0, 1, nper); mu, s = data.mean(), data.std()
        pool = list(data)
        for g in range(1, G + 1):
            new = rr.normal(mu, s, nper)
            if acc: pool.extend(new); arr = np.array(pool)
            else: arr = new
            mu, s = arr.mean(), arr.std(); sd[k, g] = s
    return sd
sr, sa = gauss(False), gauss(True)
Vt = 2000; zipf = 1 / np.arange(1, Vt + 1); zipf /= zipf.sum()
def tail(acc, gens=20, m=20000):
    rr = np.random.default_rng(7); c = np.bincount(rr.choice(Vt, m, p=zipf), minlength=Vt).astype(float); tot = c.copy(); alive = []
    for g in range(gens):
        p = (tot if acc else c) / (tot if acc else c).sum()
        c = np.bincount(rr.choice(Vt, m, p=p), minlength=Vt).astype(float); tot += c
        alive.append(int(((tot if acc else c) > 0).sum()))
    return alive
OUT['collapse'] = dict(gens=G, n_per_gen=nper, runs=runs,
                       replace_sd=[float(np.median(sr[:, g])) for g in range(0, G + 1, 10)],
                       accumulate_sd=[float(np.median(sa[:, g])) for g in range(0, G + 1, 10)],
                       tail_vocab=Vt, tail_replace=tail(False), tail_accumulate=tail(True))

# ---------------------------------------------------------------- 6. in-context regression: linear attention = one step of gradient descent
dd, nctx, trials = 8, 32, 500
err = {'linear attention (one layer)': [], 'one GD step from zero': [], 'ten GD steps (step 0.4/n)': [], 'least squares': [], 'predict zero': []}
maxdiff = 0.0
for t in range(trials):
    w = r.normal(0, 1, dd); Xc = r.normal(0, 1, (nctx, dd)); yc = Xc @ w; xq = r.normal(0, 1, dd); yq = xq @ w
    eta = 1.0 / nctx
    att = eta * ((Xc @ xq) * yc).sum()                     # sum_i <x_q, x_i> y_i: keys x_i, values y_i, query x_q
    w1 = eta * Xc.T @ yc; gd1 = w1 @ xq                    # gradient step on 1/2n sum (y - w.x)^2 from w = 0
    wk = np.zeros(dd)
    for _ in range(10): wk += 0.4 * eta * Xc.T @ (yc - Xc @ wk)   # smaller step: 1/n diverges after one step
    ls = np.linalg.lstsq(Xc, yc, rcond=None)[0] @ xq
    maxdiff = max(maxdiff, abs(att - gd1))
    for k, p in zip(err, (att, gd1, wk @ xq, ls, 0.0)): err[k].append((p - yq) ** 2)
OUT['icl'] = dict(dim=dd, context=nctx, trials=trials, max_abs_diff_attention_vs_gd=float(maxdiff),
                  mse={k: float(np.mean(v)) for k, v in err.items()})
OUT['seconds'] = round(time.time() - T0, 1)
json.dump(OUT, open(f'{HERE}/demo43_out.json', 'w'), indent=1)
print(json.dumps({k: v for k, v in OUT.items() if k not in ('scaling', 'collapse')}, indent=1))
print('scaling', OUT['scaling']['alpha_ci'], OUT['scaling']['E_ci'], OUT['scaling']['corr_E_alpha'], OUT['scaling']['pred'], OUT['scaling']['truth'])
print('collapse', OUT['collapse']['replace_sd'][::5], OUT['collapse']['accumulate_sd'][::5], OUT['collapse']['tail_replace'][::4], OUT['collapse']['tail_accumulate'][::4])
