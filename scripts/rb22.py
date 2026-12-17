# Experiments for article 1.06 (research challenges in robotics). Writes scripts/rb_data.json.
# A simulated 2D point-mass robot (double integrator with drag, bounded acceleration), dt = 0.1 s.
# A. Compounding error: follow a winding road; behaviour cloning (BC) vs DAgger, with small action noise at test time.
# B. Multimodal demonstrations: pass an obstacle above or below (50/50). Policies: MSE regression, discretised
#    action tokens (per-dimension bins, as in RT-2/OpenVLA), and conditional flow matching (as in pi0),
#    each per-step and with action chunks executed open-loop.
import json, os, time, math
import numpy as np, torch, torch.nn as nn
torch.set_num_threads(4)
HERE = os.path.dirname(os.path.abspath(__file__))
DT, AMAX, DRAG = 0.1, 2.0, 0.5
t0 = time.time()

def step(s, a):
    a = np.clip(a, -AMAX, AMAX)
    v = s[2:] + (a - DRAG * s[2:]) * DT
    return np.concatenate([s[:2] + v * DT, v])

def mlp(i, o, h=128, n=3):
    L = []; d = i
    for _ in range(n - 1): L += [nn.Linear(d, h), nn.SiLU()]; d = h
    return nn.Sequential(*L, nn.Linear(d, o))

