# Demonstration for article 6.08 (modular learning and model composition). CPU only, a few minutes.
# Part A: a toy mixture-of-experts layer on data from 8 clusters, each with its own target function, trained with
#   top-1 routing (i) without load balancing, (ii) with the Switch Transformer auxiliary loss and (iii) with
#   auxiliary-loss-free bias balancing (as described for DeepSeek-V3), against dense baselines of equal active and
#   equal total parameters. Measures load, specialization (normalized mutual information between cluster and expert)
#   and test error.
# Part B: task-vector merging. A trunk is pretrained on 16 auxiliary tasks, fine-tuned separately on up to 8 new
#   tasks, and the fine-tuned trunks are merged by averaging, task arithmetic, TIES and DARE; the same is tried with
#   models fine-tuned from different random initializations. Reports normalized accuracy (merged / fine-tuned).
# Writes scripts/demo81_out.json.
import json, math, os, time, random
import torch, torch.nn as nn, torch.nn.functional as F
torch.set_num_threads(4)
HERE = os.path.dirname(os.path.abspath(__file__)); T0 = time.time()
OUT = {'setup': {}, 'moe': {}, 'merge': {}}

# ---------------------------------------------------------------- Part A: routing
DIM, K, E, HID = 16, 8, 8, 32
def make_world(seed):
    g = torch.Generator().manual_seed(seed)
    centers = torch.randn(K, DIM, generator=g) * 2.5
    W1 = torch.randn(K, DIM, 32, generator=g) / 4; W2 = torch.randn(K, 32, generator=g) / 4
    return centers, (W1, W2)
def sample(world, n, g):
    centers, teachers = world
    c = torch.randint(0, K, (n,), generator=g)
    x = centers[c] + torch.randn(n, DIM, generator=g)
    W1, W2 = teachers
    y = (torch.tanh(torch.einsum('nd,ndh->nh', x, W1[c])) * W2[c]).sum(-1)
    return x, y, c

class Expert(nn.Module):
    def __init__(s, hid): super().__init__(); s.a = nn.Linear(DIM, hid); s.b = nn.Linear(hid, 1)
    def forward(s, x): return s.b(F.gelu(s.a(x))).squeeze(-1)
class MoE(nn.Module):
    def __init__(s, mode):
        super().__init__(); s.mode = mode
        s.router = nn.Linear(DIM, E, bias=False); s.experts = nn.ModuleList(Expert(HID) for _ in range(E))
        s.register_buffer('bias', torch.zeros(E))
    def forward(s, x):
        logits = s.router(x); p = logits.softmax(-1)
        sel = (logits + (s.bias if s.mode == 'bias' else 0)).argmax(-1)          # bias only affects selection
        out = torch.zeros(len(x))
        for e in range(E):
            m = sel == e
            if m.any(): out[m] = s.experts[e](x[m]) * p[m, e]                   # gate value scales the expert output
        f = torch.bincount(sel, minlength=E).float() / len(x)                       # fraction of tokens per expert
        aux = E * (f * p.mean(0)).sum()                                             # Switch Transformer balance loss
        return out, sel, aux, f
class Dense(nn.Module):
    def __init__(s, hid): super().__init__(); s.e = Expert(hid)
    def forward(s, x): return s.e(x), None, torch.tensor(0.), None

def nmi(a, b, na, nb):
    joint = torch.zeros(na, nb)
    for i, j in zip(a.tolist(), b.tolist()): joint[i, j] += 1
    joint /= joint.sum(); pa, pb = joint.sum(1), joint.sum(0)
    mi = sum(joint[i, j] * math.log(joint[i, j] / (pa[i] * pb[j])) for i in range(na) for j in range(nb) if joint[i, j] > 0)
    ha = -sum(v * math.log(v) for v in pa if v > 0); hb = -sum(v * math.log(v) for v in pb if v > 0)
    return float(mi / math.sqrt(ha * hb)) if ha > 0 and hb > 0 else 0.0

