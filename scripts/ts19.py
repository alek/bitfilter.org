# Experiments for article 1.03 (open problems in time series theory).
# Run with a Python that has chronos-forecasting installed, e.g.
#   USE_TF=0 HF_HUB_OFFLINE=1 ~/.local/share/uv/tools/timecopilot/bin/python scripts/ts19.py
# A. In-context forecasting of AR(2) processes: does a pretrained forecaster (Chronos-Bolt) approach the Bayes
#    predictor as the context grows, compared with least squares fitted on the same context?
# B. Chaos: forecasting the Lorenz-63 system, Chronos-Bolt vs "context parroting" (copy what followed the best
#    matching window in the context) vs a fitted AR model, by horizon.
# Writes scripts/ts_data.json. Runs in minutes on a laptop CPU.
import json, os, time, math
import numpy as np, torch
from chronos import BaseChronosPipeline
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'ts_data.json')
rng = np.random.default_rng(19); T0 = time.time()
MODELS = {'Chronos-Bolt Small': 'amazon/chronos-bolt-small', 'Chronos-Bolt Base': 'amazon/chronos-bolt-base'}
pipes = {k: BaseChronosPipeline.from_pretrained(v, device_map='cpu', torch_dtype=torch.float32) for k, v in MODELS.items()}
def fm(name, ctx, h):
    q, mean = pipes[name].predict_quantiles(torch.tensor(np.asarray(ctx), dtype=torch.float32), prediction_length=h, quantile_levels=[0.1, 0.5, 0.9])
    return q[:, :, 1].numpy(), q[:, :, 0].numpy(), q[:, :, 2].numpy()

def ar_fit_predict(ctx, p, h):
    # OLS AR(p) with intercept on each context; recursive h-step forecasts
    out = np.zeros((len(ctx), h))
    for i, x in enumerate(ctx):
        X = np.column_stack([np.ones(len(x) - p)] + [x[p - k - 1:len(x) - k - 1] for k in range(p)]); y = x[p:]
        b = np.linalg.lstsq(X, y, rcond=None)[0]; hist = list(x[-p:])
        for t in range(h):
            v = b[0] + sum(b[k + 1] * hist[-k - 1] for k in range(p)); out[i, t] = v; hist.append(v)
    return out

# ---------- A. AR(2) ----------
def stable_ar2(m):
    co = []
    while len(co) < m:
        if rng.random() < .5:
            r, th = rng.uniform(.3, .95), rng.uniform(.2, math.pi - .2); a1, a2 = 2 * r * math.cos(th), -r * r
        else:
            z1, z2 = rng.uniform(-.95, .95, 2); a1, a2 = z1 + z2, -z1 * z2
        co.append((a1, a2))
    return np.array(co)
NS, H = [16, 32, 64, 128, 256, 512], 8
M = 300; res = {'n': NS, 'h': H, 'series': M, 'rows': []}
co = stable_ar2(M)
for n in NS:
    burn = 200; L = burn + n + H
    x = np.zeros((M, L)); e = rng.standard_normal((M, L))
    for t in range(2, L): x[:, t] = co[:, 0] * x[:, t - 1] + co[:, 1] * x[:, t - 2] + e[:, t]
    ctx, fut = x[:, burn:burn + n], x[:, burn + n:]
    # oracle conditional mean, recursive
    orc = np.zeros((M, H)); h1, h2 = ctx[:, -1].copy(), ctx[:, -2].copy()
    for t in range(H): v = co[:, 0] * h1 + co[:, 1] * h2; orc[:, t] = v; h2, h1 = h1, v
    row = {'n': n, 'mse': {}}
    preds = {'Oracle': orc, 'Least squares AR(2)': ar_fit_predict(ctx, 2, H), 'Last value': np.repeat(ctx[:, -1:], H, 1)}
    for k in pipes: preds[k] = fm(k, ctx, H)[0]
    for k, pr in preds.items(): row['mse'][k] = ((pr - fut) ** 2).mean(0).tolist()
    res['rows'].append(row); print('AR', n, {k: round(v[0], 3) for k, v in row['mse'].items()}, f'{time.time() - T0:.0f}s', flush=True)

# ---------- B. Lorenz-63 ----------
def lorenz(n, x0, dt=.01, sub=5):
    s, r, b = 10., 28., 8 / 3.
    f = lambda v: np.array([s * (v[1] - v[0]), v[0] * (r - v[2]) - v[1], v[0] * v[1] - b * v[2]])
    v = np.array(x0, float); out = []
    for i in range(n * sub):
        k1 = f(v); k2 = f(v + dt / 2 * k1); k3 = f(v + dt / 2 * k2); k4 = f(v + dt * k3); v = v + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        if i % sub == sub - 1: out.append(v[0])
    return np.array(out)
def parrot(ctx, h, m=12):
    out = np.zeros((len(ctx), h))
    for i, x in enumerate(ctx):
        q = x[-m:]; best, bi = 1e18, None
        for j in range(m, len(x) - h):
            d = ((x[j - m:j] - q) ** 2).sum()
            if d < best: best, bi = d, j
        out[i] = x[bi:bi + h] - x[bi - 1] + x[-1]
    return out
NC, HL, Q = 512, 64, 80
traj = []
for i in range(Q):
    x0 = rng.normal(0, 5, 3) + [0, 0, 25]
    traj.append(lorenz(1000 + NC + HL, x0)[1000:])
traj = np.array(traj); ctx, fut = traj[:, :NC], traj[:, NC:]
scale = traj.std()
preds = {'Context parroting': parrot(ctx, HL), 'Least squares AR(10)': ar_fit_predict(ctx, 10, HL), 'Context mean': np.repeat(ctx.mean(1, keepdims=True), HL, 1)}
for k in pipes: preds[k] = fm(k, ctx, HL)[0]
lz = {'context': NC, 'horizon': HL, 'series': Q, 'dt_sample': .05, 'nrmse': {k: (np.sqrt(((p - fut) ** 2).mean(0)) / scale).tolist() for k, p in preds.items()}}
# valid prediction time: first step where normalised error of each series exceeds 0.4, averaged
def vpt(p):
    err = np.abs(p - fut) / scale; t = []
    for e in err:
        idx = np.where(e > .4)[0]; t.append(idx[0] if len(idx) else HL)
    return float(np.mean(t))
lz['vpt'] = {k: vpt(p) for k, p in preds.items()}
print('Lorenz vpt', lz['vpt'], f'{time.time() - T0:.0f}s', flush=True)
json.dump({'ar': res, 'lorenz': lz, 'elapsed': time.time() - T0}, open(OUT, 'w'), indent=1)
print('done', f'{time.time() - T0:.0f}s')
