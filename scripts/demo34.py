# Demonstrations for article 2.10 (RDMA, kernels and KV caches in GPU clouds).
# python3 scripts/demo34.py  -> scripts/demo34_out.json. Pure numpy, runs in well under a minute.
# Every hardware number below is an assumption stated in the code, not a measurement.
import json, math, os, time, hashlib
import numpy as np, warnings
warnings.filterwarnings('ignore')   # numpy+Accelerate on Apple silicon emits spurious matmul warnings
OUT = {}
T0 = time.time()

# ---------------------------------------------------------------- 1. KV cache bytes per token
# Configs from the published model cards (config.json): layers, KV heads, head dim; MLA stores
# a 512-dim latent plus a 64-dim RoPE key per layer instead of per-head K and V.
models = {
    'Llama 3.1 8B':  dict(L=32, kvh=8, hd=128, P=8.0e9),
    'Llama 3.1 70B': dict(L=80, kvh=8, hd=128, P=70.6e9),
    'Llama 3.1 405B': dict(L=126, kvh=8, hd=128, P=405e9),
    'DeepSeek-V3 (MLA)': dict(L=61, mla=512 + 64, P=37e9),   # P = active parameters per token
}
kv = {}
for n, m in models.items():
    b = m['L'] * m['mla'] * 2 if 'mla' in m else 2 * m['L'] * m['kvh'] * m['hd'] * 2   # bf16
    kv[n] = b
OUT['kv'] = {n: dict(bytes=b, per_128k_gib=b * 131072 / 2**30, users_32k_tib=b * 32768 * 1000 / 2**40) for n, b in kv.items()}
# Same 70B model without grouped-query attention (64 KV heads) for comparison
OUT['kv_mha_70b'] = 2 * 80 * 64 * 128 * 2

# ---------------------------------------------------------------- 2. fetch versus recompute
# Recompute: prefill FLOPs = 2*P per token (+ causal attention 2*L*N*d_attn per token on average).
# Effective FLOP/s = 40% of dense BF16 peak (989 TFLOP/s per H100), times GPUs.
def recompute_s(m, N, gpus, d_attn):
    F = 0.4 * 989e12 * gpus
    return (2 * m['P'] * N + 2 * m['L'] * d_attn * N * N) / F
tiers = [('HBM, same GPU', 3350e9), ('NVLink peer', 450e9), ('8 x 400G RDMA', 400e9), ('1 x 400G RDMA', 50e9),
         ('Host DRAM, PCIe 5', 50e9), ('Local NVMe x4', 25e9), ('Object store', 1.25e9)]
cases = [('Llama 3.1 70B', 8, 64 * 128), ('Llama 3.1 8B', 1, 32 * 128), ('DeepSeek-V3 (MLA)', 8, 128 * 192)]
fr = {}
for name, g, da in cases:
    m = models[name]; rows = []
    for N in (1024, 8192, 32768, 131072):
        rc = recompute_s(m, N, g, da)
        rows.append(dict(N=N, recompute_ms=rc * 1e3, fetch_ms={t: kv[name] * N / bw * 1e3 for t, bw in tiers}))
    per_tok = 2 * m['P'] / (0.4 * 989e12 * g)
    fr[name] = dict(gpus=g, breakeven_gbs=kv[name] / per_tok / 1e9, rows=rows)
OUT['fetch'] = dict(tiers=tiers, cases=fr)

# ---------------------------------------------------------------- 3. paged versus contiguous KV
rng = np.random.default_rng(7)
R = 4000
prompt = np.clip(rng.lognormal(6.2, 1.0, R), 16, 3000).astype(int)
out = np.clip(rng.lognormal(5.0, 1.1, R), 1, 4096 - 3000).astype(int)
MAXTOK = 4096
used = prompt + out
contig = np.full(R, MAXTOK)                                   # reserve the max sequence length
contig_out = prompt + (MAXTOK - 3000)                          # reserve prompt + max new tokens
paged = {B: (np.ceil(used / B) * B) for B in (16, 128)}
OUT['paging'] = dict(
    mean_used=float(used.mean()),
    util_max=float(used.sum() / contig.sum()), util_prompt_plus_max=float(used.sum() / contig_out.sum()),
    util_paged16=float(used.sum() / paged[16].sum()), util_paged128=float(used.sum() / paged[128].sum()),
    # concurrent sequences in a 40 GiB KV budget of the 8B model (128 KiB per token)
    conc={k: int(40 * 2**30 / (v * kv['Llama 3.1 8B'])) for k, v in
          dict(max_len=MAXTOK, prompt_plus_max=float(contig_out.mean()), paged16=float(paged[16].mean())).items()})