def run_moe(mode, seed, steps=3000, batch=256):
    world = make_world(100 + seed); g = torch.Generator().manual_seed(seed)
    torch.manual_seed(seed)
    model = {'none': lambda: MoE('none'), 'switch': lambda: MoE('switch'), 'bias': lambda: MoE('bias'),
             'dense_active': lambda: Dense(HID), 'dense_total': lambda: Dense(HID * E)}[mode]()
    opt = torch.optim.Adam(model.parameters(), 3e-3)
    xt, yt, ct = sample(world, 4000, torch.Generator().manual_seed(999 + seed))
    var = float(yt.var()); trace = []
    for step in range(steps):
        x, y, _ = sample(world, batch, g)
        pred, sel, aux, f = model(x)
        loss = F.mse_loss(pred, y) + (0.01 * aux if mode == 'switch' else 0)
        opt.zero_grad(); loss.backward(); opt.step()
        if mode == 'bias' and f is not None:
            with torch.no_grad(): model.bias += 0.01 * torch.sign(1 / E - f)           # raise underloaded experts
        if step % 100 == 0 and sel is not None:
            trace.append([step, float(f.max()), int((f > 0).sum())])
    with torch.no_grad():
        pred, sel, _, f = model(xt)
        r = {'nmse': float(F.mse_loss(pred, yt)) / var, 'params_total': sum(p.numel() for p in model.parameters())}
        if sel is not None:
            r.update(max_load=float(f.max()), experts_used=int((f > 0.01).sum()), nmi=nmi(ct, sel, K, E), trace=trace)
            # does routing follow the clusters? purity: share of each expert's tokens from its majority cluster
            pur = []
            for e in range(E):
                m = sel == e
                if m.sum() > 20: pur.append(float(torch.bincount(ct[m], minlength=K).max()) / float(m.sum()))
            r['purity'] = sum(pur) / len(pur) if pur else 0.0
            # ablate the most used expert: how much does error rise on its own cluster vs the others?
    return r

MODES = ['none', 'switch', 'bias', 'dense_active', 'dense_total']; SEEDS = [0, 1, 2]
for mode in MODES:
    OUT['moe'][mode] = [run_moe(mode, s) for s in SEEDS]
    m = OUT['moe'][mode]
    print(mode, 'nmse %.3f' % (sum(x['nmse'] for x in m) / 3),
          *(['maxload %.2f used %.1f nmi %.2f purity %.2f' % tuple(sum(x[k] for x in m) / 3 for k in ('max_load', 'experts_used', 'nmi', 'purity'))] if 'nmi' in m[0] else []), flush=True)

# ---------------------------------------------------------------- Part B: merging
IN, H, C = 32, 128, 4
def trunk(): return nn.Sequential(nn.Linear(IN, H), nn.GELU(), nn.Linear(H, H), nn.GELU())
def task_fn(seed, scale=2.5):
    # scale 0 gives a linear task (used for pretraining); larger scales give more nonlinear tasks
    g = torch.Generator().manual_seed(seed)
    A = torch.randn(IN, 24, generator=g) / math.sqrt(IN); B = torch.randn(24, C, generator=g)
    if scale == 0: return lambda x: (x @ A @ B).argmax(-1)
    return lambda x: (torch.tanh(x @ A * scale) @ B).argmax(-1)
def data(n, seed):
    return torch.randn(n, IN, generator=torch.Generator().manual_seed(seed))
def train(tr, heads, tasks, steps, lr, seed, train_trunk=True):
    params = list(heads.parameters()) + (list(tr.parameters()) if train_trunk else [])
    opt = torch.optim.Adam(params, lr); g = torch.Generator().manual_seed(seed)
    for _ in range(steps):
        x = torch.randn(256, IN, generator=g); z = tr(x)
        loss = sum(F.cross_entropy(heads[i](z), f(x)) for i, f in enumerate(tasks)) / len(tasks)
        opt.zero_grad(); loss.backward(); opt.step()
def acc(tr, head, f, x):
    with torch.no_grad(): return float((head(tr(x)).argmax(-1) == f(x)).float().mean())
def vec(m): return torch.cat([p.detach().flatten() for p in m.parameters()])
def load(m, v):
    i = 0
    for p in m.parameters(): n = p.numel(); p.data.copy_(v[i:i + n].view_as(p)); i += n

def ties(tvs, k=0.2):
    out = []
    for t in tvs:
        thr = t.abs().kthvalue(int(len(t) * (1 - k))).values; out.append(torch.where(t.abs() >= thr, t, torch.zeros_like(t)))
    T = torch.stack(out); sign = torch.sign(T.sum(0))
    agree = (torch.sign(T) == sign) & (T != 0)
    return (T * agree).sum(0) / agree.sum(0).clamp(min=1)
def dare(tvs, p, seed):
    g = torch.Generator().manual_seed(seed)
    return [t * (torch.rand(len(t), generator=g) > p).float() / (1 - p) for t in tvs]
def sign_conflict(tvs):
    T = torch.stack(tvs); nz = (T != 0)
    s = torch.sign(T); pos = ((s > 0) & nz).any(0); neg = ((s < 0) & nz).any(0)
    return float((pos & neg).float().mean())

