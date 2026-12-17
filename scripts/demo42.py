# Demonstrations for article 3.06 (containers, microVMs and unikernels on GPU clouds).
# python3 scripts/demo42.py -> scripts/demo42_out.json. Seconds; no containers or VMs are started.
#   1. measured on this machine: thread, fork, fork+exec, interpreter and framework start costs
#   2. a cold-start model for a GPU inference replica (stated assumptions)
#   3. a gang-scheduling simulation on 8-GPU nodes grouped into NVLink racks
import json, os, time, subprocess, threading, statistics, platform, sys, heapq
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = {'machine': platform.platform(), 'cpu': platform.processor()}

# ---------------------------------------------------------------- 1. start costs on this machine
def t_thread(n=2000):
    t = time.perf_counter()
    for _ in range(n):
        th = threading.Thread(target=lambda: None); th.start(); th.join()
    return (time.perf_counter() - t) / n
def t_fork(n=300):
    t = time.perf_counter()
    for _ in range(n):
        pid = os.fork()
        if pid == 0: os._exit(0)
        os.waitpid(pid, 0)
    return (time.perf_counter() - t) / n
def t_spawn(cmd, n):
    ts = []
    for _ in range(n):
        t = time.perf_counter(); subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); ts.append(time.perf_counter() - t)
    return statistics.median(ts)
OUT['start'] = {
    'thread start + join': t_thread(),
    'fork + exit (no exec)': t_fork(),
    'fork + exec /usr/bin/true': t_spawn(['/usr/bin/true'], 200),
    'python3 -c pass': t_spawn([sys.executable, '-c', 'pass'], 20),
    'python3 -c "import numpy"': t_spawn([sys.executable, '-c', 'import numpy'], 10),
}
try:
    OUT['start']['python3 -c "import torch"'] = t_spawn([sys.executable, '-c', 'import torch'], 5)
except Exception:
    pass

# ---------------------------------------------------------------- 2. cold start of an inference replica
# Assumptions (stated in the article): image 12 GB (CUDA, PyTorch, serving engine); registry
# throughput 1 GB/s per node; weights 140 GB (a 70B model in BF16); weights from object storage
# at 2 GB/s per node, or from a peer over a 50 GB/s (400 Gb/s) RDMA link, or from local NVMe at 6 GB/s;
# process and CUDA init 15 s; engine warm-up (graph capture, KV allocation) 30 s.
IMG, REG, W = 12.0, 1.0, 140.0
init, warm = 15.0, 30.0
def scenario(img_read_frac, img_bw, w_bw, snapshot=False):
    pull = IMG * img_read_frac / img_bw
    if snapshot:   # restore a post-warm-up process snapshot instead of init + warm-up
        return dict(pull=pull, init=0.0, weights=W / w_bw, warm=3.0)
    return dict(pull=pull, init=init, weights=W / w_bw, warm=warm)
cs = {
    'full pull, weights from object store': scenario(1.0, REG, 2.0),
    'lazy pull (90% read), weights from object store': scenario(0.9, REG, 2.0),
    'image cached on node, weights from object store': scenario(0.0, REG, 2.0),
    'image cached, weights from local NVMe': scenario(0.0, REG, 6.0),
    'image cached, weights from a peer over RDMA': scenario(0.0, REG, 50.0),
    'image cached, weights over RDMA, warm snapshot': scenario(0.0, REG, 50.0, snapshot=True),
}
for k, v in cs.items(): v['total'] = sum(v.values())
# scale-out: 64 nodes start at once. Registry egress capped at 25 GB/s total vs peer-to-peer distribution.
n = 64
reg_total = 25.0
OUT['coldstart'] = dict(assumptions=dict(image_gb=IMG, registry_gbs=REG, weights_gb=W, init_s=init, warmup_s=warm),
                        rows=cs,
                        fleet=dict(nodes=n, registry_cap_gbs=reg_total,
                                   central_image_s=n * IMG / min(reg_total, n * REG),
                                   p2p_image_s=IMG / REG * (1 + np.log2(n) * 0.1),
                                   central_weights_s=n * W / min(reg_total * 4, n * 2.0)))

# ---------------------------------------------------------------- 3. gang scheduling on NVLink racks
# 128 nodes x 8 GPUs = 1,024 GPUs, in 16 racks of 8 nodes (one NVLink/fabric domain per rack).
# Jobs arrive as a Poisson stream; sizes 1-256 GPUs; durations log-normal. Three policies:
#  A. greedy, no gang: allocate GPUs as they free up; a job holds partial allocations while it waits
#  B. gang, first fit: start a job only when all its GPUs are free; take free GPUs anywhere
#  C. gang, topology-aware: as B, but jobs of 8+ GPUs take whole nodes, packed into as few racks
#     as possible, and jobs under 8 GPUs fill partially used nodes first (best fit)
NODES, GPN, RACK = 128, 8, 8
def jobs(seed, n=3000, load=0.9):
    r = np.random.default_rng(seed)
    sizes = r.choice([1, 2, 4, 8, 16, 32, 64, 128, 256], size=n, p=[.22, .12, .14, .2, .12, .09, .06, .03, .02])
    dur = r.lognormal(1.0, 1.0, n)
    mean_work = (sizes * dur).mean()
    rate = load * NODES * GPN / mean_work
    arr = np.cumsum(r.exponential(1 / rate, n))
    return list(zip(arr, sizes, dur))
