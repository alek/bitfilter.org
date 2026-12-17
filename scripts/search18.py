# Experiments for article 1.02 (limits of search): python3 scripts/search18.py
# A. Probe counts: uniform probing vs a simplified funnel hashing (Farach-Colton, Krapivin, Kuszmaul 2025),
#    filling a table of n slots to load 1 - delta, for delta = 1/2 ... 1/1024.
# B. Free-embedding limit (after Weller et al. 2025): for each dimension d, the largest number of documents n for
#    which free query and document vectors can be optimized so that every pair of documents is the exact top-2 of
#    some query.
# C. Greedy graph search on a k-nearest-neighbour graph: distance computations needed for a given recall, on data
#    of low intrinsic dimension (4-d embedded in 128-d) vs full-dimensional data (iid 16-d, iid 128-d).
# Each part has its own time budget; results are written to scripts/search_data.json after every part.
import json, os, math, random, time, itertools
import numpy as np, torch
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'search_data.json')
data = json.load(open(OUT)) if os.path.exists(OUT) else {}
save = lambda: json.dump(data, open(OUT, 'w'), indent=1)
T0 = time.time()

# ---------- A. Probe counts ----------
def uniform_fill(n, delta, rng):
    occ = bytearray(n); m = int((1 - delta) * n); last = []
    tail = max(200, int(0.1 * delta * n))  # the final insertions: load within 10% of delta of the target
    for i in range(m):
        p = 1
        while True:
            s = rng.randrange(n)
            if not occ[s]: occ[s] = 1; break
            p += 1
        if i >= m - tail: last.append(p)
    return float(np.mean(last)), int(max(last))

