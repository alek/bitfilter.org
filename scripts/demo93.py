# Demonstrations for article 7.08 (AI in the physical and Earth sciences): python3 scripts/demo93.py
# Two small computations, run in well under 30 minutes on a laptop, writing scripts/demo93_out.json.
#  A. A neural operator against a strong classical baseline (the McGreivy and Hakim point): 1D viscous Burgers on a
#     periodic domain. A Fourier neural operator (FNO) is trained to map u(x, 0) to u(x, 1); it is compared, at equal
#     wall-clock cost, with a pseudo-spectral solver run at coarser resolution, in distribution and out of
#     distribution (initial conditions with more high-frequency content and larger amplitude than in training).
#  B. Recovering a physical law from data, and how a law-search can be fooled: Kepler's third law from the NASA
#     Exoplanet Archive (planetary systems composite table, public TAP service). A brute-force search over power-law
#     formulas in five candidate variables is scored by BIC; it is then run on small, noisy and selection-biased
#     subsamples to see how often it picks the right law.
import json, os, sys, time, math, urllib.request, urllib.parse, csv, io, random
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); C = f'{HERE}/demo93_cache'; os.makedirs(C, exist_ok=True)
OUT = {}
t_start = time.time(); OUT['load_start'] = os.getloadavg()[0]

# ---------------- A. Burgers: pseudo-spectral solver and FNO ------------------------------------------------------
NU = 0.02; T_END = 1.0; L = 2 * np.pi

def ic(rng, n_modes, amp, N):
    x = np.arange(N) * L / N
    u = np.zeros(N)
    for k in range(1, n_modes + 1):
        a, b = rng.normal(size=2) * amp / k
        u += a * np.sin(k * x) + b * np.cos(k * x)
    return u

def ic_batch(seed, M, n_modes, amp, N):
    rng = np.random.default_rng(seed)
    return np.stack([ic(rng, n_modes, amp, N) for _ in range(M)])

def solve(u0, N, dt):
    """Integrating-factor RK4 pseudo-spectral solver for u_t + u u_x = nu u_xx, batched over rows of u0.
    u0 is given on a grid of size N (resampled spectrally if needed); 2/3 dealiasing."""
    if u0.shape[1] != N: u0 = resample(u0, N)
    k = np.fft.rfftfreq(N, d=1.0 / N)
    lin = -NU * k ** 2
    mask = (k < N / 3).astype(float)
    E = np.exp(lin * dt / 2); E2 = E * E
    def nl(vh):
        u = np.fft.irfft(vh * mask, n=N)
        return -0.5j * k * np.fft.rfft(u * u) * mask
    vh = np.fft.rfft(u0)
    steps = int(round(T_END / dt))
    for _ in range(steps):
        k1 = nl(vh); k2 = nl(E * (vh + dt / 2 * k1)); k3 = nl(E * vh + dt / 2 * k2); k4 = nl(E2 * vh + dt * E * k3)
        vh = E2 * vh + dt / 6 * (E2 * k1 + 2 * E * (k2 + k3) + k4)
    return np.fft.irfft(vh, n=N)

