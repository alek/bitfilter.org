# Reliability arithmetic for long agent runs (article 6.09): compounding per-step error, verifiers and retries,
# checkpointing, pass@k against pass^k across heterogeneous tasks, constant against decreasing hazards, and
# voting among agents whose errors are correlated. Pure Python, seconds to run; writes scripts/demo82_out.json.
# Every model here is a toy with stated assumptions; the article reports them as arithmetic, not as measurements.
import json, math, os, random, time
T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = {}

# 1. Compounding: a task of n independent steps, each succeeding with probability p, succeeds with p^n.
#    The 50% horizon is n50 = ln 0.5 / ln p.
comp = []
for p in (0.9, 0.95, 0.99, 0.995, 0.999, 0.9999):
    comp.append({'p': p, 'n50': math.log(0.5) / math.log(p),
                 'success': {n: p ** n for n in (10, 100, 1000, 10000)}})
OUT['compounding'] = comp

# 2. Verifiers and retries. Each step fails with probability e. A verifier flags a failed step with recall d and
#    a good step with false-positive rate f. A flagged step is redone (fresh attempt, same e), up to r retries; if the
#    retries run out the task fails. An unflagged failure propagates silently and the task fails at the end.
#    Analytic per-step success and expected attempts, checked by Monte Carlo.
def step_stats(e, d, f, r):
    # States per attempt: good&accepted (1-e)(1-f); good&flagged (1-e)f; bad&flagged e d; bad&accepted e(1-d).
    acc_good, flag, acc_bad = (1 - e) * (1 - f), (1 - e) * f + e * d, e * (1 - d)
    succ = sum(acc_good * flag ** k for k in range(r + 1))
    attempts = sum((k + 1) * (acc_good + acc_bad) * flag ** k for k in range(r + 1)) + (r + 1) * flag ** (r + 1)
    return succ, attempts
def mc_task(e, d, f, r, n, rng):
    calls = 0
    for _ in range(n):
        for k in range(r + 1):
            calls += 1
            bad = rng.random() < e
            flagged = rng.random() < (d if bad else f)
            if not flagged:
                if bad: return False, calls
                break
        else: return False, calls
    return True, calls
ver = []
rng = random.Random(609)
n = 200
for e in (0.01, 0.03):
    for d, f in ((0.0, 0.0), (0.5, 0.02), (0.9, 0.05), (0.99, 0.05), (0.99, 0.3)):
        for r in (1, 3):
            s, a = step_stats(e, d, f, r)
            runs = [mc_task(e, d, f, r, n, rng) for _ in range(2000)]
            ver.append({'e': e, 'recall': d, 'fpr': f, 'retries': r, 'n': n,
                        'task_success': s ** n, 'calls_per_step': a,
                        'mc_success': sum(x for x, _ in runs) / len(runs)})
OUT['verifier'] = ver

# 3. Checkpointing. A run of n steps hits a fatal (unrecoverable-in-place) error at each step with probability h.
#    Without checkpoints, a failure restarts the run from step 0; with a checkpoint every c steps, from the last
#    checkpoint, at a cost of s steps per checkpoint written. Expected steps to finish, analytic (segment-wise).
def expected_steps(n, h, c, s):
    # A segment of length L completes in expected (1/(1-h)^L - 1)/h steps (geometric restarts, partial work lost).
    q = 1 - h
    def seg(L): return (q ** -L - 1) / h
    full, rest = divmod(n, c)
    total = full * (seg(c) + s) + (seg(rest) if rest else 0)
    return total
ck = []
for h in (0.001, 0.003, 0.01):
    row = {'h': h, 'n': 1000, 'no_checkpoint': expected_steps(1000, h, 1000, 0)}
    best = min(((expected_steps(1000, h, c, 5), c) for c in range(5, 1001, 5)))
    row['best_interval'] = best[1]; row['best_expected'] = best[0]
    row['young_interval'] = math.sqrt(2 * 5 / h)        # Young's 1974 first-order optimum, sqrt(2 * cost / rate)
    ck.append(row)
OUT['checkpoint'] = ck

# 4. pass@k against pass^k. Tasks differ: each task has its own per-trial success q drawn from Beta(a, b).
#    pass@k = E[1 - (1-q)^k] (any of k trials succeeds); pass^k = E[q^k] (all k succeed).
def beta_moments(a, b, k):
    # E[q^k] for q ~ Beta(a, b) = prod_{i<k} (a+i)/(a+b+i)
    m = 1.0
    for i in range(k): m *= (a + i) / (a + b + i)
    return m