def funnel_fill(n, delta, rng):
    # Simplified greedy funnel hashing: levels A_1..A_alpha of buckets of size beta, sizes shrinking by 3/4;
    # a key tries one random bucket per level (scanning it slot by slot) and falls through to a special array
    # (uniform probing) if every bucket it tries is full. The paper's special array is more elaborate.
    L = math.log2(1 / delta); alpha = math.ceil(4 * L + 10); beta = math.ceil(2 * L)
    special = max(1, int(delta * n / 2)); main = n - special
    w = [(3 / 4) ** i for i in range(alpha)]; sizes = [max(beta, int(main * x / sum(w)) // beta * beta) for x in w]
    nb = [s // beta for s in sizes]; fill = [bytearray(k) for k in nb]
    socc = bytearray(special); m = int((1 - delta) * n); tail = max(200, int(0.1 * delta * n)); last = []; fell = 0
    for i in range(m):
        p = 0; placed = False
        for lv in range(alpha):
            b = rng.randrange(nb[lv]); f = fill[lv][b]
            if f < beta: p += f + 1; fill[lv][b] = f + 1; placed = True; break
            p += beta
        if not placed:
            fell += 1
            while True:
                p += 1; s = rng.randrange(special)
                if not socc[s]: socc[s] = 1; break
        if i >= m - tail: last.append(p)
    return float(np.mean(last)), int(max(last)), {'alpha': alpha, 'beta': beta, 'fell_through': fell}

if 'probe' not in data:
    t = time.time(); rng = random.Random(18); n = 1 << 20; rows = []
    for k in range(1, 11):
        d = 2 ** -k
        u = uniform_fill(n, d, rng); f = funnel_fill(n, d, rng)
        rows.append({'delta': d, 'uniform_last': u[0], 'uniform_max': u[1], 'funnel_last': f[0], 'funnel_max': f[1], **f[2]})
        print('probe', k, rows[-1], f'{time.time() - t:.0f}s', flush=True)
    data['probe'] = {'n': n, 'rows': rows}; save()

# ---------- B. Free-embedding limit ----------
def representable(n, d, steps=1500, dev='cpu', seed=0):
    g = torch.Generator().manual_seed(seed)
    pairs = torch.tensor(list(itertools.combinations(range(n), 2)))
    D = torch.randn(n, d, generator=g).to(dev).requires_grad_(); Q = torch.randn(len(pairs), d, generator=g).to(dev).requires_grad_()
    opt = torch.optim.Adam([D, Q], lr=0.05); tgt = torch.zeros(len(pairs), n, device=dev); tgt[torch.arange(len(pairs)), pairs[:, 0]] = .5; tgt[torch.arange(len(pairs)), pairs[:, 1]] = .5
    pa, pb = pairs[:, 0].to(dev), pairs[:, 1].to(dev); idx = torch.arange(len(pairs), device=dev)
    for s in range(steps):
        S = torch.nn.functional.normalize(Q, dim=1) @ torch.nn.functional.normalize(D, dim=1).T * 20
        loss = -(tgt * torch.log_softmax(S, 1)).sum(1).mean(); opt.zero_grad(); loss.backward(); opt.step()
        if s % 100 == 99 or s == steps - 1:
            with torch.no_grad():
                lo = torch.minimum(S[idx, pa], S[idx, pb]); S2 = S.clone(); S2[idx, pa] = -1e9; S2[idx, pb] = -1e9
                ok = (lo > S2.max(1).values).float().mean().item()
            if ok == 1.0: return True, s + 1
    return False, steps

if 'embed' not in data:
    t = time.time(); rows = []
    for d in [2, 3, 4, 6, 8, 12, 16, 24, 32]:
        if time.time() - t > 15 * 60: break
        n = d + 2; best = None
        while time.time() - t < 15 * 60:
            ok, s = representable(n, d)
            if not ok: break
            best = n; n = max(n + 1, int(n * 1.15))
        rows.append({'d': d, 'max_n': best, 'first_fail': n}); print('embed', rows[-1], f'{time.time() - t:.0f}s', flush=True)
        data['embed'] = {'rows': rows, 'note': 'normalized embeddings, softmax temperature 1/20, Adam lr 0.05, up to 1500 steps; n grows by 15% until a failure'}; save()

# ---------- C. Greedy graph search ----------
def knn_graph(X, k):
    n = len(X); G = np.zeros((n, k), dtype=np.int32); sq = (X ** 2).sum(1)
    for i in range(0, n, 1000):
        Dm = sq[i:i + 1000, None] - 2 * X[i:i + 1000] @ X.T + sq[None]
        for j in range(Dm.shape[0]): Dm[j, i + j] = np.inf
        G[i:i + 1000] = np.argpartition(Dm, k, 1)[:, :k]
    adj = [set(r) for r in G.tolist()]
    for i, r in enumerate(G.tolist()):
        for j in r: adj[j].add(i)
    return [np.array(sorted(a), dtype=np.int32) for a in adj]

def beam(X, adj, q, L, start):
    import heapq
    dist = lambda i: float(((X[i] - q) ** 2).sum())
    seen = {start}; d0 = dist(start); cand = [(d0, start)]; best = [(-d0, start)]; comps = 1
    while cand:
        d, i = heapq.heappop(cand)
        if len(best) >= L and d > -best[0][0]: break
        for j in adj[i]:
            if j in seen: continue
            seen.add(j); dj = dist(j); comps += 1
            if len(best) < L or dj < -best[0][0]:
                heapq.heappush(cand, (dj, j)); heapq.heappush(best, (-dj, j))
                if len(best) > L: heapq.heappop(best)
    return [j for _, j in sorted((-a, b) for a, b in best)], comps

if 'graph' not in data:
    t = time.time(); rs = np.random.default_rng(18); n, nq, K = 20000, 100, 16; out = {}
    def make(kind, m):
        if kind == 'low4': Z = rs.standard_normal((m, 4)); R = np.linalg.qr(rs.standard_normal((128, 128)))[0][:4]; return (Z @ R).astype(np.float32)
        if kind == 'iid16': return rs.standard_normal((m, 16)).astype(np.float32)
        return rs.standard_normal((m, 128)).astype(np.float32)
    for kind in ['low4', 'iid16', 'iid128']:
        X = make(kind, n); Qs = make(kind, nq); adj = knn_graph(X, K)
        true = [set(np.argsort(((X - q) ** 2).sum(1))[:10].tolist()) for q in Qs]
        curve = []
        for L in [10, 20, 40, 80, 160, 320, 640]:
            rec, comp = [], []
            for q, tr in zip(Qs, true):
                res, c = beam(X, adj, q, L, 0); rec.append(len(set(res[:10]) & tr) / 10); comp.append(c)
            curve.append({'L': L, 'recall': float(np.mean(rec)), 'frac': float(np.mean(comp)) / n})
        out[kind] = curve; print('graph', kind, curve, f'{time.time() - t:.0f}s', flush=True)
        data['graph'] = {'n': n, 'k': K, 'queries': nq, 'curves': out}; save()
print('done', f'{time.time() - T0:.0f}s')
