# Demonstrations for article 5.05 (site reliability engineering): python3 scripts/demo65.py
# Three small models, all seeded, all finishing in seconds; results go to scripts/demo65_out.json.
#  1. A retry storm: a queue with client timeouts and retries, pushed by a short load spike.
#     Does it return to health when the spike ends (it should), or stay overloaded (metastable)?
#  2. Hedged requests: tail latency of one request, a hedged request and a 100-way fan-out,
#     with independent and with correlated slowness.
#  3. Shuffle sharding: how many other customers share every worker with one poisonous customer.
import json, os, math, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = {}

# ---------------------------------------------------------------- 1. retry storm
# Discrete time, one tick = 10 ms. Server completes MU requests per tick, FIFO. A client waits TIMEOUT
# ticks; if its request has not completed, it gives up and (policy permitting) sends a new attempt. The
# abandoned copy stays in the queue and is served later, wasting capacity, unless the server drops
# requests whose deadline has passed. Load: 80% of capacity, with a spike to 150% for 2 s (200 ticks).
MU, TIMEOUT, TICKS = 100, 30, 3000
BASE, SPIKE, S0, S1 = 0.80, 1.50, 500, 700
POLICIES = {
    'no retries':              dict(retries=0, budget=None, drop=False, backoff=0),
    'three retries':           dict(retries=3, budget=None, drop=False, backoff=0),
    'retries with backoff':    dict(retries=3, budget=None, drop=False, backoff=60),
    'retry budget (10%)':      dict(retries=3, budget=0.10, drop=False, backoff=0),
    'retries, drop expired':   dict(retries=3, budget=None, drop=True, backoff=0),
}

def storm(p, seed=5):
    rng = np.random.default_rng(seed)
    q = collections.deque()            # (request id, deadline tick)
    done = set(); deadlines = collections.defaultdict(list); later = collections.defaultdict(list)
    meta = {}; nid = 0; born = {}; ok_users = {}
    tokens = 0.0
    good, offered, served_late, qlen = [], [], [], []
    def send(t, k, user):
        nonlocal nid
        nid += 1; meta[nid] = (k, user); q.append((nid, t + TIMEOUT, user)); deadlines[t + TIMEOUT].append(nid)
    for t in range(TICKS):
        lam = (SPIKE if S0 <= t < S1 else BASE) * MU
        new = rng.poisson(lam)
        if p['budget'] is not None: tokens = min(tokens + p['budget'] * new, 10 * MU)
        sent = new
        for _ in range(new):
            nid_user = len(born); born[nid_user] = t; send(t, 0, nid_user)
        for k, user in later.pop(t, []): send(t, k, user); sent += 1
        # clients whose deadline is now give up, and may retry
        for r in deadlines.pop(t, []):
            k, user = meta.pop(r)
            if r in done: done.discard(r); continue
            if k < p['retries']:
                if p['budget'] is not None:
                    if tokens < 1: continue
                    tokens -= 1
                if p['backoff']:
                    later[t + 1 + int(rng.integers(0, p['backoff'] * 2 ** k))].append((k + 1, user))
                else:
                    send(t, k + 1, user); sent += 1
        # the server works through the queue
        cap, ok, late = MU, 0, 0
        while cap > 0 and q:
            r, dl, user = q.popleft()
            if dl <= t:
                if p['drop']: cap -= 0.02; continue      # checking a deadline costs 2% of a request
                late += 1; cap -= 1; continue             # served, but nobody is waiting
            done.add(r); ok_users.setdefault(user, t); ok += 1; cap -= 1
        good.append(ok); offered.append(sent); served_late.append(late); qlen.append(len(q))
    # share of user requests (first attempts) born in each window that eventually succeeded
    users = np.zeros(TICKS); wins = np.zeros(TICKS)
    for u, t0 in born.items():
        users[t0] += 1
        if u in ok_users: wins[t0] += 1
    lat_after = [ok_users[u] - t0 for u, t0 in born.items() if TICKS - 600 <= t0 < TICKS - 100 and u in ok_users]
    lat_before = [ok_users[u] - t0 for u, t0 in born.items() if 300 <= t0 < S0 and u in ok_users]
    return good, offered, served_late, qlen, users, wins, lat_before, lat_after

