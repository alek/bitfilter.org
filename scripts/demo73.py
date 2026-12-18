# Demonstrations for article 6.01 (self-distillation). Runs in well under a minute; writes scripts/demo73_out.json.
#   python3 scripts/demo73.py           replays the arXiv monthly counts from the cache
#   python3 scripts/demo73.py --fetch   refetches the counts from the arXiv API (one request every 3.5 s)
# 1. arXiv: papers per month whose abstract mentions self-distillation together with language models or
#    reasoning, and the subset mentioning on-policy self-distillation (Jan 2024 to Dec 2026).
# 2. Kernel self-distillation (Mobahi et al. 2020): refitting kernel ridge regression to its own predictions
#    shrinks the effective number of basis functions, so test error first falls and then rises.
# 3. Forward vs reverse KL: fitting one Gaussian to a two-mode target.
# 4. Sharpening toy: a model's distribution over twelve solution strategies for a family of problems,
#    trained by (a) ideal KL-regularized RL, (b) rejection-sampling self-training (STaR/RFT), and
#    (c) self-distillation toward a teacher that conditions on a sampled correct solution;
#    we track pass@1, pass@16, the entropy among correct strategies and an out-of-distribution test.
# 5. Model collapse: refitting a Gaussian to its own samples, replacing vs accumulating data.
import json, os, sys, time, urllib.request, re
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); C = f'{HERE}/demo73_cache'; os.makedirs(C, exist_ok=True)
OUT = {}

# 1. arXiv monthly counts --------------------------------------------------------------------------------
def count(query):
    url = 'https://export.arxiv.org/api/query?max_results=1&search_query=' + query
    for attempt in range(4):
        try:
            x = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'bitfilter-demo73/1.0'}), timeout=60).read().decode()
            return int(re.search(r'<opensearch:totalResults[^>]*>(\d+)<', x).group(1))
        except Exception as e:
            print('retry', attempt, e, flush=True); time.sleep(10)
    raise RuntimeError('arXiv count failed')
cache_p = f'{C}/monthly_counts.json'
if '--fetch' in sys.argv or not os.path.exists(cache_p):
    months = [(y, m) for y in (2024, 2025, 2026) for m in range(1, 13)]
    res = {}
    for y, m in months:
        a = f'{y}{m:02d}010000'; ny, nm = (y + (m == 12), m % 12 + 1); b = f'{ny}{nm:02d}010000'
        rng = f'+AND+submittedDate:%5B{a}+TO+{b}%5D'
        sd = count('abs:%22self-distillation%22+AND+(abs:LLM+OR+abs:%22language+model%22+OR+abs:reasoning)' + rng); time.sleep(3.5)
        op = count('abs:%22on-policy+self-distillation%22' + rng); time.sleep(3.5)
        res[f'{y}-{m:02d}'] = {'self_distillation_llm': sd, 'on_policy_self_distillation': op}
        print(y, m, sd, op, flush=True)
    json.dump(res, open(cache_p, 'w'), indent=1)
res = json.load(open(cache_p))
OUT['arxiv_monthly'] = res
tot = lambda key, yr: sum(v[key] for k, v in res.items() if k.startswith(str(yr)))
OUT['arxiv_totals'] = {str(y): {'sd': tot('self_distillation_llm', y), 'opsd': tot('on_policy_self_distillation', y)} for y in (2024, 2025, 2026)}

# 2. Kernel self-distillation -----------------------------------------------------------------------------
rng = np.random.default_rng(73)
n = 60
x = np.sort(rng.uniform(-1, 1, n)); f = lambda t: np.sin(3 * t) + 0.5 * np.cos(7 * t)
y = f(x) + rng.normal(0, 0.35, n)
xt = np.linspace(-1, 1, 400)
K = np.exp(-(x[:, None] - x[None, :]) ** 2 / (2 * 0.05 ** 2))
Kt = np.exp(-(xt[:, None] - x[None, :]) ** 2 / (2 * 0.05 ** 2))
lam = 0.002
w, V = np.linalg.eigh(K)
target = y.copy(); rows = []
for r in range(0, 12):
    alpha = np.linalg.solve(K + lam * n * np.eye(n), target)
    pred_tr = K @ alpha; pred_te = Kt @ alpha
    # effective number of basis functions: the shrinkage factor of the round-r operator, summed over eigendirections
    shrink = (w / (w + lam * n)) ** (r + 1)
    rows.append({'round': r, 'test_mse': float(np.mean((pred_te - f(xt)) ** 2)), 'train_mse_vs_labels': float(np.mean((pred_tr - y) ** 2)),
                 'eff_dims': float(shrink.sum())})
    target = pred_tr
OUT['kernel_sd'] = rows