def pass_any(a, b, k):
    # E[(1-q)^k] = E[q'^k] with q' ~ Beta(b, a)
    return 1 - beta_moments(b, a, k)
pk = []
for name, mean, conc in (('homogeneous tasks (every task q = mean)', 0.6, None), ('moderately mixed tasks', 0.6, 4.0), ('polarized tasks', 0.6, 1.0)):
    rows = []
    for k in (1, 2, 4, 8, 16):
        if conc is None:
            rows.append({'k': k, 'pass_at_k': 1 - (1 - mean) ** k, 'pass_hat_k': mean ** k})
        else:
            a, b = mean * conc, (1 - mean) * conc
            rows.append({'k': k, 'pass_at_k': pass_any(a, b, k), 'pass_hat_k': beta_moments(a, b, k)})
    pk.append({'name': name, 'mean': mean, 'concentration': conc, 'rows': rows})
OUT['passk'] = pk

# 5. Constant against decreasing hazard. With a constant hazard the success curve is exponential: S(t) = 2^(-t/h50).
#    With a Weibull hazard of shape k < 1 (agents that survive the first stretch are less likely to fail later),
#    S(t) = 2^(-(t/h50)^k). Both curves pass through 50% at the horizon h50; they disagree about long tasks.
haz = []
for k in (1.0, 0.75, 0.5):
    haz.append({'shape': k, 'success': {m: 2 ** (-(m ** k)) for m in (0.125, 0.25, 0.5, 1, 2, 4, 8, 16)},
                'horizon_80_over_50': (math.log(0.8) / math.log(0.5)) ** (1 / k)})
OUT['hazard'] = haz

# 6. Voting among agents. m agents answer a binary question, each correct with probability a. With independent errors,
#    majority voting drives accuracy to 1. With correlated errors (a shared failure mode: with probability rho all
#    agents copy one common draw, otherwise they draw independently) accuracy saturates. Monte Carlo.
def vote(m, a, rho, trials, rng):
    ok = 0
    for _ in range(trials):
        if rng.random() < rho:
            ok += rng.random() < a
        else:
            c = sum(rng.random() < a for _ in range(m))
            ok += c * 2 > m
    return ok / trials
rng = random.Random(6090)
vt = []
for rho in (0.0, 0.2, 0.5):
    vt.append({'rho': rho, 'acc': {m: vote(m, 0.7, rho, 40000, rng) for m in (1, 3, 5, 9, 15, 25)}})
OUT['voting'] = vt
# Limit as m grows: (1 - rho) * 1 + rho * a.
OUT['voting_limit'] = {str(r): (1 - r) + r * 0.7 for r in (0.0, 0.2, 0.5)}

# 7. Handoffs. A pipeline of m agents passes a requirement list of 20 items; each handoff drops each item with
#    probability l unless the item is re-read from a shared source of truth (a spec file) with probability g.
hand = []
for l in (0.02, 0.05):
    for g in (0.0, 0.5, 0.9):
        hand.append({'loss': l, 'reread': g, 'complete': {m: ((1 - l * (1 - g)) ** (m - 1)) ** 20 for m in (1, 2, 3, 5, 8)}})
OUT['handoff'] = hand

OUT['seconds'] = round(time.time() - T0, 1)
json.dump(OUT, open(f'{HERE}/demo82_out.json', 'w'), indent=1)
for k in ('compounding', 'checkpoint', 'voting', 'voting_limit'): print(k, json.dumps(OUT[k])[:600])
for v in OUT['verifier']: print({k: (round(x, 4) if isinstance(x, float) else x) for k, x in v.items()})
for p in OUT['passk']: print(p['name'], [(r['k'], round(r['pass_at_k'], 3), round(r['pass_hat_k'], 3)) for r in p['rows']])
for hz in OUT['hazard']: print(hz['shape'], {m: round(s, 4) for m, s in hz['success'].items()}, round(hz['horizon_80_over_50'], 3))
for hd in OUT['handoff']: print(hd['loss'], hd['reread'], {m: round(s, 3) for m, s in hd['complete'].items()})
print('seconds', OUT['seconds'])
