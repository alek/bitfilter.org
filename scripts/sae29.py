# Experiments for article 1.13 (sparse autoencoders for language-model interpretability).
# Pythia-70M, the model of Cunningham et al. (2023), on 2.2M tokens of the Pile (NeelNanda/pile-10k).
#   A. Train sparse autoencoders (4,096 latents) on the residual stream after layer 3 of 6: ReLU with an L1 penalty
#      (the 2023 recipe) at several penalties, and TopK (Gao et al. 2024) at several k. Measure sparsity (L0), fraction of
#      variance unexplained (FVU), dead latents, and the language-model loss when the reconstruction is spliced in.
#   B. Interpretability proxy: for each direction (SAE latent, residual basis dimension, PCA, ICA, random, MLP neuron),
#      a "three-token explanation" is read off its 20 strongest activations on one half of the held-out tokens, and
#      scored on the other half (precision on the 50 strongest activations, and AUROC over all tokens).
#   C. Seeds: two TopK SAEs differing only in seed; how many latents have a near-twin in the other.
#   D. Feature splitting: TopK SAEs with 1,024 and 4,096 latents; nearest neighbours of small-SAE latents.
#   E. A randomly initialised Pythia-70M: the same SAE trained on its activations, with the same metrics.
# Writes scripts/sae_data.json and examples to the scratchpad.
import json, os, sys, time, math
os.environ.update(USE_TF="0", USE_JAX="0", USE_FLAX="0")   # transformers otherwise loads TensorFlow, which deadlocks next to torch
import numpy as np, torch
from transformers import AutoTokenizer, GPTNeoXForCausalLM, AutoConfig
torch.manual_seed(0); np.random.seed(0)
HERE = os.path.dirname(os.path.abspath(__file__))
S = '/private/tmp/claude-501/-Users-alek-apps-bitfilter-zine/a2792fa4-57e1-4754-8710-9ae4565caaa5/scratchpad/sae29'
DEV = 'mps'; LAYER = 3; CTX = 128; NTRAIN = 2_000_000; NEVAL = 200_000; M = 4096
t0 = time.time()
def log(*a): print(f'[{time.time() - t0:6.0f}s]', *a, flush=True)

tok = AutoTokenizer.from_pretrained('EleutherAI/pythia-70m')
# ---------- data: concatenated documents, 128-token windows ----------
if not os.path.exists(f'{S}/tokens.npy'):
    docs = json.load(open(f'{S}/docs.json'))   # exported from the parquet file in a separate process (pyarrow and torch deadlock together)
    ids = []
    for d in docs:
        ids.extend(tok(d)['input_ids'] + [tok.eos_token_id])
        if len(ids) > (NTRAIN + NEVAL) * CTX / (CTX - 1) * 1.05: break
    n = len(ids) // CTX
    np.save(f'{S}/tokens.npy', np.array(ids[:n * CTX], dtype=np.int32).reshape(n, CTX))
TOK = np.load(f'{S}/tokens.npy'); log('windows', TOK.shape)
neval_w = NEVAL // (CTX - 1) + 1
EV_W = TOK[:neval_w]; TR_W = TOK[neval_w:]

def load_model(random_init=False):
    if random_init:
        cfg = AutoConfig.from_pretrained('EleutherAI/pythia-70m'); torch.manual_seed(1234)
        m = GPTNeoXForCausalLM(cfg)
    else:
        m = GPTNeoXForCausalLM.from_pretrained('EleutherAI/pythia-70m')
    return m.to(DEV).eval()

@torch.no_grad()
def collect(model, windows, want_mlp=False):
    """Residual stream entering layer LAYER (after 3 of 6 layers), positions 1.. of each window (position 0 excluded)."""
    acts, mlp = [], []
    hk = None
    if want_mlp:
        hk = model.gpt_neox.layers[LAYER].mlp.act.register_forward_hook(lambda mod, i, o: mlp.append(o[:, 1:].reshape(-1, o.shape[-1]).half().cpu()))
    for b in range(0, len(windows), 64):
        x = torch.tensor(windows[b:b + 64], dtype=torch.long, device=DEV)
        hs = model(x, output_hidden_states=True).hidden_states[LAYER]
        acts.append(hs[:, 1:].reshape(-1, hs.shape[-1]).half().cpu())
    if hk: hk.remove()
    return torch.cat(acts), (torch.cat(mlp) if want_mlp else None)