# ---------------------------------------------------------------- 4. prefix cache with block hashes
# Workload: 12 applications, each with a fixed system prompt; users hold multi-turn chats;
# agents loop tool calls (each turn appends tool output). Tokens are integers.
B = 16
def blocks(seq):
    # vLLM-style chained hash: a block's key covers every token before it
    keys, h = [], b''
    for i in range(0, len(seq) - len(seq) % B, B):
        h = hashlib.blake2b(h + np.asarray(seq[i:i + B], dtype=np.int32).tobytes(), digest_size=8).digest(); keys.append(h)
    return keys
def workload(seed, n_req=3000):
    r = np.random.default_rng(seed)
    sys_p = [list(r.integers(0, 50000, int(r.integers(800, 3000)))) for _ in range(12)]
    convs, reqs = [], []
    for _ in range(n_req):
        if convs and r.random() < 0.7:
            c = convs[int(r.integers(len(convs)))]
            c['hist'] += list(r.integers(0, 50000, int(r.integers(20, 400 if c['agent'] else 120))))
        else:
            app = int(r.integers(12)); c = dict(app=app, agent=r.random() < 0.4, hist=list(r.integers(0, 50000, int(r.integers(30, 300)))))
            convs.append(c)
        reqs.append(sys_p[c['app']] + c['hist'])
        c['hist'] += list(r.integers(0, 50000, int(r.integers(50, 400))))   # model's reply joins the history
    return reqs
reqs = workload(11)
total = sum(len(q) for q in reqs)
def lru_prefix(reqs, cap_blocks):
    from collections import OrderedDict
    cache, hit = OrderedDict(), 0
    for q in reqs:
        ks = blocks(q); n = 0
        for k in ks:
            if k in cache: n += 1; cache.move_to_end(k)
            else: break
        hit += n * B
        for k in ks[n:]:
            cache[k] = 1
            if len(cache) > cap_blocks: cache.popitem(last=False)
    return hit / total
