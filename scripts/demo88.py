# Demonstration for article 7.03 (computational complexity after the 2026 proofs).
# Run with the git-ignored virtual environment that holds python-sat:
#   scripts/demo88_cache/venv/bin/python scripts/demo88.py
# (create it with: python3 -m venv scripts/demo88_cache/venv && scripts/demo88_cache/venv/bin/pip install python-sat numpy)
# Four small experiments, all on this laptop, total a few minutes:
#  1. Proof complexity in practice: pigeonhole formulas (Haken 1985: exponential for resolution) given to two CDCL
#     solvers, CaDiCaL 1.5.3 and MiniSat 2.2, with and without a symmetry-breaking clause set that does not change
#     the answer; conflicts and seconds per instance, with a conflict budget.
#  2. Tseitin parity formulas on random 3-regular graphs (Urquhart 1987: exponential for resolution) given to the
#     same solvers, against Gaussian elimination over GF(2), which refutes them in polynomial time.
#  3. Huang's 2019 sensitivity proof checked numerically: the signed hypercube matrices A_n satisfy A_n^2 = nI and
#     have eigenvalues +-sqrt(n); and a local search for (2^(n-1)+1)-vertex induced subgraphs of the n-cube with small
#     maximum degree, which never gets below sqrt(n), the bound Huang proved.
#  4. Crossover arithmetic for the galactic 2026 algorithms (no experiment: where the stated running times would
#     beat the classical ones if the hidden constants were 1).
import json, math, os, random, time, sys
import numpy as np
from pysat.solvers import Cadical153, Minisat22
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = f'{HERE}/demo88_out.json'
R = {'started': time.strftime('%Y-%m-%d %H:%M'), 'load': os.getloadavg()[0]}
BUDGET = 3_000_000           # conflicts per solver call
SOLVERS = {'CaDiCaL 1.5.3': Cadical153, 'MiniSat 2.2': Minisat22}

def run(clauses, name):
    S = SOLVERS[name](bootstrap_with=clauses)
    S.conf_budget(BUDGET)
    t = time.perf_counter(); res = S.solve_limited(); dt = time.perf_counter() - t
    st = S.accum_stats(); S.delete()
    return {'result': res, 'seconds': round(dt, 4), 'conflicts': st.get('conflicts'), 'decisions': st.get('decisions')}

# ---------------------------------------------------------------- 1. pigeonhole
def php(n, symmetry=False):
    # n+1 pigeons, n holes; variable x(p,h) = p*n + h + 1
    x = lambda p, h: p * n + h + 1
    cl = [[x(p, h) for h in range(n)] for p in range(n + 1)]
    cl += [[-x(p, h), -x(q, h)] for h in range(n) for p in range(n + 1) for q in range(p + 1, n + 1)]
    if symmetry:
        # Pigeons are interchangeable, so we may assume pigeon p sits in a hole numbered at most p. This keeps the
        # formula unsatisfiable (it is still a set of n+1 pigeons) but makes it easy: pigeon 0 is forced into hole
        # 0, pigeon 1 into hole 1, and so on, until pigeon n has nowhere to go.
        cl += [[-x(p, h)] for p in range(n + 1) for h in range(n) if h > p]
    return cl

R['php'] = []
for n in range(5, 15):
    for name in SOLVERS:
        for sym in (False, True):
            r = run(php(n, sym), name); r.update(n=n, solver=name, symmetry=sym)
            R['php'].append(r); print('php', n, name, sym, r, flush=True)

# ---------------------------------------------------------------- 2. Tseitin on random 3-regular graphs
def random_cubic(nv, rng):
    while True:   # configuration model, rejecting loops and multi-edges
        pts = [v for v in range(nv) for _ in range(3)]; rng.shuffle(pts)
        E = [tuple(sorted(pts[i:i + 2])) for i in range(0, len(pts), 2)]
        if all(a != b for a, b in E) and len(set(E)) == len(E): return E

def tseitin(nv, E):
    # one variable per edge; vertex 0 has charge 1, the others 0, so the total charge is odd: unsatisfiable
    inc = {v: [] for v in range(nv)}
    for i, (a, b) in enumerate(E): inc[a].append(i + 1); inc[b].append(i + 1)
    cl = []
    for v in range(nv):
        vs = inc[v]; want = 1 if v == 0 else 0
        for m in range(1 << len(vs)):
            bits = [(m >> j) & 1 for j in range(len(vs))]
            if sum(bits) % 2 != want:   # forbid this assignment
                cl.append([-vs[j] if bits[j] else vs[j] for j in range(len(vs))])
    return cl, inc