def resample(u, N):
    """Spectral resampling of rows of u to N points (truncation or zero-padding)."""
    n = u.shape[1]; uh = np.fft.rfft(u) / n
    out = np.zeros((u.shape[0], N // 2 + 1), complex)
    m = min(N // 2, n // 2) + 1
    out[:, :m] = uh[:, :m]
    return np.fft.irfft(out * N, n=N)

def rel(a, b): return float(np.mean(np.linalg.norm(a - b, axis=1) / np.linalg.norm(b, axis=1)))

NG = 128                 # grid on which the FNO works and on which all errors are measured
NREF, DTREF = 1024, 5e-4 # reference: fine spectral solution
P_IN = dict(n_modes=6, amp=1.0)    # training distribution
P_OOD = dict(n_modes=16, amp=1.6)  # out of distribution: richer, steeper initial conditions
cache_ref = f'{C}/burgers_ref.npz'
if os.path.exists(cache_ref):
    z = np.load(cache_ref); U0 = {k: z[k + '_0'] for k in ('train', 'test', 'ood')}; U1 = {k: z[k + '_1'] for k in ('train', 'test', 'ood')}
else:
    U0, U1 = {}, {}
    for name, seed, M, p in (('train', 1, 1000, P_IN), ('test', 2, 200, P_IN), ('ood', 3, 200, P_OOD)):
        u0f = ic_batch(seed, M, p['n_modes'], p['amp'], NREF)
        t0 = time.time(); u1f = solve(u0f, NREF, DTREF); print('reference', name, f'{time.time() - t0:.1f}s', flush=True)
        U0[name] = resample(u0f, NG); U1[name] = resample(u1f, NG)
    np.savez(cache_ref, **{k + '_0': v for k, v in U0.items()}, **{k + '_1': v for k, v in U1.items()})

# Classical baselines: the same solver at coarser grids and larger steps, timed per sample (best of 3, batch of 200)
base = []
for N, dt in ((16, 0.02), (24, 0.02), (32, 0.01), (48, 0.005), (64, 0.004), (96, 0.002), (128, 0.001)):
    row = {'N': N, 'dt': dt}
    for name in ('test', 'ood'):
        best = 1e9
        for _ in range(3):
            t0 = time.perf_counter(); u1 = solve(U0[name], N, dt); best = min(best, time.perf_counter() - t0)
        u1 = resample(u1, NG) if N != NG else u1
        row[name] = rel(u1, U1[name]) if np.all(np.isfinite(u1)) else None
        row[name + '_us'] = best / U0[name].shape[0] * 1e6
    base.append(row); print('spectral', row, flush=True)
OUT['burgers_spectral'] = base

import torch
torch.manual_seed(0); torch.set_num_threads(4)
dev = 'cpu'
class SpectralConv(torch.nn.Module):
    def __init__(self, c, modes):
        super().__init__(); self.modes = modes
        self.w = torch.nn.Parameter(torch.randn(c, c, modes, dtype=torch.cfloat) / (c * c))
    def forward(self, x):
        xh = torch.fft.rfft(x)
        out = torch.zeros_like(xh)
        out[:, :, :self.modes] = torch.einsum('bim,iom->bom', xh[:, :, :self.modes], self.w)
        return torch.fft.irfft(out, n=x.shape[-1])
class FNO(torch.nn.Module):
    def __init__(self, c=32, modes=16, layers=4):
        super().__init__()
        self.lift = torch.nn.Conv1d(2, c, 1)
        self.sp = torch.nn.ModuleList([SpectralConv(c, modes) for _ in range(layers)])
        self.pw = torch.nn.ModuleList([torch.nn.Conv1d(c, c, 1) for _ in range(layers)])
        self.proj = torch.nn.Sequential(torch.nn.Conv1d(c, 64, 1), torch.nn.GELU(), torch.nn.Conv1d(64, 1, 1))
    def forward(self, u):
        x = torch.linspace(0, 1, u.shape[-1]).expand(u.shape[0], 1, -1)
        h = self.lift(torch.cat([u[:, None], x], 1))
        for i, (s, p) in enumerate(zip(self.sp, self.pw)):
            h = s(h) + p(h)
            if i < len(self.sp) - 1: h = torch.nn.functional.gelu(h)
        return self.proj(h)[:, 0]
T = {k: (torch.tensor(U0[k], dtype=torch.float32), torch.tensor(U1[k], dtype=torch.float32)) for k in U0}
model = FNO(); opt = torch.optim.Adam(model.parameters(), lr=2e-3)
EPOCHS = 300; sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, EPOCHS)
X, Y = T['train']; t0 = time.time(); hist = []
for ep in range(EPOCHS):
    perm = torch.randperm(X.shape[0])
    for i in range(0, X.shape[0], 50):
        b = perm[i:i + 50]; opt.zero_grad()
        p = model(X[b]); loss = (torch.linalg.norm(p - Y[b], dim=1) / torch.linalg.norm(Y[b], dim=1)).mean()
        loss.backward(); opt.step()
    sched.step()
    if ep % 25 == 0 or ep == EPOCHS - 1:
        with torch.no_grad(): te = rel(model(T['test'][0]).numpy(), U1['test'])
        hist.append([ep, float(loss), te]); print('fno epoch', ep, float(loss), te, flush=True)
train_s = time.time() - t0
with torch.no_grad():
    res = {}
    for name in ('test', 'ood'):
        best = 1e9
        for _ in range(5):
            t1 = time.perf_counter(); p = model(T[name][0]); best = min(best, time.perf_counter() - t1)
        res[name] = rel(p.numpy(), U1[name]); res[name + '_us'] = best / T[name][0].shape[0] * 1e6
    # how error grows as the test distribution moves away from training: vary amplitude and mode count
    sweep = []
    for nm, amp in ((6, 1.0), (8, 1.2), (10, 1.3), (12, 1.4), (16, 1.6), (20, 1.8)):
        u0f = ic_batch(100 + nm, 64, nm, amp, NREF); u1f = solve(u0f, NREF, DTREF)
        u0, u1 = resample(u0f, NG), resample(u1f, NG)
        fno_e = rel(model(torch.tensor(u0, dtype=torch.float32)).numpy(), u1)
        sp_e = rel(resample(solve(u0, 48, 0.005), NG), u1)
        sweep.append({'modes': nm, 'amp': amp, 'fno': fno_e, 'spectral48': sp_e}); print('sweep', sweep[-1], flush=True)
    sample = {'x': list(np.arange(NG) * L / NG), 'u0': U0['ood'][0].tolist(), 'ref': U1['ood'][0].tolist(),
              'fno': model(T['ood'][0][:1]).numpy()[0].tolist(), 'spec48': resample(solve(U0['ood'][:1], 48, 0.005), NG)[0].tolist()}
OUT['burgers_fno'] = {'params': sum(p.numel() for p in model.parameters()), 'epochs': EPOCHS, 'train_samples': int(X.shape[0]),
                      'train_s': train_s, 'hist': hist, **res, 'sweep': sweep, 'sample': sample,
                      'ref_cost_note': f'reference: N={NREF}, dt={DTREF}', 'nu': NU, 'p_in': P_IN, 'p_ood': P_OOD}

# ---------------- B. Kepler's third law from the NASA Exoplanet Archive ------------------------------------------
cache_k = f'{C}/pscomppars.csv'
if not os.path.exists(cache_k):
    q = ("select pl_name,pl_orbper,pl_orbsmax,st_mass,st_rad,st_teff,pl_bmasse,discoverymethod,sy_dist from pscomppars "
         "where pl_orbper is not null and pl_orbsmax is not null and st_mass is not null and st_rad is not null and st_teff is not null")
    url = 'https://exoplanetarchive.ipac.caltech.edu/TAP/sync?' + urllib.parse.urlencode({'query': q, 'format': 'csv'})
    req = urllib.request.Request(url, headers={'User-Agent': 'bitfilter-demo93/1.0 (research article demo)'})
    open(cache_k, 'wb').write(urllib.request.urlopen(req, timeout=120).read())
rows = list(csv.DictReader(open(cache_k)))
def f(r, k):
    try: return float(r[k])
    except: return float('nan')
dat = np.array([[f(r, k) for k in ('pl_orbper', 'pl_orbsmax', 'st_mass', 'st_rad', 'st_teff', 'sy_dist')] for r in rows])
meth = np.array([r['discoverymethod'] for r in rows])
ok = np.all(np.isfinite(dat), axis=1) & np.all(dat > 0, axis=1)
dat, meth = dat[ok], meth[ok]
P, A, M, R, TE, DIST = dat.T
OUT['kepler_n'] = int(len(P)); OUT['kepler_methods'] = {m: int((meth == m).sum()) for m in sorted(set(meth))}
names = ['a', 'M', 'R', 'Teff', 'd']
Z = np.log10(np.stack([A, M, R, TE, DIST], 1)); y = np.log10(P)
# Full least-squares fit (free exponents), for reference
Xf = np.column_stack([Z, np.ones(len(y))]); coef = np.linalg.lstsq(Xf, y, rcond=None)[0]
OUT['kepler_free_fit'] = dict(zip(names + ['const'], map(float, coef)))
# Brute-force symbolic search: exponents in {-2, -1.5, ..., 2} for each variable, constant fit, scored by BIC
grid = np.arange(-2, 2.01, 0.5)
import itertools
def search(idx, sigma_floor=0.0):
    zz, yy = Z[idx], y[idx]; n = len(yy); best = []
    for e in itertools.product(grid, repeat=5):
        e = np.array(e); r = yy - zz @ e; c = r.mean(); rss = float(((r - c) ** 2).sum())
        k = 1 + int(np.count_nonzero(e)); bic = n * math.log(rss / n + 1e-12 + sigma_floor) + k * math.log(n)
        best.append((bic, tuple(float(v) for v in e), rss / n))
    best.sort(); return best[:5]
TRUE = (1.5, -0.5, 0.0, 0.0, 0.0)
allidx = np.arange(len(y)); top = search(allidx)
OUT['kepler_search_all'] = [{'bic': b, 'exp': e, 'mse': m} for b, e, m in top]
# Robustness: small subsamples; noisy periods; selection by method (transit only, tight orbits)
rng = np.random.default_rng(7); trials = {}
def trial(label, make, reps=40):
    hits = 0; wrong = {}
    for _ in range(reps):
        idx, noise = make()
        yy = y.copy()
        if noise: yy = yy + rng.normal(0, noise, len(yy))
        global y_backup
        zz = Z[idx]; yv = yy[idx]; n = len(yv); bestb, beste = 1e18, None
        for e in itertools.product(grid, repeat=5):
            e = np.array(e); r = yv - zz @ e; rss = float(((r - r.mean()) ** 2).sum())
            b = n * math.log(rss / n + 1e-12) + (1 + int(np.count_nonzero(e))) * math.log(n)
            if b < bestb: bestb, beste = b, tuple(float(v) for v in e)
        if beste == TRUE: hits += 1
        else: wrong[str(beste)] = wrong.get(str(beste), 0) + 1
    trials[label] = {'reps': reps, 'hits': hits, 'top_wrong': sorted(wrong.items(), key=lambda kv: -kv[1])[:3]}
    print('kepler', label, trials[label], flush=True)
trial('n=200', lambda: (rng.choice(len(y), 200, replace=False), 0))
trial('n=30', lambda: (rng.choice(len(y), 30, replace=False), 0))
trial('n=10', lambda: (rng.choice(len(y), 10, replace=False), 0))
trial('n=30, period noise 0.3 dex', lambda: (rng.choice(len(y), 30, replace=False), 0.3))
sunlike = np.where((M > 0.9) & (M < 1.1))[0]
trial('n=30, stars of 0.9-1.1 solar masses only', lambda: (rng.choice(sunlike, 30, replace=False), 0))
tr = np.where(meth == 'Transit')[0]; tight = tr[P[tr] < 10]
trial('n=30, transit planets with P < 10 days', lambda: (rng.choice(tight, 30, replace=False), 0))
OUT['kepler_trials'] = trials; OUT['kepler_sunlike_n'] = int(len(sunlike)); OUT['kepler_tight_n'] = int(len(tight))
# Out-of-sample by method: fit free exponents on transit planets, predict radial-velocity planets
rv = np.where(meth == 'Radial Velocity')[0]
c_tr = np.linalg.lstsq(np.column_stack([Z[tr], np.ones(len(tr))]), y[tr], rcond=None)[0]
pred = np.column_stack([Z[rv], np.ones(len(rv))]) @ c_tr
law = 1.5 * Z[rv, 0] - 0.5 * Z[rv, 1]; law_c = np.median(y[tr] - (1.5 * Z[tr, 0] - 0.5 * Z[tr, 1]))
OUT['kepler_transfer'] = {'n_transit': int(len(tr)), 'n_rv': int(len(rv)), 'free_coef_transit': list(map(float, c_tr)),
                          'rmse_free_dex': float(np.sqrt(np.mean((pred - y[rv]) ** 2))),
                          'rmse_law_dex': float(np.sqrt(np.mean((law + law_c - y[rv]) ** 2))),
                          'law_const': float(law_c), 'law_const_expected': float(math.log10(365.25))}
OUT['load_end'] = os.getloadavg()[0]; OUT['runtime_s'] = time.time() - t_start
OUT['torch'] = torch.__version__; OUT['numpy'] = np.__version__
json.dump(OUT, open(f'{HERE}/demo93_out.json', 'w'), indent=1)
print('done', OUT['runtime_s'])