# 3. Forward vs reverse KL ---------------------------------------------------------------------------------
g = np.linspace(-8, 8, 4001); dx = g[1] - g[0]
N = lambda t, m, s: np.exp(-(t - m) ** 2 / (2 * s * s)) / (s * np.sqrt(2 * np.pi))
p = 0.5 * N(g, -2.5, 0.7) + 0.5 * N(g, 2.5, 0.7)
best_f = best_r = None
for m in np.linspace(-4, 4, 161):
    for s in np.linspace(0.3, 4, 149):
        q = N(g, m, s) + 1e-300
        fk = np.sum(p * (np.log(p + 1e-300) - np.log(q))) * dx
        rk = np.sum(q * (np.log(q) - np.log(p + 1e-300))) * dx
        if best_f is None or fk < best_f[0]: best_f = (fk, m, s)
        if best_r is None or rk < best_r[0]: best_r = (rk, m, s)
OUT['kl_fit'] = {'forward': {'mean': round(best_f[1], 2), 'sd': round(best_f[2], 2)}, 'reverse': {'mean': round(best_r[1], 2), 'sd': round(best_r[2], 2)}}

# 4. Sharpening toy ------------------------------------------------------------------------------------------
# Twelve strategies; the base model prefers some. On in-distribution problems, strategies 0-5 are correct
# (with different base probabilities) and 6-11 are wrong. An out-of-distribution family is solvable only by
# strategies 4 and 5, which the base model rarely uses.
Kst = 12
base = np.array([0.20, 0.12, 0.08, 0.05, 0.03, 0.02, 0.16, 0.12, 0.09, 0.06, 0.04, 0.03]); base /= base.sum()
correct = np.zeros(Kst, bool); correct[:6] = True
ood_ok = np.zeros(Kst, bool); ood_ok[[4, 5]] = True
def stats(pi):
    p1 = pi[correct].sum(); pc = pi[correct] / p1
    return {'pass1': float(p1), 'pass16': float(1 - (1 - p1) ** 16), 'entropy_correct_bits': float(-(pc * np.log2(pc)).sum()),
            'ood_pass1': float(pi[ood_ok].sum()), 'ood_pass16': float(1 - (1 - pi[ood_ok].sum()) ** 16)}
def run(update, steps=12):
    pi = base.copy(); hist = [stats(pi)]
    for _ in range(steps): pi = update(pi); hist.append(stats(pi))
    return hist, pi
beta = 0.5
def rl(pi):      # closed form of KL-regularized RL with a 0/1 reward, one step of size 1/beta from the current policy
    w = pi * np.exp(correct / beta); return w / w.sum()
def star(pi):    # rejection-sampling self-training on 64 samples per step: refit to the empirical correct samples (with smoothing)
    s = rng.multinomial(64, pi) * correct
    emp = (s + 0.01) / (s + 0.01).sum()
    return 0.5 * pi + 0.5 * emp
def sd(pi):      # self-distillation toward a teacher that conditions on a sampled correct solution: the teacher boosts
                 # strategies similar to the one in context; similarity is highest to itself, so the update tilts by
                 # P(strategy | correct context) - a pointwise mutual-information tilt that favors already-dominant modes
    pc = np.where(correct, pi, 0); pc /= pc.sum()
    sim = 0.15 + 0.85 * np.eye(Kst)               # teacher's preference for strategies like the one it was shown
    teacher = (pc[:, None] * (pi[None, :] * sim)).sum(0)
    teacher = np.where(correct, teacher * 3.0, teacher)  # the shown solution also makes correct answers likelier overall
    teacher /= teacher.sum()
    return 0.5 * pi + 0.5 * teacher
toy = {}
for name, upd in (('rl', rl), ('star', star), ('self_distill', sd)):
    hist, pi = run(upd); toy[name] = {'history': hist, 'final_policy': [round(float(v), 4) for v in pi]}
toy['base'] = stats(base)
OUT['sharpening'] = toy

# 5. Model collapse -----------------------------------------------------------------------------------------
def collapse(accumulate, gens=200, n=50, seeds=200):
    sds = np.zeros((seeds, gens + 1))
    for sdi in range(seeds):
        r = np.random.default_rng(1000 + sdi)
        data = r.normal(0, 1, n); mu, s = data.mean(), data.std(ddof=1); sds[sdi, 0] = s
        pool = data.copy()
        for t in range(1, gens + 1):
            new = r.normal(mu, s, n)
            pool = np.concatenate([pool, new]) if accumulate else new
            mu, s = pool.mean(), pool.std(ddof=1); sds[sdi, t] = s
    return {'gens': [0, 10, 50, 100, 200], 'median_sd': [float(np.median(sds[:, g])) for g in (0, 10, 50, 100, 200)]}
OUT['collapse'] = {'replace': collapse(False), 'accumulate': collapse(True)}

json.dump(OUT, open(f'{HERE}/demo73_out.json', 'w'), indent=1)
print(json.dumps({k: v for k, v in OUT.items() if k != 'arxiv_monthly'}, indent=1)[:6000])