SLOW = 0.10   # a job of 16+ GPUs runs 10% longer for every extra rack it spans (cross-rack traffic)
def simulate(policy, J):
    free = np.full(NODES, GPN)
    i, queue, waits, jct, spans, lastt = 0, [], [], [], [], 0.0
    busy_area = idle_held_area = 0.0; deadlock = False
    held = {}                                   # policy A: partial holdings of jobs not yet started
    def alloc(sz, topo):
        if not topo:
            take, need = [], sz
            for nd in range(NODES):
                if need == 0: break
                k = min(free[nd], need)
                if k: take.append((nd, k)); need -= k
            return take if need == 0 else None
        if sz < GPN:
            cand = [nd for nd in range(NODES) if free[nd] >= sz]
            if not cand: return None
            nd = min(cand, key=lambda x: (free[x], x)); return [(nd, sz)]       # best fit
        nn = int(np.ceil(sz / GPN))
        full = [nd for nd in range(NODES) if free[nd] == GPN]
        if len(full) < nn: return None
        by_rack = {}
        for nd in full: by_rack.setdefault(nd // RACK, []).append(nd)
        fit = [v for v in by_rack.values() if len(v) >= nn]
        if fit: v = min(fit, key=len); return [(nd, GPN) for nd in v[:nn]]
        take = []
        for v in sorted(by_rack.values(), key=lambda v: -len(v)):
            for nd in v:
                if len(take) < nn: take.append((nd, GPN))
        return take
    def start(jid, at, sz, d, take, t):
        r = len({nd // RACK for nd, _ in take})
        dd = d * (1 + SLOW * (r - 1)) if sz >= 16 else d
        waits.append(t - at); jct.append(t - at + dd)
        if sz >= 16: spans.append(r)
        heapq.heappush(events, (t + dd, jid, take, sz))
    events = []
    while i < len(J) or queue or events:
        nt = min(J[i][0] if i < len(J) else np.inf, events[0][0] if events else np.inf)
        if nt == np.inf: deadlock = True; break
        running = sum(e[3] for e in events); held_n = sum(k for v in held.values() for _, k in v)
        busy_area += running * (nt - lastt); idle_held_area += held_n * (nt - lastt); lastt = t = nt
        while events and events[0][0] <= t:
            _, jid, take, _ = heapq.heappop(events)
            for nd, k in take: free[nd] += k
        while i < len(J) and J[i][0] <= t:
            queue.append((i, *J[i])); i += 1
        if policy == 'A':
            # pods scheduled one at a time, round-robin across waiting jobs (no gang semantics)
            changed = True
            while changed and free.sum() > 0:
                changed = False
                for q in list(queue):
                    jid, at, sz, d = q
                    have = held.setdefault(jid, [])
                    if sum(k for _, k in have) < sz:
                        nd = int(np.argmax(free))
                        if free[nd] > 0: free[nd] -= 1; have.append((nd, 1)); changed = True
                    if sum(k for _, k in have) == sz:
                        queue.remove(q); start(jid, at, sz, d, held.pop(jid), t)
            if not events and queue and free.sum() == 0: deadlock = True; break
        else:
            for q in list(queue):
                jid, at, sz, d = q
                take = alloc(sz, policy == 'C')
                if not take: break                              # FIFO: the head of the queue blocks the rest
                for nd, k in take: free[nd] -= k
                queue.remove(q); start(jid, at, sz, d, take, t)
    T = NODES * GPN * max(lastt, 1e-9)
    return dict(completed=len(waits), deadlock=deadlock, stuck_jobs=len(queue),
                mean_wait=float(np.mean(waits)) if waits else None, mean_jct=float(np.mean(jct)) if jct else None,
                busy=busy_area / T, idle_held=idle_held_area / T,
                mean_racks_16plus=float(np.mean(spans)) if spans else None)
J = jobs(1)
sim = {}
for p in ('A', 'B', 'C'):
    t0 = time.time(); sim[p] = simulate(p, J); sim[p]['seconds'] = round(time.time() - t0, 2)
# sensitivity: the same jobs with no cross-rack slowdown
SLOW = 0.0
no_slow = {p: simulate(p, J) for p in ('B', 'C')}
SLOW = 0.10
OUT['gang'] = dict(nodes=NODES, gpus_per_node=GPN, nodes_per_rack=RACK, jobs=len(J), load=0.9, slowdown_per_extra_rack=SLOW, policies=sim, no_slowdown=no_slow)
json.dump(OUT, open(f'{HERE}/demo42_out.json', 'w'), indent=1)
print(json.dumps(OUT, indent=1))
