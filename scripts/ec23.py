# Experiments for article 1.07 (economics of AI agents). Writes scripts/ec_data.json.
# A. Algorithmic collusion: Q-learning duopoly with logit demand, after Calvano, Calzolari, Denicolo and Pastorello (AER 2020).
#    We vary mu, the logit dispersion: smaller mu = buyers more sensitive to price differences (e.g. AI shopping agents).
# B. Varian (1980) model of sales: share lam of buyers compare all prices (agents); the rest are captive. Equilibrium price distribution.
# C. Signalling with cheap writing: applicants send a letter whose quality is costly to produce in proportion to 1/ability;
#    an AI floor b gives everyone quality >= b at no cost. Correlation between letter quality and ability, as b rises.
import json, os, time, math, random
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
t0 = time.time()

# ---------------- A ----------------
A_I, A0, C = 2.0, 0.0, 1.0
def demand(p, mu):
    e = np.exp((A_I - np.asarray(p)) / mu)
    return e / (e.sum() + math.exp(A0 / mu))
def profit(p, mu): return (np.asarray(p) - C) * demand(p, mu)
def nash(mu):
    p = 1.5
    for _ in range(500):
        grid = np.linspace(C, C + 3, 3001)
        br = grid[np.argmax([(g - C) * demand([g, p], mu)[0] for g in grid])]
        if abs(br - p) < 1e-4: break
        p = .5 * p + .5 * br
    return p
def monopoly(mu):
    grid = np.linspace(C, C + 3, 3001)
    return grid[np.argmax([profit([g, g], mu).sum() for g in grid])]
def session(mu, seed, m=15, xi=.1, alpha=.15, delta=.95, beta=4e-6, tmax=2_000_000, stable=100_000):
    rng = random.Random(seed)
    pn, pm = nash(mu), monopoly(mu)
    P = np.linspace(pn - xi * (pm - pn), pm + xi * (pm - pn), m)
    PI = np.zeros((m, m, 2))
    for i in range(m):
        for j in range(m): PI[i, j] = profit([P[i], P[j]], mu)
    PI = PI.tolist()
    # Q initialised to the discounted payoff of each action against a uniformly random opponent (Calvano's choice)
    Q = []
    for k in range(2):
        q0 = [sum(PI[a][b][0] if k == 0 else PI[b][a][1] for b in range(m)) / m / (1 - delta) for a in range(m)]
        Q.append([[q0[a] for a in range(m)] for _ in range(m * m)])
    s = rng.randrange(m * m); same = 0; t = 0
    best = [[max(range(m), key=Q[k][st].__getitem__) for st in range(m * m)] for k in range(2)]
    while t < tmax:
        eps = math.exp(-beta * t)
        acts = []
        for k in range(2):
            acts.append(rng.randrange(m) if rng.random() < eps else best[k][s])
        a0, a1 = acts; s2 = a0 * m + a1
        changed = False
        for k, a in ((0, a0), (1, a1)):
            r = PI[a0][a1][k]; row = Q[k][s]
            row[a] = (1 - alpha) * row[a] + alpha * (r + delta * max(Q[k][s2]))
            nb = max(range(m), key=row.__getitem__)
            if nb != best[k][s]: best[k][s] = nb; changed = True
        same = 0 if changed else same + 1
        s = s2; t += 1
        if same >= stable: break
    # play the greedy strategies from the final state until a cycle; average profit over the cycle
    seen = {}; path = []; st = s
    while st not in seen:
        seen[st] = len(path); a0, a1 = best[0][st], best[1][st]; path.append((a0, a1)); st = a0 * m + a1
    cyc = path[seen[st]:]
    prof = np.mean([(PI[a][b][0] + PI[a][b][1]) / 2 for a, b in cyc])
    price = np.mean([(P[a] + P[b]) / 2 for a, b in cyc])
    pin, pim = profit([pn, pn], mu)[0], profit([pm, pm], mu)[0]
    return dict(mu=mu, seed=seed, converged=same >= stable, periods=t, price=float(price), profit=float(prof),
                delta_index=float((prof - pin) / (pim - pin)), p_nash=float(pn), p_mon=float(pm), cycle=len(cyc))