NT = 8; x_eval = data(4000, 7)
targets = [task_fn(1000 + t) for t in range(NT)]
merge = {'by_n': {}, 'lambda': {}}
for seed in [0, 1, 2]:
    torch.manual_seed(seed)
    base = trunk(); aux_tasks = [task_fn(50 + 17 * seed + i, 0.0 if i % 2 else 1.0) for i in range(16)]
    train(base, nn.ModuleList(nn.Linear(H, C) for _ in aux_tasks), aux_tasks, 3000, 2e-3, seed)      # pretraining
    theta0 = vec(base); fts, heads, ft_acc, zs_acc = [], [], [], []
    for t, f in enumerate(targets):
        tr = trunk(); load(tr, theta0); hd = nn.Linear(H, C)
        train(tr, nn.ModuleList([hd]), [f], 200, 1e-3, 500 + t, train_trunk=False)                       # linear probe
        zs_acc.append(acc(tr, hd, f, x_eval))
        train(tr, nn.ModuleList([hd]), [f], 1500, 5e-4, 600 + t)                                          # fine-tune
        fts.append(vec(tr)); heads.append(hd); ft_acc.append(acc(tr, hd, f, x_eval))
    # models trained from different random initializations (no shared pretraining)
    scratch = []
    for t, f in enumerate(targets[:4]):
        torch.manual_seed(1000 * seed + t); tr = trunk(); hd = nn.Linear(H, C)
        train(tr, nn.ModuleList([hd]), [f], 1400, 1e-3, 700 + t); scratch.append((vec(tr), hd, acc(tr, hd, f, x_eval)))
    probe = trunk()
    def eval_merged(v, idx, hs=None):
        load(probe, v); hs = hs or heads
        return [acc(probe, hs[i], targets[i], x_eval) / ft_acc[i] for i in idx]
    for n in [2, 4, 8]:
        idx = list(range(n)); tvs = [fts[i] - theta0 for i in idx]
        r = {'conflict': sign_conflict([ties([t], 0.2) for t in tvs]),
             'probe': sum(zs_acc[i] / ft_acc[i] for i in idx) / n, 'finetuned_abs': sum(ft_acc[i] for i in idx) / n}
        r['average'] = sum(eval_merged(theta0 + sum(tvs) / n, idx)) / n
        r['pretrained'] = sum(eval_merged(theta0, idx)) / n
        best = max(((l, sum(eval_merged(theta0 + l * sum(tvs), idx)) / n) for l in [0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0]), key=lambda z: z[1])
        r['task_arithmetic'], r['ta_lambda'] = best[1], best[0]
        tm = ties(tvs, 0.2)
        best = max(((l, sum(eval_merged(theta0 + l * tm, idx)) / n) for l in [0.6, 0.8, 1.0, 1.2, 1.5, 2.0]), key=lambda z: z[1])
        r['ties'], r['ties_lambda'] = best[1], best[0]
        dv = dare(tvs, 0.9, seed)
        best = max(((l, sum(eval_merged(theta0 + l * sum(dv), idx)) / n) for l in [0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0]), key=lambda z: z[1])
        r['dare'] = best[1]
        merge['by_n'].setdefault(str(n), []).append(r)
        print('seed', seed, 'n', n, {k: round(v, 3) for k, v in r.items()}, flush=True)
    # lambda sweep for task arithmetic at n=4 (the merge curve)
    tvs = [fts[i] - theta0 for i in range(4)]
    merge['lambda'][str(seed)] = [[l, sum(eval_merged(theta0 + l * sum(tvs), range(4))) / 4] for l in [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0, 1.2]]
    # merging models with no common ancestor
    sv = sum(v for v, _, _ in scratch) / 4; load(probe, sv)
    merge.setdefault('scratch', []).append({'individual': sum(a for _, _, a in scratch) / 4,
        'merged': sum(acc(probe, scratch[i][1], targets[i], x_eval) for i in range(4)) / 4, 'chance': 1 / C})
    print('scratch', merge['scratch'][-1], flush=True)
OUT['merge'] = merge
OUT['setup'] = {'moe': {'dim': DIM, 'clusters': K, 'experts': E, 'expert_hidden': HID, 'steps': 3000, 'batch': 256, 'seeds': 3, 'aux_coef': 0.01, 'bias_rate': 0.01},
                'merge': {'input': IN, 'hidden': H, 'classes': C, 'aux_tasks': 16, 'pretrain_steps': 3000, 'finetune_steps': 1500, 'tasks': NT, 'ties_keep': 0.2, 'dare_drop': 0.9, 'seeds': 3}}
OUT['seconds'] = time.time() - T0
json.dump(OUT, open(f'{HERE}/demo81_out.json', 'w'), indent=1)
print('done in %.0f s' % OUT['seconds'])