curve = []
for cap_tok in (16e3, 64e3, 256e3, 1e6, 4e6, 16e6):
    curve.append([cap_tok, lru_prefix(reqs, int(cap_tok // B))])
# whole-prompt exact-match cache (a classic result cache) almost never hits on chats
seen, exact = set(), 0
for q in reqs:
    k = hashlib.blake2b(np.asarray(q, dtype=np.int32).tobytes(), digest_size=8).hexdigest()
    exact += len(q) if k in seen else 0; seen.add(k)
# one changed token at position 100 of a 4,000-token prompt invalidates every later block
s = list(rng.integers(0, 50000, 4000)); s2 = list(s); s2[100] += 1
same = sum(1 for x, y in zip(blocks(s), blocks(s2)) if x == y)
OUT['prefix'] = dict(total_tokens=total, requests=len(reqs), curve=curve, exact=exact / total,
                     invalidate=dict(blocks=len(blocks(s)), still_valid=same))

# ---------------------------------------------------------------- 5. sparse KV reconstruction
# A small random transformer (no positional encoding, causal). Four 96-token document chunks
# are prefilled separately and cached; then a 16-token question follows all four.
# Compare the question's final hidden states with a full prefill when we
#   (a) reuse every cached chunk as is, (b) recompute a fraction r of chunk tokens, chosen
#   by largest KV deviation at layer 1 (CacheBlend's selection rule) or at random.
d, H, Lyr = 64, 4, 6
def weights(sim, qk):
    # sim = correlation between W_q and W_k: 0 gives an arbitrary random network; 0.9 makes
    # tokens attend to similar tokens, as trained models mostly do within a topic.
    global Wq, Wk, Wv, Wo, W1, W2
    W = np.random.default_rng(3)
    Wq = W.normal(0, qk / math.sqrt(d), (Lyr, d, d))
    Wk = sim * Wq + math.sqrt(1 - sim**2) * W.normal(0, qk / math.sqrt(d), (Lyr, d, d))
    Wv = W.normal(0, 1 / math.sqrt(d), (Lyr, d, d)); Wo = W.normal(0, 1 / math.sqrt(d), (Lyr, d, d))
    W1 = W.normal(0, 1 / math.sqrt(d), (Lyr, d, 4 * d)); W2 = W.normal(0, 1 / math.sqrt(4 * d), (Lyr, 4 * d, d))
def ln(x): return (x - x.mean(-1, keepdims=True)) / (x.std(-1, keepdims=True) + 1e-5)
def attn(q, k, v, qpos, kpos):
    hd = d // H; o = np.zeros_like(q)
    for h in range(H):
        s = q[:, h*hd:(h+1)*hd] @ k[:, h*hd:(h+1)*hd].T / math.sqrt(hd)
        s = np.where(kpos[None, :] <= qpos[:, None], s, -1e9)
        s = np.exp(s - s.max(1, keepdims=True)); s /= s.sum(1, keepdims=True)
        o[:, h*hd:(h+1)*hd] = s @ v[:, h*hd:(h+1)*hd]
    return o
def layer(l, x, K, V, qpos, kpos):
    a = ln(x); o = attn(a @ Wq[l], K, V, qpos, kpos) @ Wo[l]; x = x + o
    return x + np.maximum(ln(x) @ W1[l], 0) @ W2[l]
def kvof(l, x): a = ln(x); return a @ Wk[l], a @ Wv[l]
def full(x):
    n = len(x); pos = np.arange(n); Ks, Vs = [], []
    for l in range(Lyr):
        K, V = kvof(l, x); Ks.append(K); Vs.append(V); x = layer(l, x, K, V, pos, pos)
    return x, Ks, Vs
CH, NC, Q = 96, 4, 16
def tokens(seed, structured, bridge=0.08):
    r = np.random.default_rng(100 + seed)
    if not structured: return r.normal(0, 1, (CH * NC + Q, d))
    # each chunk has a topic; 8% of its tokens ('bridges') are about another chunk's topic
    top = r.normal(0, 1, (NC, d)); xs = []
    for c in range(NC):
        x = 0.6 * r.normal(0, 1, (CH, d)) + top[c]
        for i in r.choice(CH, int(bridge * CH), replace=False):
            x[i] = 0.6 * r.normal(0, 1, d) + top[(c + 1 + r.integers(NC - 1)) % NC]
        xs.append(x)
    xs.append(0.6 * r.normal(0, 1, (Q, d)) + top[r.integers(NC, size=Q)])
    return np.concatenate(xs)
def blend_trial(seed, fracs, toks):
    g = np.random.default_rng(seed)
    ref, _, _ = full(toks)
    # per-chunk cache, each chunk prefilled alone
    cK = [[None] * NC for _ in range(Lyr)]; cV = [[None] * NC for _ in range(Lyr)]
    for c in range(NC):
        _, Ks, Vs = full(toks[c*CH:(c+1)*CH])
        for l in range(Lyr): cK[l][c], cV[l][c] = Ks[l], Vs[l]
    K0 = [np.concatenate(cK[l]) for l in range(Lyr)]; V0 = [np.concatenate(cV[l]) for l in range(Lyr)]
    n = CH * NC; pos = np.arange(n + Q)
    # layer-1 deviation: run layer 0 fully over the chunks (K/V at layer 0 do not depend on context)
    h1 = layer(0, toks[:n], K0[0], V0[0], pos[:n], pos[:n])
    k1, v1 = kvof(1, h1)
    dev = np.linalg.norm(k1 - K0[1], axis=1) + np.linalg.norm(v1 - V0[1], axis=1)
    res = {}
    for mode in ('deviation', 'random'):
        res[mode] = []
        for r in fracs:
            m = int(round(r * n))
            sel = np.sort(np.argsort(-dev)[:m] if mode == 'deviation' else g.permutation(n)[:m])
            # recompute selected tokens layer by layer; others keep cached K/V
            xs = toks[sel]; xq = toks[n:]
            for l in range(Lyr):
                K, V = K0[l].copy(), V0[l].copy()
                if m:
                    ks, vs = kvof(l, xs); K[sel], V[sel] = ks, vs
                kq, vq = kvof(l, xq)
                KK, VV = np.concatenate([K, kq]), np.concatenate([V, vq])
                if m: xs = layer(l, xs, KK, VV, pos[sel], pos)
                xq = layer(l, xq, KK, VV, pos[n:], pos)
            res[mode].append(float(np.linalg.norm(xq - ref[n:]) / np.linalg.norm(ref[n:])))
    return res
fracs = [0, 0.05, 0.10, 0.15, 0.25, 0.5, 1.0]
OUT['blend'] = dict(fracs=fracs)
for label, sim, qk, st in (('random', 0.0, 2.2, False), ('structured', 0.9, 1.6, True)):
    weights(sim, qk)
    trials = [blend_trial(s, fracs, tokens(s, st)) for s in range(6)]
    OUT['blend'][label] = dict(deviation=[float(np.mean([t['deviation'][i] for t in trials])) for i in range(len(fracs))],
                               random=[float(np.mean([t['random'][i] for t in trials])) for i in range(len(fracs))], trials=len(trials))

# ---------------------------------------------------------------- 6. KV quantization, per-token vs per-channel
g = np.random.default_rng(5)
n, hd = 1024, 128
Kc = g.normal(0, 1, (n, hd)); out_ch = g.choice(hd, 6, replace=False); Kc[:, out_ch] *= 12; Kc[:, out_ch] += 8   # outlier channels
Vc = g.normal(0, 1, (n, hd)); qv = g.normal(0, 1, (8, hd))
def quant(x, bits, axis):
    lo, hi = x.min(axis, keepdims=True), x.max(axis, keepdims=True); s = (hi - lo) / (2**bits - 1)
    return np.round((x - lo) / s) * s + lo
def attn_out(K, V):
    s = qv @ K.T / math.sqrt(hd); s = np.exp(s - s.max(1, keepdims=True)); s /= s.sum(1, keepdims=True); return s @ V
ref = attn_out(Kc, Vc); q = {}
for bits in (8, 4, 2):
    for name, ax in (('per-token', 1), ('per-channel', 0)):
        o = attn_out(quant(Kc, bits, ax), quant(Vc, bits, 1))
        q[f'{bits}-bit K {name}'] = float(np.linalg.norm(o - ref) / np.linalg.norm(ref))
OUT['quant'] = q

# ---------------------------------------------------------------- 7. collectives: alpha-beta model
# Ring all-reduce: 2(p-1) steps of n/p bytes. Tree (two binary trees, NCCL-style): ~2 log2 p latency
# terms, ~2n/B bandwidth term. alpha = 5 us per step between nodes, B = 50 GB/s per GPU (400G NIC).
alpha, Bw = 5e-6, 50e9
def ring(n, p): return 2 * (p - 1) * alpha + 2 * (p - 1) / p * n / Bw
def tree(n, p): return 2 * math.log2(p) * alpha + 2 * n / Bw
coll = []
for p in (8, 128, 2048):
    for n in (64e3, 1e6, 64e6, 1e9):
        coll.append(dict(p=p, n=n, ring_ms=ring(n, p) * 1e3, tree_ms=tree(n, p) * 1e3))
OUT['coll'] = dict(alpha_us=alpha * 1e6, B_gbs=Bw / 1e9, rows=coll)

# ---------------------------------------------------------------- 8. incast at one switch port
# 16 senders at line rate to one receiver port; 1 us ticks; port drains 1 unit per tick.
# PFC only: when the queue passes X_OFF the switch pauses all senders upstream (pause time counted).
# ECN + rate control (DCQCN-like): mark above K_MIN; each marked sender halves its rate, then
# recovers additively. Reports mean queue, max queue and fraction of ticks with PAUSE asserted.
def incast(ecn, ticks=20000, S=16, XOFF=400, XON=300, KMIN=60):
    rate = np.ones(S); qd, paused, qs, ptk = 0.0, False, [], 0
    rr = np.random.default_rng(1)
    for t in range(ticks):
        if not paused: qd += rate.sum()
        qd = max(0.0, qd - 1.0)
        if qd > XOFF: paused = True
        elif qd < XON: paused = False
        ptk += paused
        if ecn and t % 10 == 0:
            if qd > KMIN:
                mk = rr.random(S) < min(1, (qd - KMIN) / 200); rate[mk] *= 0.5
            rate = np.minimum(1.0, rate + 0.002)
        qs.append(qd)
    return dict(mean_q=float(np.mean(qs)), max_q=float(np.max(qs)), pause_frac=ptk / ticks, series=[round(float(x), 1) for x in qs[:3000:5]])
OUT['incast'] = dict(pfc_only=incast(False), ecn=incast(True))

OUT['seconds'] = round(time.time() - T0, 1)
json.dump(OUT, open(os.path.join(os.path.dirname(__file__), 'demo34_out.json'), 'w'), indent=1)
print(json.dumps({k: OUT[k] for k in ('kv', 'paging', 'quant', 'seconds')}, indent=1))
print('prefix', OUT['prefix']['curve'], OUT['prefix']['exact'], OUT['prefix']['invalidate'])
for k, v in OUT['fetch']['cases'].items(): print(k, round(v['breakeven_gbs'], 2), v['rows'][1]['recompute_ms'], {t: round(x, 1) for t, x in v['rows'][1]['fetch_ms'].items()})