def fit(net, X, Y, loss='mse', epochs=600, lr=2e-3, bs=512):
    X = torch.tensor(np.asarray(X), dtype=torch.float32); Y = torch.tensor(np.asarray(Y), dtype=torch.float32 if loss != 'ce' else torch.long)
    opt = torch.optim.Adam(net.parameters(), lr=lr); n = len(X)
    for ep in range(epochs):
        idx = torch.randperm(n)
        for i in range(0, n, bs):
            j = idx[i:i + bs]; out = net(X[j])
            if loss == 'mse': l = ((out - Y[j]) ** 2).mean()
            else:  # out: (b, D*K), Y: (b, D)
                D = Y.shape[1]; l = nn.functional.cross_entropy(out.view(len(j), D, -1).reshape(-1, out.shape[1] // D), Y[j].reshape(-1))
            opt.zero_grad(); l.backward(); opt.step()
    return net

# ---------------- A: road following ----------------
road = lambda x: np.sin(x)
droad = lambda x: np.cos(x)
def feat_road(s):
    x, y, vx, vy = s
    return [math.sin(x), math.cos(x), y, vx, vy]
def expert_road(s):
    x, y, vx, vy = s
    e = y - road(x); ed = vy - droad(x) * vx
    ff = -math.sin(x) * vx * vx  # curvature feed-forward
    return np.array([3.0 * (1.0 - vx), ff - 8.0 * e - 4.0 * ed])
def rollout_road(pol, T, rng, noise=0.3, start=0.05):
    s = np.array([0.0, rng.normal(0, start), 1.0, droad(0.0)]); S = []; off = T
    for t in range(T):
        S.append(s.copy())
        a = pol(s) + rng.normal(0, noise, 2)
        s = step(s, a)
        if abs(s[1] - road(s[0])) > 0.5: off = t + 1; break
    return S, off
def net_pol(net):
    def p(s):
        with torch.no_grad(): return net(torch.tensor([feat_road(s)], dtype=torch.float32))[0].numpy()
    return p
TA = 400; NTEST = 200
A = []
for ndemo in [1, 2, 5, 10, 20, 50]:
    for method in ['BC', 'DAgger']:
        res = []
        for seed in range(3):
            rng = np.random.default_rng(1000 * seed + ndemo); torch.manual_seed(seed)
            X, Y = [], []
            # demonstrations: expert driving, recorded without noise (clean teleoperation)
            for _ in range(ndemo if method == 'BC' else max(1, ndemo // 2)):
                S, _ = rollout_road(expert_road, TA, rng, noise=0.0)
                X += [feat_road(s) for s in S]; Y += [expert_road(s) for s in S]
            net = fit(mlp(5, 2, 64), X, Y, epochs=300)
            if method == 'DAgger':  # remaining budget spent on learner rollouts relabelled by the expert
                for it in range(ndemo - max(1, ndemo // 2)):
                    S, _ = rollout_road(net_pol(net), TA, rng, noise=0.3)
                    X += [feat_road(s) for s in S]; Y += [expert_road(s) for s in S]
                    net = fit(mlp(5, 2, 64), X, Y, epochs=300)
            offs = [rollout_road(net_pol(net), TA, rng)[1] for _ in range(NTEST // 3)]
            res += offs
        res = np.array(res)
        A.append(dict(demos=ndemo, method=method, success=float((res >= TA).mean()), median_steps=float(np.median(res)),
                      surv={str(t): float((res >= t).mean()) for t in [25, 50, 100, 200, 300, 400]}))
        print('A', ndemo, method, A[-1]['success'], A[-1]['median_steps'], f'{time.time() - t0:.0f}s', flush=True)
# expert under the same noise
rng = np.random.default_rng(7)
eo = np.array([rollout_road(expert_road, TA, rng)[1] for _ in range(NTEST)])
A_expert = float((eo >= TA).mean())
print('expert', A_expert, flush=True)

# ---------------- B: multimodal obstacle ----------------
GOAL = np.array([2.5, 0.0]); OBS = np.array([0.0, 0.0]); R = 0.5; TB = 70; H = 8
def expert_obs(s, side):
    p, v = s[:2], s[2:]
    tgt = np.array([0.0, 0.85 * side]) if p[0] < -0.05 else GOAL
    return 4.0 * (tgt - p) - 3.0 * v
def demos_obs(n, rng):
    eps = []
    for _ in range(n):
        side = 1 if rng.random() < .5 else -1
        s = np.array([-2.5, rng.normal(0, .02), 0.0, 0.0]); S, U = [], []
        for t in range(TB):
            a = expert_obs(s, side); S.append(s.copy()); U.append(np.clip(a, -AMAX, AMAX)); s = step(s, a)
        eps.append((np.array(S), np.array(U)))
    return eps
rng = np.random.default_rng(22); torch.manual_seed(22)
EPS = demos_obs(300, rng)
XS = np.concatenate([S for S, U in EPS]); US = np.concatenate([U for S, U in EPS])
# chunk targets: next H actions (pad with last)
def chunks(U):
    P = np.concatenate([U, np.repeat(U[-1:], H, 0)])
    return np.stack([P[t:t + H].reshape(-1) for t in range(len(U))])
UC = np.concatenate([chunks(U) for S, U in EPS])
norm = lambda X: (np.asarray(X) - np.array([0, 0, 0, 0])) / np.array([2.5, 1.0, 2.0, 2.0])
XN = norm(XS)

# MSE regression
mse1 = fit(mlp(4, 2), XN, US / AMAX, epochs=150)
mseH = fit(mlp(4, 2 * H), XN, UC / AMAX, epochs=150)
# tokens: K bins per dimension in [-AMAX, AMAX]
K = 64
tok = lambda U: np.clip(((U / AMAX + 1) / 2 * K).astype(int), 0, K - 1)
detok = lambda k: ((k + .5) / K * 2 - 1) * AMAX
tok1 = fit(mlp(4, 2 * K), XN, tok(US), loss='ce', epochs=150)
tokH = fit(mlp(4, 2 * H * K), XN, tok(UC), loss='ce', epochs=150)
# conditional flow matching: v(x_t, t | obs), x_0 ~ N(0, I), x_1 = action (normalised)
class Flow(nn.Module):
    def __init__(s, d): super().__init__(); s.d = d; s.f = mlp(4 + d + 1, d, 256, 4)
    def forward(s, o, x, t): return s.f(torch.cat([o, x, t], 1))
def fit_flow(d, Y, steps=6000, bs=1024):
    net = Flow(d); opt = torch.optim.Adam(net.parameters(), lr=1e-3)
    O = torch.tensor(XN, dtype=torch.float32); Yt = torch.tensor(Y / AMAX, dtype=torch.float32)
    for i in range(steps):
        j = torch.randint(0, len(O), (bs,)); x1 = Yt[j]; x0 = torch.randn_like(x1); t = torch.rand(bs, 1)
        l = ((net(O[j], (1 - t) * x0 + t * x1, t) - (x1 - x0)) ** 2).mean()
        opt.zero_grad(); l.backward(); opt.step()
    return net
flow1 = fit_flow(2, US); flowH = fit_flow(2 * H, UC)
print('B trained', f'{time.time() - t0:.0f}s', flush=True)

def sample(kind, net, o, d):
    ot = torch.tensor(norm([o]), dtype=torch.float32)
    with torch.no_grad():
        if kind == 'mse': return net(ot)[0].numpy() * AMAX
        if kind == 'tok':
            lg = net(ot)[0].view(d, K); k = torch.distributions.Categorical(logits=lg).sample().numpy(); return detok(k)
        x = torch.randn(1, d)
        for i in range(10): t = torch.full((1, 1), i / 10); x = x + net(ot, x, t) * 0.1
        return x[0].numpy() * AMAX
def run_obs(kind, net, chunk, rng, latency=0, noise=0.0):
    s = np.array([-2.5, rng.normal(0, .02), 0.0, 0.0]); q = []; ys = []
    for t in range(TB):
        if not q:
            o = s.copy()
            a = sample(kind, net, o, 2 * (H if chunk else 1)).reshape(-1, 2)
            q = list(a[:H // 2] if chunk else a)
        s = step(s, q.pop(0) + rng.normal(0, noise, 2)); ys.append((s[0], s[1]))
        if np.linalg.norm(s[:2] - OBS) < R: return 'collision', ys
    return ('success' if np.linalg.norm(s[:2] - GOAL) < .3 else 'timeout'), ys
B = []; trajs = {}
NB = 200
for kind, n1, nH in [('mse', mse1, mseH), ('tok', tok1, tokH), ('flow', flow1, flowH)]:
    for chunk in [False, True]:
        rng = np.random.default_rng(5); outs = []; up = 0; tr = []
        for e in range(NB):
            o, ys = run_obs(kind, nH if chunk else n1, chunk, rng)
            outs.append(o); xy = np.array(ys); ys = xy[:, 1]
            if len(tr) < 12: tr.append([[round(float(a), 3), round(float(b), 3)] for a, b in xy])
            up += int(ys.max() > 0.3)
        r = dict(policy=kind, chunk=chunk, success=outs.count('success') / NB, collision=outs.count('collision') / NB,
                 timeout=outs.count('timeout') / NB, went_up=up / NB)
        B.append(r); trajs[f'{kind}{"H" if chunk else "1"}'] = tr
        print('B', r, f'{time.time() - t0:.0f}s', flush=True)
demo_tr = [[float(v) for v in S[:, 1]] for S, U in EPS[:12]]
demo_x = [[float(v) for v in S[:, 0]] for S, U in EPS[:12]]
json.dump(dict(A=A, A_expert=A_expert, A_horizon=TA, B=B, B_traj=trajs, B_demo_y=demo_tr, B_demo_x=demo_x, H=H, K=K,
               n_demos_B=len(EPS), seconds=round(time.time() - t0)), open(os.path.join(HERE, 'rb_data.json'), 'w'))
print('done', f'{time.time() - t0:.0f}s')