storms = {}
for name, p in POLICIES.items():
    g, o, l, ql, us, ws, lb, la = storm(p)
    def mean(a, i, j): return float(np.mean(a[i:j])) / MU
    def succ(i, j): return float(ws[i:j].sum() / us[i:j].sum())
    storms[name] = dict(
        goodput=[round(float(np.mean(g[i:i + 20])) / MU, 4) for i in range(0, TICKS, 20)],
        success=[round(float(ws[i:i + 20].sum() / max(1, us[i:i + 20].sum())), 4) for i in range(0, TICKS - 100, 20)],
        success_before=succ(300, S0), success_during=succ(S0, S1), success_after=succ(TICKS - 600, TICKS - 100),
        offered=[round(float(np.mean(o[i:i + 20])) / MU, 4) for i in range(0, TICKS, 20)],
        before=mean(g, 300, S0), during=mean(g, S0, S1), after=mean(g, TICKS - 500, TICKS),
        latency_before_ms=[10 * float(np.percentile(lb, 50)), 10 * float(np.percentile(lb, 99))] if lb else None,
        latency_after_ms=[10 * float(np.percentile(la, 50)), 10 * float(np.percentile(la, 99))] if la else None,
        offered_after=mean(o, TICKS - 500, TICKS), late_after=mean(l, TICKS - 500, TICKS),
        queue_end=ql[-1])
OUT['storm'] = dict(mu=MU, timeout_ticks=TIMEOUT, tick_ms=10, ticks=TICKS, base=BASE, spike=SPIKE,
                    spike_ticks=[S0, S1], policies=storms)

# ---------------------------------------------------------------- 2. hedged requests
# A leaf's latency: 98% lognormal around 10 ms, 2% "slow" (a GC pause, a busy neighbor) around 150 ms.
rng = np.random.default_rng(7)
N = 1_000_000
def leaf(n, slow=None):
    fast = rng.lognormal(math.log(10), 0.35, n)
    s = rng.random(n) < 0.02 if slow is None else slow
    return np.where(s, rng.lognormal(math.log(150), 0.5, n), fast), s
a, sa = leaf(N)
d = float(np.percentile(a, 95))
b, _ = leaf(N)                                   # independent second attempt
hedged = np.minimum(a, d + b)
bc, _ = leaf(N, slow=sa)                         # correlated: second attempt slow whenever the first was
hedged_c = np.minimum(a, d + bc)
def pct(x): return {k: round(float(np.percentile(x, q)), 1) for k, q in (('p50', 50), ('p99', 99), ('p999', 99.9))}
# 100-way fan-out: a user request waits for the slowest of 100 leaves (200,000 user requests).
F, M = 100, 200_000
fan = leaf(F * M)[0].reshape(M, F).max(axis=1)
fa = leaf(F * M)[0].reshape(M, F); fb = leaf(F * M)[0].reshape(M, F)
dd = float(np.percentile(a, 95))
fan_h = np.minimum(fa, dd + fb).max(axis=1)
OUT['hedge'] = dict(hedge_after_ms=round(d, 1), single=pct(a), hedged=pct(hedged), hedged_correlated=pct(hedged_c),
                    extra_load=round(float(np.mean(a > d)), 4), fanout=F, fan=pct(fan), fan_hedged=pct(fan_h),
                    p_slow_leaf=0.02, p_any_slow=round(1 - 0.98 ** F, 4),
                    ccdf=dict(x=list(range(5, 400, 5)),
                              single=[float(np.mean(a > x)) for x in range(5, 400, 5)],
                              hedged=[float(np.mean(hedged > x)) for x in range(5, 400, 5)],
                              hedged_c=[float(np.mean(hedged_c > x)) for x in range(5, 400, 5)],
                              fan=[float(np.mean(fan > x)) for x in range(5, 400, 5)]))

# ---------------------------------------------------------------- 3. shuffle sharding
# 100 workers. Plain sharding: 25 fixed shards of 4. Shuffle sharding: each customer gets a random 4 of 100.
# A poisonous customer crashes every worker it touches; how many of 10,000 other customers lose all
# their workers (full outage) or some (degraded)?
W, K, C = 100, 4, 10_000
rng = np.random.default_rng(11)
plain_full = 1 / (W // K)
shards = np.array([rng.choice(W, K, replace=False) for _ in range(C)])
bad = set(rng.choice(W, K, replace=False).tolist())
hits = np.array([len(bad.intersection(s.tolist())) for s in shards])
OUT['shuffle'] = dict(workers=W, k=K, customers=C, plain_full=plain_full,
                      full=float(np.mean(hits == K)), partial=float(np.mean((hits > 0) & (hits < K))),
                      none=float(np.mean(hits == 0)), combos=math.comb(W, K),
                      hist=[int(np.sum(hits == i)) for i in range(K + 1)])
json.dump(OUT, open(f'{HERE}/demo65_out.json', 'w'), indent=1)
for k, v in storms.items():
    print(f"{k:24s} succ {v['success_before']:.2f}/{v['success_during']:.2f}/{v['success_after']:.2f} before {v['before']:.2f} during {v['during']:.2f} after {v['after']:.2f} offered_after {v['offered_after']:.2f} late_after {v['late_after']:.2f} queue_end {v['queue_end']} lat {v['latency_before_ms']} {v['latency_after_ms']}")
print('hedge', {k: v for k, v in OUT['hedge'].items() if k != 'ccdf'})
print('shuffle', OUT['shuffle'])