def get_acts(tag, random_init):
    f = f'{S}/acts_{tag}.pt'
    if os.path.exists(f): return torch.load(f)
    model = load_model(random_init)
    tr, _ = collect(model, TR_W[: NTRAIN // (CTX - 1) + 1])
    ev, mlp = collect(model, EV_W, want_mlp=not random_init)
    d = {'train': tr[:NTRAIN], 'eval': ev[:NEVAL], 'mlp': mlp[:NEVAL] if mlp is not None else None}
    torch.save(d, f); return d

# ---------- SAE ----------
class SAE(torch.nn.Module):
    def __init__(s, d, m, kind, k=None, seed=0):
        super().__init__(); g = torch.Generator().manual_seed(seed)
        W = torch.randn(m, d, generator=g); W = W / W.norm(dim=1, keepdim=True)
        s.W_dec = torch.nn.Parameter(W.clone()); s.W_enc = torch.nn.Parameter(W.t().clone())
        s.b_enc = torch.nn.Parameter(torch.zeros(m)); s.b_dec = torch.nn.Parameter(torch.zeros(d))
        s.kind, s.k = kind, k
    def encode(s, x):
        pre = (x - s.b_dec) @ s.W_enc + s.b_enc
        if s.kind == 'topk':
            v, i = pre.topk(s.k, dim=-1); f = torch.zeros_like(pre); f.scatter_(-1, i, torch.relu(v)); return f
        return torch.relu(pre)
    def decode(s, f): return f @ s.W_dec + s.b_dec
    def forward(s, x): f = s.encode(x); return s.decode(f), f
    @torch.no_grad()
    def renorm(s): s.W_dec.data /= s.W_dec.data.norm(dim=1, keepdim=True)

def train_sae(X, kind, m=M, k=None, l1=None, seed=0, epochs=2, bs=1024, lr=None):
    torch.manual_seed(seed)
    sae = SAE(X.shape[1], m, kind, k, seed).to(DEV)
    with torch.no_grad(): sae.b_dec.data = X[:200_000].float().to(DEV).median(0).values
    lr = lr or 1e-3
    opt = torch.optim.Adam(sae.parameters(), lr=lr, betas=(0.9, 0.999))
    n = X.shape[0]; steps = epochs * (n // bs); st = 0
    g = torch.Generator().manual_seed(seed)
    for ep in range(epochs):
        perm = torch.randperm(n, generator=g)
        for b in range(0, n - bs + 1, bs):
            x = X[perm[b:b + bs]].to(DEV).float()
            xh, f = sae(x)
            mse = ((xh - x) ** 2).sum(-1).mean()
            loss = mse
            if kind == 'relu':
                warm = min(1.0, st / (0.05 * steps))
                loss = mse + warm * l1 * f.sum(-1).mean()
            opt.zero_grad(); loss.backward()
            # keep decoder rows unit-norm: remove the parallel gradient component, then renormalise
            with torch.no_grad():
                W = sae.W_dec; W.grad -= (W.grad * W).sum(1, keepdim=True) * W
            for gp in opt.param_groups: gp['lr'] = lr * min(1.0, (steps - st) / (0.2 * steps))
            opt.step(); sae.renorm(); st += 1
    return sae

def get_sae(key, X, kind, m=M, k=None, l1=None, seed=0):
    f = f'{S}/sae_{key}.pt'
    if os.path.exists(f):
        s = SAE(X.shape[1], m, kind, k, seed).to(DEV); s.load_state_dict(torch.load(f)); return s
    t = time.time(); s = train_sae(X, kind, m=m, k=k, l1=l1, seed=seed); torch.save(s.state_dict(), f)
    g = torch.Generator().manual_seed(seed); W0 = torch.randn(m, X.shape[1], generator=g); W0 = W0 / W0.norm(dim=1, keepdim=True)
    DRIFT[key] = float((s.W_dec.detach().cpu() * W0).sum(1).median())
    log('trained', key, f'{time.time() - t:.0f}s', 'median cosine with initial decoder', round(DRIFT[key], 3)); return s
DRIFT = {}

@torch.no_grad()
def eval_sae(sae, E):
    fvu_num = fvu_den = 0; l0 = 0; fired = torch.zeros(sae.W_dec.shape[0], device=DEV); mu = E.float().mean(0).to(DEV)
    for b in range(0, E.shape[0], 8192):
        x = E[b:b + 8192].to(DEV).float(); xh, f = sae(x)
        fvu_num += ((xh - x) ** 2).sum().item(); fvu_den += ((x - mu) ** 2).sum().item()
        l0 += (f > 0).sum().item(); fired += (f > 0).sum(0)
    return {'fvu': fvu_num / fvu_den, 'l0': l0 / E.shape[0], 'dead': (fired == 0).float().mean().item()}

@torch.no_grad()
def ce_spliced(model, scale, sae=None, mode=None, n_windows=100):
    """Mean next-token loss on held-out windows with the layer-3 input replaced (positions 1..) by the SAE
    reconstruction, by zeros, or by the mean activation; or untouched."""
    W = EV_W[:n_windows]; tot = 0; cnt = 0
    def pre(mod, args, kwargs):
        hs = args[0] if args else kwargs['hidden_states']
        x = hs[:, 1:]
        if mode == 'sae': y = sae(x.float() / scale)[0] * scale
        elif mode == 'zero': y = torch.zeros_like(x)
        elif mode == 'mean': y = MEANACT.to(hs.dtype).expand_as(x)
        new = torch.cat([hs[:, :1], y.to(hs.dtype)], 1)
        if args: return (new,) + tuple(args[1:]), kwargs
        kwargs['hidden_states'] = new; return args, kwargs
    hk = model.gpt_neox.layers[LAYER].register_forward_pre_hook(pre, with_kwargs=True) if mode else None
    for b in range(0, len(W), 50):
        x = torch.tensor(W[b:b + 50], dtype=torch.long, device=DEV)
        logits = model(x).logits[:, 1:-1].float()   # predictions made at positions 1..126 (spliced ones)
        tot += torch.nn.functional.cross_entropy(logits.reshape(-1, logits.shape[-1]), x[:, 2:].reshape(-1), reduction='sum').item()
        cnt += x[:, 2:].numel()
    if hk: hk.remove()
    return tot / cnt

# ---------- interpretability proxy ----------
EV_TOK = torch.tensor(np.concatenate([w[1:] for w in EV_W])[:NEVAL]).long()   # token at each eval activation position
HALF = NEVAL // 2
from scipy.stats import rankdata
def auroc(score, label):
    ranks = rankdata(score); p = label.sum(); q = len(label) - p
    if p == 0 or q == 0: return float('nan')
    return float((ranks[label].sum() - p * (p + 1) / 2) / (p * q))

def explain_score(A, keep=None):
    """A: [NEVAL, n_dirs] activations (float32 numpy). Explanation from the first half, scored on the second.
    keep: optional boolean mask of positions to use (to exclude massive-activation tokens)."""
    out = []
    k = np.ones(NEVAL, bool) if keep is None else keep
    T = EV_TOK.numpy(); h1 = np.arange(NEVAL) < HALF
    tA, tT = A[h1 & k], T[h1 & k]; vA, vT = A[~h1 & k], T[~h1 & k]
    for j in range(A.shape[1]):
        a = tA[:, j]
        if a.max() <= 0: continue
        top = np.argpartition(-a, 20)[:20]
        vals, cnts = np.unique(tT[top], return_counts=True)
        expl = set(vals[np.argsort(-cnts)][:3].tolist())
        v = vA[:, j]; top50 = np.argpartition(-v, 50)[:50]
        prec = np.mean([t in expl for t in vT[top50]])
        lab = np.isin(vT, list(expl))
        out.append({'prec': float(prec), 'auroc': auroc(v, lab), 'expl': [tok.decode([t]) for t in expl], 'frac_top_single': float(cnts.max() / 20)})
    return out

def summarise(sc):
    p = np.array([s['prec'] for s in sc]); a = np.array([s['auroc'] for s in sc]); a = a[~np.isnan(a)]
    return {'n': len(sc), 'prec_mean': float(p.mean()), 'prec_median': float(np.median(p)), 'auroc_mean': float(a.mean()),
            'share_prec_ge_0.8': float((p >= 0.8).mean()), 'hist_prec': np.histogram(p, bins=10, range=(0, 1))[0].tolist()}

@torch.no_grad()
def sae_acts(sae, E, idx):
    out = []
    for b in range(0, E.shape[0], 8192):
        f = sae.encode(E[b:b + 8192].to(DEV).float())[:, idx]; out.append(f.cpu())
    return torch.cat(out).numpy()

def examples(sae, E, idx, n=8, w=10):
    """Top-activating contexts for some latents, for reading."""
    A = sae_acts(sae, E, idx); flat = np.concatenate([w_[1:] for w_ in EV_W])[:NEVAL]
    # position of each eval activation inside its window, to stay within the window
    pos = np.tile(np.arange(1, CTX), len(EV_W))[:NEVAL]
    res = []
    for jj, j in enumerate(idx):
        a = A[:, jj]; top = np.argsort(-a)[:n]; ctxs = []
        for t in top:
            lo = t - min(w, pos[t] - 1); s = tok.decode(flat[lo:t].tolist()); c = tok.decode([flat[t]]); r = tok.decode(flat[t + 1:t + 4].tolist()) if pos[t] < CTX - 3 else ''
            ctxs.append([s, c, r, float(a[t])])
        res.append({'latent': int(j), 'freq': float((a > 0).mean()), 'top': ctxs})
    return res

# =========================================================================================
R = {'params': {'model': 'EleutherAI/pythia-70m', 'layer': LAYER, 'ctx': CTX, 'train_tokens': NTRAIN, 'eval_tokens': NEVAL, 'latents': M, 'd_model': 512,
                'data': 'NeelNanda/pile-10k'}}
D = get_acts('trained', False); log('acts', D['train'].shape, D['eval'].shape)
scale = D['train'][:200_000].float().norm(dim=1).mean().item() / math.sqrt(512)   # normalise to mean squared norm ~ d
X = (D['train'].float() / scale).half().to(DEV); E = (D['eval'].float() / scale).half()
model = load_model(False)
MEANACT = D['train'][:200_000].float().mean(0).to(DEV)
ce = {'clean': ce_spliced(model, scale), 'zero': ce_spliced(model, scale, mode='zero'), 'mean': ce_spliced(model, scale, mode='mean')}
log('ce', ce); R['ce'] = ce

# A. sweeps
saes = {}
sweep = []
for k in [8, 16, 32, 64]:
    s = get_sae(f'topk{k}', X, 'topk', k=k); r = eval_sae(s, E); r['ce'] = ce_spliced(model, scale, s, 'sae'); r.update(kind='topk', k=k)
    sweep.append(r); saes[f'topk{k}'] = s; log('topk', k, r)
for r in sweep: r['loss_recovered'] = (ce['zero'] - r['ce']) / (ce['zero'] - ce['clean']); r['delta_ce'] = r['ce'] - ce['clean']
R['sweep'] = sweep

def save(): R['seconds'] = time.time() - t0; R['drift'] = DRIFT; json.dump(R, open(f'{HERE}/sae_data.json', 'w'), indent=1)
save()

# B. interpretability proxy across bases, naive (all positions) and corrected (massive-activation positions excluded)
rng = np.random.default_rng(0); NDIR = 300
Ef = E.float(); EfD = Ef.to(DEV)
def topk_main(): return saes['topk32']
alive = lambda s: torch.nonzero(torch.tensor(sae_acts(s, E[:50_000], list(range(M)))).gt(0).any(0)).flatten().numpy()
nrm = D['eval'].float().norm(dim=1).numpy(); KEEP = nrm < 4 * np.median(nrm)
R['massive'] = {'median_norm': float(np.median(nrm)), 'p99': float(np.percentile(nrm, 99)), 'p999': float(np.percentile(nrm, 99.9)), 'max': float(nrm.max()),
                'share_excluded': float(1 - KEEP.mean()),
                'top_tokens': [[tok.decode([int(v)]), int(c)] for v, c in zip(*np.unique(EV_TOK.numpy()[~KEEP], return_counts=True))][:0]}
v_, c_ = np.unique(EV_TOK.numpy()[~KEEP], return_counts=True); o_ = np.argsort(-c_)[:8]
R['massive']['top_tokens'] = [[tok.decode([int(v_[i])]), int(c_[i])] for i in o_]
log('massive', R['massive'])
A_ = {}
al = alive(topk_main()); A_['SAE (TopK, k=32)'] = sae_acts(topk_main(), E, rng.choice(al, NDIR, replace=False))
sgn = lambda Z, n: np.concatenate([Z, -Z], 1)[:, rng.choice(2 * Z.shape[1], n, replace=False)]   # both signs of a dense direction
A_['Residual basis'] = sgn(Ef.numpy(), NDIR)
Xs = X[:50_000].float(); mu = Xs.mean(0)
with torch.no_grad():
    C_ = ((Xs - mu).t() @ (Xs - mu) / Xs.shape[0]).cpu()
    ev, V = torch.linalg.eigh(C_.double()); ev, V = ev.float(), V.float()
    A_['PCA'] = sgn(((EfD - mu) @ V.flip(1).to(DEV)).cpu().numpy(), NDIR)
    # FastICA (symmetric, tanh) on the GPU: numpy's matrix multiply is very slow on this machine
    K = (V @ torch.diag(ev.clamp_min(1e-6) ** -0.5) @ V.t()).to(DEV); Z = (Xs - mu) @ K
    g_ = torch.Generator().manual_seed(0); Wm = torch.linalg.qr(torch.randn(512, 512, generator=g_))[0].to(DEV)
    for it in range(200):
        G = torch.tanh(Z @ Wm.t()); Wn = (G.t() @ Z) / Z.shape[0] - torch.diag((1 - G ** 2).mean(0)) @ Wm
        e2, V2 = torch.linalg.eigh((Wn @ Wn.t()).cpu().double()); Wn = (V2 @ torch.diag(e2 ** -0.5) @ V2.t()).float().to(DEV) @ Wn
        delta = (torch.abs(torch.abs((Wn * Wm).sum(1)) - 1)).max().item(); Wm = Wn
        if delta < 1e-4: break
    Ic = (((EfD - mu) @ K) @ Wm.t()); Ic = Ic * torch.sign((Ic ** 3).mean(0, keepdim=True))   # orient each component by skew
    A_['ICA'] = Ic.cpu().numpy()[:, rng.choice(512, NDIR, replace=False)]
    R['ica_iters'] = it + 1
    Rd = torch.tensor(rng.standard_normal((512, NDIR)), dtype=torch.float32); Rd /= Rd.norm(dim=0)
    A_['Random directions'] = (EfD @ Rd.to(DEV)).cpu().numpy()
A_['MLP neurons (layer 3)'] = D['mlp'].float().numpy()[:, rng.choice(2048, NDIR, replace=False)]
log('bases ready')
R['interp'], R['interp_naive'], R['interp_examples'] = {}, {}, {}
for k_, A in A_.items():
    sc = explain_score(A, KEEP); R['interp'][k_] = summarise(sc); R['interp_examples'][k_] = sc[:12]
    R['interp_naive'][k_] = summarise(explain_score(A))
    log('interp', k_, 'corrected', round(R['interp'][k_]['prec_mean'], 3), round(R['interp'][k_]['auroc_mean'], 3), 'naive', round(R['interp_naive'][k_]['prec_mean'], 3))
del A_; save()

# C. seeds
s1 = get_sae('topk32_s1', X, 'topk', k=32, seed=1); saes['topk32_s1'] = s1
@torch.no_grad()
def cosmat(a, b): return (a.W_dec @ b.W_dec.t()).cpu().numpy()
C = cosmat(topk_main(), s1).max(1)[al]
R['seeds'] = {'n_alive': int(len(al)), 'share_cos_ge_0.9': float((C >= 0.9).mean()), 'share_cos_ge_0.7': float((C >= 0.7).mean()),
              'share_cos_lt_0.5': float((C < 0.5).mean()), 'median': float(np.median(C)), 'hist': np.histogram(C, bins=20, range=(0, 1))[0].tolist(),
              'eval_s1': eval_sae(s1, E)}
log('seeds', R['seeds']); save()

# D. splitting: 1,024 against 4,096 latents
small = get_sae('topk32_m1024', X, 'topk', m=1024, k=32, seed=2); big = topk_main()
R['sizes'] = {}
for nm, s_ in [('1024', small), ('4096', big)]:
    r = eval_sae(s_, E); r['ce'] = ce_spliced(model, scale, s_, 'sae'); r['loss_recovered'] = (ce['zero'] - r['ce']) / (ce['zero'] - ce['clean']); R['sizes'][nm] = r
alS = torch.nonzero(torch.tensor(sae_acts(small, E[:50_000], list(range(1024)))).gt(0).any(0)).flatten().numpy()
Cb = cosmat(small, big); nk = (Cb[alS] >= 0.6).sum(1)
R['split_counts'] = {'n_alive_small': int(len(alS)), 'mean_children_ge_0.6': float(nk.mean()), 'share_ge_2_children': float((nk >= 2).mean()),
                     'share_1_child': float((nk == 1).mean()), 'share_0_children': float((nk == 0).mean()), 'hist': np.bincount(np.minimum(nk, 8), minlength=9).tolist()}
log('sizes', R['sizes'], R['split_counts']); save()
cand = [j for j in alS if 2 <= (Cb[j] >= 0.6).sum() <= 4][:30]
fam_raw = []
for j in cand:
    kids = np.argsort(-Cb[j])[:int((Cb[j] >= 0.6).sum())]
    fam_raw.append({'parent': examples(small, E, [int(j)], n=6)[0], 'children': [dict(examples(big, E, [int(c)], n=6)[0], cos=float(Cb[j, c])) for c in kids]})
json.dump(fam_raw, open(f'{S}/families.json', 'w'), indent=1)
json.dump(examples(big, E, rng.choice(al, 60, replace=False).tolist(), n=8), open(f'{S}/examples_topk32.json', 'w'), indent=1)
log('examples written')

# E. random-init model
Dr = get_acts('random', True)
scale_r = Dr['train'][:200_000].float().norm(dim=1).mean().item() / math.sqrt(512)
Xr = (Dr['train'].float() / scale_r).half().to(DEV); Er = (Dr['eval'].float() / scale_r).half()
sr = get_sae('random_topk32', Xr, 'topk', k=32)
alr2 = torch.nonzero(torch.tensor(sae_acts(sr, Er[:50_000], list(range(M)))).gt(0).any(0)).flatten().numpy()
nr = Dr['eval'].float().norm(dim=1).numpy(); KEEPr = nr < 4 * np.median(nr)
R['random_model'] = {'sae': eval_sae(sr, Er), 'share_excluded': float(1 - KEEPr.mean()),
                     'interp_sae': summarise(explain_score(sae_acts(sr, Er, rng.choice(alr2, NDIR, replace=False)), KEEPr)),
                     'interp_basis': summarise(explain_score(sgn(Er.float().numpy(), NDIR), KEEPr))}
def token_r2(Eh):
    Ef_ = Eh.float().numpy(); t = EV_TOK.numpy(); mu_ = Ef_.mean(0)
    sums = np.zeros((tok.vocab_size + 100, 512)); cnt = np.zeros(tok.vocab_size + 100)
    np.add.at(sums, t[:HALF], Ef_[:HALF]); np.add.at(cnt, t[:HALF], 1)
    means = np.where(cnt[:, None] > 0, sums / np.maximum(cnt, 1)[:, None], mu_)
    pred = means[t[HALF:]]; return float(1 - ((Ef_[HALF:] - pred) ** 2).sum() / ((Ef_[HALF:] - mu_) ** 2).sum())
R['token_r2'] = {'trained': token_r2(E), 'random': token_r2(Er)}
log('random', R['random_model'], R['token_r2'])
json.dump(examples(sr, Er, rng.choice(alr2, 20, replace=False).tolist(), n=6), open(f'{S}/examples_random.json', 'w'), indent=1)
save(); log('done')
