# Maximise the sum of radii of n circles in a unit square with SLSQP from random starts.
# A quick laptop attempt for article 08, checked exactly at the end. Usage: python3 scripts/sumradii.py 26 out.json
import json, sys, time
import numpy as np
from scipy.optimize import minimize
n = int(sys.argv[1]); out = sys.argv[2]
I, J = np.triu_indices(n, 1)
def unpack(v): return v[:n], v[n:2 * n], v[2 * n:]
def cons(v):
    x, y, r = unpack(v)
    d = np.sqrt((x[I] - x[J]) ** 2 + (y[I] - y[J]) ** 2 + 1e-18)
    return np.concatenate([d - r[I] - r[J], x - r, 1 - x - r, y - r, 1 - y - r, r])
rng = np.random.default_rng(2026)
best, bestv, t0 = -1, None, time.time()
starts = 0
while time.time() - t0 < float(sys.argv[3]) if len(sys.argv) > 3 else 240:
    starts += 1
    v0 = np.concatenate([rng.random(n), rng.random(n), np.full(n, 0.05)])
    res = minimize(lambda v: -v[2 * n:].sum(), v0, jac=lambda v: np.concatenate([np.zeros(2 * n), -np.ones(n)]),
                   constraints=[{'type': 'ineq', 'fun': cons}], method='SLSQP', options={'maxiter': 600, 'ftol': 1e-12})
    v = res.x
    if cons(v).min() < -1e-9: continue
    s = v[2 * n:].sum()
    if s > best: best, bestv = s, v.copy(); print(f'start {starts}: {s:.6f}', flush=True)
x, y, r = unpack(bestv)
r = r - 1e-9  # shrink slightly so the packing is valid exactly
assert cons(np.concatenate([x, y, r])).min() >= 0
json.dump({'n': n, 'sum': float(r.sum()), 'starts': starts, 'circles': [[float(a), float(b), float(c)] for a, b, c in zip(x, y, r)]}, open(out, 'w'))
print('best', r.sum(), 'starts', starts)
