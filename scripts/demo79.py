# Demonstration for article 6.06: latent prediction (JEPA) against input reconstruction (masked autoencoding) on
# synthetic "images" whose patches mix a weak but predictable semantic factor with a strong, partly predictable
# nuisance factor, plus the collapse of a JEPA trained without a stop-gradient, a moving-average target or a
# regularizer. Runs on CPU in a few minutes; writes scripts/demo79_out.json. Torch only, no downloads.
import json, os, time, math
import numpy as np, torch, torch.nn as nn, torch.nn.functional as F

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
torch.set_num_threads(4)
P, Dp, K = 16, 8, 4             # patches, pixels per patch, dimensions of each latent factor
DIM = P * Dp

class World:
    """x[p] = a_s * A_p s + a_b * B_p (b + e_p) + noise. s carries the label; b is a shared 'lighting/texture' factor
    that is only partly predictable across patches because each patch adds its own deviation e_p."""
    def __init__(self, seed, a_s=0.5, a_b=3.0, rho=0.5, noise=0.3):
        g = np.random.default_rng(seed)
        self.A = g.normal(size=(P, Dp, K)) / math.sqrt(K); self.B = g.normal(size=(P, Dp, K)) / math.sqrt(K)
        self.a_s, self.a_b, self.rho, self.noise = a_s, a_b, rho, noise
        self.w = g.normal(size=K)
    def sample(self, n, g):
        s = g.normal(size=(n, K)); b = g.normal(size=(n, K))
        e = g.normal(size=(n, P, K))
        bp = math.sqrt(self.rho) * b[:, None, :] + math.sqrt(1 - self.rho) * e    # per-patch nuisance, corr rho across patches
        x = self.a_s * np.einsum('pdk,nk->npd', self.A, s) + self.a_b * np.einsum('pdk,npk->npd', self.B, bp)
        x += self.noise * g.normal(size=x.shape)
        y = ((s * self.w).sum(1) > 0).astype(np.int64)
        return torch.tensor(x.reshape(n, DIM), dtype=torch.float32), torch.tensor(s, dtype=torch.float32), torch.tensor(b, dtype=torch.float32), torch.tensor(y)

def masks(n, g):
    # context: a random contiguous block of 8 of the 16 patches (circular); target: the rest
    start = g.integers(0, P, size=n)
    idx = (start[:, None] + np.arange(P)[None, :]) % P
    ctx = np.zeros((n, P), bool); ctx[np.arange(n)[:, None], idx[:, :8]] = True
    m = torch.tensor(ctx)
    return m.repeat_interleave(Dp, 1).float(), (~m).repeat_interleave(Dp, 1).float(), m.float()

def mlp(i, o, h=256): return nn.Sequential(nn.Linear(i, h), nn.GELU(), nn.Linear(h, h), nn.GELU(), nn.Linear(h, o))

class Enc(nn.Module):
    def __init__(self, d): super().__init__(); self.f = mlp(DIM + P, d)
    def forward(self, x, mpix, mpatch): return self.f(torch.cat([x * mpix, mpatch], 1))

def sigreg(z, g, nproj=64, ts=torch.linspace(-3, 3, 17)):
    # Sketched isotropic Gaussian regularizer (after LeJEPA): project on random unit directions and compare the
    # empirical characteristic function with that of N(0, 1) (Epps-Pulley style), weighted by a Gaussian window.
    d = torch.randn(z.shape[1], nproj, generator=g); d = d / d.norm(dim=0, keepdim=True)
    u = z @ d                                                          # n x nproj
    tu = u[:, :, None] * ts[None, None, :]
    ecf_re, ecf_im = torch.cos(tu).mean(0), torch.sin(tu).mean(0)
    phi = torch.exp(-ts ** 2 / 2)
    w = torch.exp(-ts ** 2 / 2)
    return (((ecf_re - phi) ** 2 + ecf_im ** 2) * w).mean() * z.shape[0]

def train(method, world, seed, d=4, steps=2500, bs=256, lr=1e-3):
    torch.manual_seed(seed); g = np.random.default_rng(seed + 1000); tg = torch.Generator().manual_seed(seed)
    enc = Enc(d)
    if method == 'mae':
        dec = mlp(d + P, DIM); params = list(enc.parameters()) + list(dec.parameters())
    else:
        pred = mlp(d + P, d); params = list(enc.parameters()) + list(pred.parameters())
        if method == 'jepa_ema':
            tenc = Enc(d); tenc.load_state_dict(enc.state_dict())
            for p_ in tenc.parameters(): p_.requires_grad_(False)
    opt = torch.optim.AdamW(params, lr=lr, weight_decay=1e-4)
    stds = []
    for it in range(steps):
        x, *_ = world.sample(bs, g); cp, tp, cpat = masks(bs, g)
        z = enc(x, cp, cpat)
        if method == 'mae':
            xh = dec(torch.cat([z, 1 - cpat], 1)); loss = (((xh - x) * tp) ** 2).sum() / tp.sum()
        else:
            if method == 'jepa_ema':
                with torch.no_grad(): zt = tenc(x, tp, 1 - cpat)
            else:
                zt = enc(x, tp, 1 - cpat)                              # same encoder, gradients flow through the target
            zp = pred(torch.cat([z, 1 - cpat], 1))
            loss = F.mse_loss(zp, zt)
            if method == 'jepa_sigreg': loss = loss + 0.05 * (sigreg(z, tg) + sigreg(zt, tg))
        opt.zero_grad(); loss.backward(); opt.step()
        if method == 'jepa_ema':
            m = 0.996 + (1 - 0.996) * it / steps
            with torch.no_grad():
                for pt, po in zip(tenc.parameters(), enc.parameters()): pt.mul_(m).add_((1 - m) * po)
        if it % 250 == 0 or it == steps - 1:
            with torch.no_grad(): stds.append([it, float(z.std(0).mean()), float(loss)])
    return enc, stds

