# Experiments for article 1.08 (AI infrastructure at scale), simulated.
#   A. Training goodput under failures: a synchronous job on N GPUs stops at any GPU's failure, loses the work since
#      its last checkpoint and pays a restart. Failure rate from Llama 3 (419 unexpected interruptions, 54 days, 16,384 GPUs).
#      Checkpoint interval set by the Young-Daly rule. Monte Carlo over 30 days of wall-clock time.
#   B. LLM serving on one GPU: an 8B model on an H100-class GPU, simulated step by step under four scheduling policies:
#      static batching, continuous batching with full-length reservation, paged KV cache, paged + chunked prefill.
# Writes scripts/inf_data.json. Takes a few minutes.
import json, math, os, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
t0 = time.time()

# ---------- A ----------
GPU_HOURS_PER_FAILURE = 54 * 24 * 16384 / 419  # about 50,700 GPU-hours between unexpected interruptions, per GPU
rng = np.random.default_rng(24)
def goodput(n, ckpt_s, restart_s, days=30, runs=40):
    mtbf = GPU_HOURS_PER_FAILURE / n * 3600  # seconds between failures for the whole job
    tau = math.sqrt(2 * ckpt_s * mtbf)  # Young-Daly interval of useful work between checkpoints
    horizon = days * 86400; out = []
    for _ in range(runs):
        t = 0.0; useful = 0.0
        while t < horizon:
            fail = rng.exponential(mtbf)
            # progress in segments of tau + ckpt until the failure
            seg = tau + ckpt_s; full = int(fail // seg)
            useful += full * tau; t += fail
            t += restart_s  # detection, rescheduling, reloading the last checkpoint
        out.append(useful / t)
    return float(np.mean(out)), tau, mtbf
Ares = []
for n in [1024, 4096, 16384, 32768, 65536, 131072, 262144]:
    for ckpt in [10, 60, 300]:
        for restart in [300, 1800]:
            g, tau, mtbf = goodput(n, ckpt, restart)
            Ares.append({'gpus': n, 'ckpt_s': ckpt, 'restart_s': restart, 'goodput': g, 'interval_min': tau / 60, 'mtbf_h': mtbf / 3600})
    print(n, [round(x['goodput'], 3) for x in Ares[-6:]], 'mtbf h', round(Ares[-1]['mtbf_h'], 2))
print('A done', round(time.time() - t0))

# ---------- B ----------
# 8B dense model, bf16 weights 16 GB, H100 SXM: 3.35 TB/s HBM, ~600 TFLOPS effective for prefill.
WEIGHT_MS = 16e9 / 3.35e12 * 1e3            # reading the weights once per step: 4.8 ms
KV_BYTES = 2 * 32 * 8 * 128 * 2              # per token: K and V, 32 layers, 8 KV heads, head dim 128, bf16 = 131 kB
KV_MS_PER_TOKEN = KV_BYTES / 3.35e12 * 1e3   # reading one cached token per step
PREFILL_MS_PER_TOKEN = 2 * 8e9 / 600e12 * 1e3
KV_CAPACITY = int(56e9 / KV_BYTES)           # tokens of KV cache that fit in the memory left over
MAX_NEW = 4096; MAX_BATCH = 256
def workload(rate, seconds, seed):
    r = np.random.default_rng(seed); n = r.poisson(rate * seconds)
    arr = np.sort(r.uniform(0, seconds, n))
    p = np.clip(r.lognormal(np.log(1000), 0.8, n), 32, 8000).astype(int)
    o = np.clip(r.lognormal(np.log(300), 1.0, n), 8, MAX_NEW).astype(int)
    return arr, p, o
def simulate(policy, rate, seconds=240, seed=1):
    arr, P, O = workload(rate, seconds, seed)
    n = len(arr); first = np.full(n, np.nan); done = np.full(n, np.nan)
    queue = []; nxt = 0; t = 0.0
    active = []  # dicts: i, generated, prefilled
    static_batch = []
    while t < seconds * 1.5 and (nxt < n or queue or active):
        while nxt < n and arr[nxt] <= t: queue.append(nxt); nxt += 1
        if not queue and not active:
            if nxt < n: t = arr[nxt]; continue
            break
        # admission
        if policy == 'static':
            if not active and queue:
                take = []
                while queue and len(take) < MAX_BATCH and sum(P[j] + MAX_NEW for j in take + [queue[0]]) <= KV_CAPACITY: take.append(queue.pop(0))
                active = [{'i': j, 'gen': 0, 'pre': P[j]} for j in take]
        else:
            def used():
                if policy == 'reserve': return sum(P[a['i']] + MAX_NEW for a in active)
                return sum(P[a['i']] + a['gen'] for a in active)
            u = used()
            while queue and len(active) < MAX_BATCH:
                j = queue[0]; need = P[j] + (MAX_NEW if policy == 'reserve' else 1)
                if u + need > KV_CAPACITY: break
                queue.pop(0); active.append({'i': j, 'gen': 0, 'pre': 0}); u += need
        # one engine step
        budget = 512 if policy == 'paged+chunked' else 10 ** 9
        pre_tokens = 0; kv_tokens = 0; decoding = []
        for a in active:
            j = a['i']
            if a['pre'] < P[j]:
                take = min(P[j] - a['pre'], budget - pre_tokens)
                if take > 0: a['pre'] += take; pre_tokens += take
                if a['pre'] >= P[j] and policy != 'static': pass
            else:
                decoding.append(a); kv_tokens += P[j] + a['gen']
        step = WEIGHT_MS + kv_tokens * KV_MS_PER_TOKEN + pre_tokens * PREFILL_MS_PER_TOKEN
        t += step / 1e3
        for a in decoding:
            j = a['i']
            if a['gen'] < O[j]:
                a['gen'] += 1
                if a['gen'] == 1: first[j] = t
                if a['gen'] >= O[j]: done[j] = t
        # paged: if memory overflows as sequences grow, preempt the newest (recompute later)
        if policy in ('paged', 'paged+chunked'):
            while sum(P[a['i']] + a['gen'] for a in active) > KV_CAPACITY and len(active) > 1:
                a = active.pop(); queue.insert(0, a['i']); first[a['i']] = np.nan
        if policy == 'static':
            if all(a['gen'] >= O[a['i']] for a in active): active = []
        else:
            active = [a for a in active if a['gen'] < O[a['i']]]
    ok = ~np.isnan(done) & (arr < seconds)
    ttft = first[ok] - arr[ok]; e2e = done[ok] - arr[ok]
    tpot = (done[ok] - first[ok]) / np.maximum(O[ok] - 1, 1)
    gen_tokens = O[ok].sum()
    return {'policy': policy, 'rate': rate, 'completed': int(ok.sum()), 'offered': int((arr < seconds).sum()),
            'tokens_per_s': float(gen_tokens / seconds), 'ttft_p50': float(np.median(ttft)) if len(ttft) else None,
            'ttft_p99': float(np.percentile(ttft, 99)) if len(ttft) else None, 'tpot_mean_ms': float(np.mean(tpot) * 1e3) if len(tpot) else None,
            'tpot_p99_ms': float(np.percentile(tpot, 99) * 1e3) if len(tpot) else None}
Bres = []
for policy in ['static', 'reserve', 'paged', 'paged+chunked']:
    for rate in [1, 2, 4, 6, 8, 10, 12, 14, 16]:
        r = simulate(policy, rate); Bres.append(r)
        print(policy, rate, r['completed'], '/', r['offered'], 'tok/s', round(r['tokens_per_s']), 'ttft p99', r['ttft_p99'] and round(r['ttft_p99'], 2), 'tpot', r['tpot_mean_ms'] and round(r['tpot_mean_ms'], 1), 'p99', r['tpot_p99_ms'] and round(r['tpot_p99_ms'], 1), round(time.time() - t0))
json.dump({'A': Ares, 'B': Bres, 'model': {'weight_ms': WEIGHT_MS, 'kv_bytes': KV_BYTES, 'kv_capacity': KV_CAPACITY, 'prefill_ms_per_token': PREFILL_MS_PER_TOKEN},
           'gpu_hours_per_failure': GPU_HOURS_PER_FAILURE, 'seconds': time.time() - t0}, open(f'{HERE}/inf_data.json', 'w'), indent=1)
print('done', round(time.time() - t0))