A = []
for mu in [0.5, 0.25, 0.1, 0.05]:
    for seed in range(10):
        r = session(mu, seed); A.append(r)
        print('A', mu, seed, r['converged'], r['periods'], round(r['price'], 3), round(r['delta_index'], 3), f'{time.time() - t0:.0f}s', flush=True)

# ---------------- B ----------------
def varian(lam, n, r=1.0, draws=200_000, seed=0):
    U = (1 - lam) / n
    rng = np.random.default_rng(seed)
    if lam <= 0: return dict(lam=lam, n=n, mean_price=r, mean_min=r, p_low=r)
    if lam >= 1: return dict(lam=lam, n=n, mean_price=0.0, mean_min=0.0, p_low=0.0)
    p0 = U * r / (U + lam)
    # inverse CDF: (1 - F)^(n-1) = U (r - p) / (lam p)  =>  p = U r / (U + lam (1-F)^(n-1))
    u = rng.random((draws, n))
    p = U * r / (U + lam * (1 - u) ** (n - 1))
    return dict(lam=lam, n=n, mean_price=float(p.mean()), mean_min=float(p.min(1).mean()), p_low=float(p0))
B = [varian(l, n) for n in (2, 5) for l in [0, .01, .02, .05, .1, .2, .3, .4, .5, .6, .7, .8, .9, .95, .99, 1.0]]
print('B done', flush=True)

# ---------------- C ----------------
# Ability theta ~ U[0.2, 1]. Letter quality e costs k * e / theta. Employer pays wage = E[theta | e].
# Separating equilibrium (Riley): e(theta) solves  w'(e) = k/theta with w(e(theta)) = theta  =>  e'(theta) = theta / k,
# e(theta) = (theta^2 - 0.04) / (2k). With an AI floor b, everyone gets quality b free; types whose separating e < b pool at b
# (they cannot signal below b), types above still separate but must exceed b: we compute the equilibrium in which the pool
# [0.2, t*] sends b and types above t* send e(theta) shifted so the marginal type is indifferent.
def signal(b, k=1.0, n=20_000, seed=1):
    rng = np.random.default_rng(seed)
    th = np.sort(rng.uniform(.2, 1, n))
    # marginal type t solves: pooling wage (mean of [0.2,t]) = t - k (e_t - b)/t where e_t is the cheapest separating
    # letter for t (e_t = b + delta). In the limit of the least-cost equilibrium, t's indifference: (0.2 + t)/2 = t - k*gap/t.
    # Separating schedule above t: e(theta) = e_t + (theta^2 - t^2)/(2k).
    # find t: types whose own separating letter (theta^2-0.04)/(2k) would be below b are forced into the pool
    tb = math.sqrt(min(1.0, .04 + 2 * k * b))
    e = np.where(th <= tb, b, b + (tb * (tb - (.2 + tb) / 2) / k) + (th ** 2 - tb ** 2) / (2 * k))
    if b == 0: e = (th ** 2 - .04) / (2 * k)
    noise = rng.normal(0, .02, n)  # small reading noise
    obs = e + noise
    corr = float(np.corrcoef(obs, th)[0, 1])
    pooled = float((th <= tb).mean()) if b > 0 else 0.0
    return dict(b=b, corr=corr, pooled=pooled, mean_letter=float(e.mean()))
Cres = [signal(b) for b in [0, .02, .05, .1, .15, .2, .25, .3, .35, .4, .45, .48, .5]]
print('C done', flush=True)
json.dump(dict(A=A, B=B, C=Cres, seconds=round(time.time() - t0)), open(os.path.join(HERE, 'ec_data.json'), 'w'), indent=1)
print('done', f'{time.time() - t0:.0f}s')