def evaluate(enc, world, seed):
    g = np.random.default_rng(seed + 5000)
    def feats(n):
        x, s, b, y = world.sample(n, g)
        allp = torch.ones(n, DIM); with_p = torch.ones(n, P)
        with torch.no_grad(): z = enc(x, allp, with_p)
        return z, s, b, y
    ztr, s_tr, b_tr, ytr = feats(4000); zte, s_te, b_te, yte = feats(2000)
    mu, sd = ztr.mean(0), ztr.std(0) + 1e-6; ztr = (ztr - mu) / sd; zte = (zte - mu) / sd
    Xtr = torch.cat([ztr, torch.ones(len(ztr), 1)], 1); Xte = torch.cat([zte, torch.ones(len(zte), 1)], 1)
    def r2(tr, te):
        W = torch.linalg.lstsq(Xtr, tr).solution; res = te - Xte @ W
        return float(1 - (res ** 2).sum() / ((te - te.mean(0)) ** 2).sum())
    clf = nn.Linear(ztr.shape[1], 2); o = torch.optim.Adam(clf.parameters(), lr=0.05)
    for _ in range(300):
        l = F.cross_entropy(clf(ztr), ytr); o.zero_grad(); l.backward(); o.step()
    with torch.no_grad(): acc = float((clf(zte).argmax(1) == yte).float().mean())
    # effective rank of the representation (exp of the entropy of normalized singular values)
    sv = torch.linalg.svdvals(ztr - ztr.mean(0)); p = sv / sv.sum(); erank = float(torch.exp(-(p * torch.log(p + 1e-12)).sum()))
    return {'acc': acc, 'r2_semantic': r2(s_tr, s_te), 'r2_nuisance': r2(b_tr, b_te), 'erank': erank}

def raw_baselines(world, seed):
    # linear probe on the raw pixels and on the top-4 principal components (what a variance-seeking code keeps)
    g = np.random.default_rng(seed + 9000)
    xtr, s_tr, b_tr, ytr = world.sample(4000, g); xte, s_te, b_te, yte = world.sample(2000, g)
    mu = xtr.mean(0); U, S, Vt = torch.linalg.svd(xtr - mu, full_matrices=False)
    out = {}
    for name, tr, te in [('raw', xtr - mu, xte - mu), ('pca4', (xtr - mu) @ Vt[:4].T, (xte - mu) @ Vt[:4].T)]:
        sd = tr.std(0) + 1e-6; tr, te = tr / sd, te / sd
        clf = nn.Linear(tr.shape[1], 2); o = torch.optim.Adam(clf.parameters(), lr=0.05)
        for _ in range(300):
            l = F.cross_entropy(clf(tr), ytr); o.zero_grad(); l.backward(); o.step()
        with torch.no_grad(): out[name] = float((clf(te).argmax(1) == yte).float().mean())
    out['pca4_var_share'] = float((S[:4] ** 2).sum() / (S ** 2).sum())
    return out

if __name__ == '__main__':
    t0 = time.time(); STEPS = 1500
    res = {'setup': {'patches': P, 'pixels_per_patch': Dp, 'latent_dims': K, 'bottleneck': 4, 'a_s': 0.5, 'a_b': 3.0,
        'noise': 0.3, 'context': '8 contiguous patches of 16', 'steps': STEPS, 'batch': 256, 'seeds': 3}}
    sweep = {}
    for rho in [0.0, 0.1, 0.3, 0.6, 1.0]:
        for m in ['mae', 'jepa_ema', 'jepa_sigreg', 'jepa_naive']:
            if m == 'jepa_naive' and rho != 0.1: continue
            rows = []
            for seed in range(3):
                w = World(seed, a_b=3.0, rho=rho); enc, stds = train(m, w, seed, steps=STEPS)
                r = evaluate(enc, w, seed); r['std_trace'] = stds; rows.append(r)
                print(f'rho={rho} {m:12s} seed={seed} acc={r["acc"]:.3f} r2s={r["r2_semantic"]:.2f} r2b={r["r2_nuisance"]:.2f} erank={r["erank"]:.2f} std={stds[-1][1]:.4f}  t={time.time()-t0:.0f}s', flush=True)
            sweep[f'{rho}|{m}'] = rows
    res['sweep'] = sweep
    res['baselines'] = {str(rho): raw_baselines(World(0, a_b=3.0, rho=rho), 0) for rho in [0.0, 0.1, 0.3, 0.6, 1.0]}
    res['seconds'] = time.time() - t0
    json.dump(res, open(f'{ROOT}/scripts/demo79_out.json', 'w'), indent=1)
    print('done', res['seconds'])