def gauss_gf2(nv, E, inc):
    # rows: vertices, columns: edges + right-hand side; refute by finding 0 = 1
    t = time.perf_counter()
    m = len(E); rows = []
    for v in range(nv):
        r = 0
        for e in inc[v]: r |= 1 << (e - 1)
        if v == 0: r |= 1 << m
        rows.append(r)
    piv = {}
    for r in rows:
        for c in range(m):
            if not (r >> c) & 1: continue
            if c in piv: r ^= piv[c]
            else: piv[c] = r; break
        else:
            if r >> m & 1: return True, time.perf_counter() - t   # reduced to 0 = 1
        if r and all(not (r >> c) & 1 for c in range(m)) and (r >> m) & 1:
            return True, time.perf_counter() - t
    return False, time.perf_counter() - t

R['tseitin'] = []
for nv in range(10, 62, 4):
    for rep in range(3):
        rng = random.Random(1000 * nv + rep)
        E = random_cubic(nv, rng); cl, inc = tseitin(nv, E)
        ok, gt = gauss_gf2(nv, E, inc)
        for name in SOLVERS:
            r = run(cl, name); r.update(vertices=nv, edges=len(E), rep=rep, solver=name, gauss_refuted=ok, gauss_seconds=round(gt, 6))
            R['tseitin'].append(r); print('tseitin', nv, rep, name, r, flush=True)

# ---------------------------------------------------------------- 3. Huang's matrices and induced subgraphs
def huang(n):
    A = np.array([[0.0]])
    for _ in range(n):
        I = np.eye(A.shape[0]); A = np.block([[A, I], [I, -A]])
    return A
R['huang'] = []
for n in range(1, 12):
    A = huang(n)
    sq = float(np.abs(A @ A - n * np.eye(A.shape[0])).max())
    ev = np.linalg.eigvalsh(A)
    R['huang'].append({'n': n, 'size': A.shape[0], 'max_dev_A2_minus_nI': sq, 'eig_min': float(ev.min()), 'eig_max': float(ev.max()),
                       'count_plus': int((ev > 0).sum()), 'sqrt_n': math.sqrt(n)})
    print('huang', R['huang'][-1], flush=True)

def search_subgraph(n, iters, rng):
    # local search: choose 2^(n-1)+1 vertices of the n-cube, try to minimize the maximum degree of the induced subgraph
    N = 1 << n; k = N // 2 + 1
    S = set(rng.sample(range(N), k))
    def deg(v, S): return sum(((v ^ (1 << i)) in S) for i in range(n))
    def cost(S):
        ds = [deg(v, S) for v in S]; mx = max(ds); return mx, sum(d == mx for d in ds)
    best = cost(S); cur = best
    for it in range(iters):
        # move a vertex of maximum degree out, bring a random outside vertex in
        mx = cur[0]
        hot = [v for v in S if deg(v, S) == mx]
        out = rng.choice(hot); cand = rng.choice([u for u in rng.sample(range(N), min(N, 64)) if u not in S] or [out])
        S2 = set(S); S2.discard(out); S2.add(cand); c2 = cost(S2)
        if c2 <= cur or rng.random() < 0.02: S, cur = S2, c2
        if cur < best: best = cur
    return best[0]

R['subgraph'] = []
for n in range(2, 11):
    rng = random.Random(n)
    iters = {2: 200, 3: 500, 4: 2000}.get(n, 3000 if n <= 8 else 1500)
    t = time.perf_counter(); bests = [search_subgraph(n, iters, rng) for _ in range(3 if n <= 8 else 2)]
    R['subgraph'].append({'n': n, 'best_max_degree': min(bests), 'runs': bests, 'sqrt_n': math.sqrt(n), 'ceil_sqrt_n': math.ceil(math.sqrt(n)), 'seconds': round(time.perf_counter() - t, 2)})
    print('subgraph', R['subgraph'][-1], flush=True)

# ---------------------------------------------------------------- 4. crossover arithmetic
# 3-SAT: OpenAI's 2^(n log log n / sqrt(log n)) (constant 1) against the classical 1.307^n (PPSZ and successors).
# Compare exponents: crossover where log2(log2 n)/sqrt(log2 n) < log2(1.307).
c = math.log2(1.307)
L = 2.0
while not (math.log2(L) / math.sqrt(L) < c): L *= 1.0001
R['crossover'] = {'eth_constant1_log2_n': L, 'eth_constant1_log10_n': L * math.log10(2),
                  'note': 'smallest n (as log2 n) where log2(log2 n)/sqrt(log2 n) < log2(1.307), i.e. 2^(n loglog n/sqrt(log n)) < 1.307^n with all hidden constants 1'}
# 3SUM: n^1.9992 against n^2, if the new algorithm's constant is C: crossover n = C^(1/0.0008)
R['crossover']['3sum'] = {str(C): round(math.log10(C) / 0.0008, 1) for C in (2, 10, 1000)}
# APSP: n^2.9995 versus n^3
R['crossover']['apsp'] = {str(C): round(math.log10(C) / 0.0005, 1) for C in (2, 10, 1000)}
print('crossover', R['crossover'])

R['finished'] = time.strftime('%Y-%m-%d %H:%M')
json.dump(R, open(OUT, 'w'), indent=1)
print('wrote', OUT)
