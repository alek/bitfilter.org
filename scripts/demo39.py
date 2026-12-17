# Demonstrations for article 3.03 (GPU programming pearls). python3 scripts/demo39.py -> scripts/demo39_out.json
# Part A runs real Metal kernels on this machine's GPU (Apple M4) through torch.mps.compile_shader;
# part B is numpy (numerics, bank-conflict model, roofline). About a minute in total.
import json, os, time, math, platform
import numpy as np, torch, warnings
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = {'machine': platform.machine(), 'torch': torch.__version__}
dev = 'mps'

SRC = r'''
#include <metal_stdlib>
using namespace metal;

kernel void copy_strided(device const float* x [[buffer(0)]], device float* y [[buffer(1)]],
                         constant uint& stride [[buffer(2)]], constant uint& n [[buffer(3)]],
                         uint i [[thread_position_in_grid]]) {
  // thread i reads element (i*stride) mod n (plus a wrap offset), so neighbors read far apart
  uint j = (i * stride) % n + (i * stride) / n;
  y[i] = x[j];
}
kernel void copy4(device const float4* x [[buffer(0)]], device float4* y [[buffer(1)]], uint i [[thread_position_in_grid]]) { y[i] = x[i]; }
kernel void copy1(device const float* x [[buffer(0)]], device float* y [[buffer(1)]], uint i [[thread_position_in_grid]]) { y[i] = x[i]; }

kernel void fused(device const float* x [[buffer(0)]], device float* y [[buffer(1)]], uint i [[thread_position_in_grid]]) {
  float v = x[i] * 1.5f + 0.25f;          // scale and shift
  v = max(v, 0.0f);                       // ReLU
  v = v * v;                              // square
  y[i] = v - 0.5f;                        // shift
}

kernel void reduce_atomic(device const float* x [[buffer(0)]], device atomic_float* out [[buffer(1)]], uint i [[thread_position_in_grid]]) {
  atomic_fetch_add_explicit(out, x[i], memory_order_relaxed);
}
kernel void reduce_tree(device const float* x [[buffer(0)]], device atomic_float* out [[buffer(1)]],
                        uint i [[thread_position_in_grid]], uint l [[thread_position_in_threadgroup]]) {
  threadgroup float buf[256];
  buf[l] = x[i];
  threadgroup_barrier(mem_flags::mem_threadgroup);
  for (uint s = 128; s > 0; s >>= 1) { if (l < s) buf[l] += buf[l + s]; threadgroup_barrier(mem_flags::mem_threadgroup); }
  if (l == 0) atomic_fetch_add_explicit(out, buf[0], memory_order_relaxed);
}
kernel void reduce_simd(device const float* x [[buffer(0)]], device atomic_float* out [[buffer(1)]],
                        constant uint& n [[buffer(2)]], uint i [[thread_position_in_grid]], uint gsize [[threads_per_grid]],
                        uint l [[thread_position_in_threadgroup]], uint sl [[thread_index_in_simdgroup]], uint sg [[simdgroup_index_in_threadgroup]]) {
  float acc = 0.0f;
  for (uint k = i; k < n; k += gsize) acc += x[k];        // grid-stride loop: many elements per thread
  acc = simd_sum(acc);                                     // 32 lanes, no shared memory, no barrier
  threadgroup float part[8];
  if (sl == 0) part[sg] = acc;
  threadgroup_barrier(mem_flags::mem_threadgroup);
  if (sg == 0) { float v = sl < 8 ? part[sl] : 0.0f; v = simd_sum(v); if (sl == 0) atomic_fetch_add_explicit(out, v, memory_order_relaxed); }
}

kernel void mm_naive(device const float* A [[buffer(0)]], device const float* B [[buffer(1)]], device float* C [[buffer(2)]],
                     constant uint& N [[buffer(3)]], uint2 g [[thread_position_in_grid]]) {
  float acc = 0.0f;
  for (uint k = 0; k < N; k++) acc += A[g.y * N + k] * B[k * N + g.x];
  C[g.y * N + g.x] = acc;
}
kernel void mm_tiled(device const float* A [[buffer(0)]], device const float* B [[buffer(1)]], device float* C [[buffer(2)]],
                     constant uint& N [[buffer(3)]], uint2 g [[thread_position_in_grid]], uint2 l [[thread_position_in_threadgroup]]) {
  threadgroup float As[16][16]; threadgroup float Bs[16][16];
  float acc = 0.0f;
  for (uint t = 0; t < N; t += 16) {
    As[l.y][l.x] = A[g.y * N + t + l.x];
    Bs[l.y][l.x] = B[(t + l.y) * N + g.x];
    threadgroup_barrier(mem_flags::mem_threadgroup);
    for (uint k = 0; k < 16; k++) acc += As[l.y][k] * Bs[k][l.x];
    threadgroup_barrier(mem_flags::mem_threadgroup);
  }
  C[g.y * N + g.x] = acc;
}
kernel void mm_simdgroup(device const float* A [[buffer(0)]], device const float* B [[buffer(1)]], device float* C [[buffer(2)]],
                         constant uint& N [[buffer(3)]], uint2 tg [[threadgroup_position_in_grid]]) {
  // one simdgroup (32 threads) computes a 32x32 block of C as 4x4 tiles of 8x8 matrix units
  simdgroup_float8x8 acc[4][4];
  for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) acc[i][j] = simdgroup_float8x8(0.0f);
  uint r0 = tg.y * 32, c0 = tg.x * 32;
  for (uint k = 0; k < N; k += 8) {
    simdgroup_float8x8 a[4], b[4];
    for (int i = 0; i < 4; i++) simdgroup_load(a[i], A + (r0 + i * 8) * N + k, N);
    for (int j = 0; j < 4; j++) simdgroup_load(b[j], B + k * N + c0 + j * 8, N);
    for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) simdgroup_multiply_accumulate(acc[i][j], a[i], b[j], acc[i][j]);
  }
  for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) simdgroup_store(acc[i][j], C + (r0 + i * 8) * N + c0 + j * 8, N);
}

kernel void transpose_naive(device const float* x [[buffer(0)]], device float* y [[buffer(1)]], constant uint& N [[buffer(2)]],
                            uint2 g [[thread_position_in_grid]]) { y[g.x * N + g.y] = x[g.y * N + g.x]; }
kernel void transpose_tiled(device const float* x [[buffer(0)]], device float* y [[buffer(1)]], constant uint& N [[buffer(2)]],
                            uint2 g [[thread_position_in_grid]], uint2 l [[thread_position_in_threadgroup]], uint2 t [[threadgroup_position_in_grid]]) {
  threadgroup float tile[32][33];                          // +1 column of padding
  tile[l.y][l.x] = x[g.y * N + g.x];
  threadgroup_barrier(mem_flags::mem_threadgroup);
  uint ox = t.y * 32 + l.x, oy = t.x * 32 + l.y;
  y[oy * N + ox] = tile[l.x][l.y];
}
kernel void transpose_tiled_nopad(device const float* x [[buffer(0)]], device float* y [[buffer(1)]], constant uint& N [[buffer(2)]],
                            uint2 g [[thread_position_in_grid]], uint2 l [[thread_position_in_threadgroup]], uint2 t [[threadgroup_position_in_grid]]) {
  threadgroup float tile[32][32];
  tile[l.y][l.x] = x[g.y * N + g.x];
  threadgroup_barrier(mem_flags::mem_threadgroup);
  uint ox = t.y * 32 + l.x, oy = t.x * 32 + l.y;
  y[oy * N + ox] = tile[l.x][l.y];
}
kernel void tiny(device float* y [[buffer(0)]], uint i [[thread_position_in_grid]]) { y[i] += 1.0f; }
'''
lib = torch.mps.compile_shader(SRC)
def timeit(f, reps=10):
    # best of reps single runs: the machine may be busy, and the minimum is the least disturbed run
    f(); torch.mps.synchronize(); best = 1e9
    for _ in range(reps):
        t = time.perf_counter(); f(); torch.mps.synchronize(); best = min(best, time.perf_counter() - t)
    return best

# A1. coalescing
n = 1 << 26; x = torch.rand(n, device=dev); y = torch.empty_like(x)
OUT['coalesce'] = {s: 8 * n / timeit(lambda: lib.copy_strided(x, y, s, n, group_size=256)) / 1e9 for s in (1, 2, 4, 8, 16, 32)}
# A2. vector width
OUT['vector'] = dict(float1=8 * n / timeit(lambda: lib.copy1(x, y, group_size=256)) / 1e9,
                     float4=8 * n / timeit(lambda: lib.copy4(x, y, threads=n // 4, group_size=256)) / 1e9,
                     torch_clone=8 * n / timeit(lambda: x.clone()) / 1e9)
# A3. fusion: four elementwise steps as four kernels (eager PyTorch) vs one kernel
def unfused():
    v = x * 1.5 + 0.25          # PyTorch may fuse mul+add into one kernel; count what remains
    v = torch.relu(v); v = v * v; return v - 0.5
t_un = timeit(unfused); t_f = timeit(lambda: lib.fused(x, y))
ref = unfused(); lib.fused(x, y); torch.mps.synchronize()
OUT['fusion'] = dict(unfused_ms=t_un * 1e3, fused_ms=t_f * 1e3, speedup=t_un / t_f, max_err=float((ref - y).abs().max()))
# A4. reductions
xr = torch.rand(1 << 24, device=dev); nr = xr.numel(); res = {}
TRUE = float(xr.cpu().double().sum())
for name, f in (('atomic per element', lambda o: lib.reduce_atomic(xr, o)),
                ('threadgroup tree', lambda o: lib.reduce_tree(xr, o, group_size=256)),
                ('grid-stride + simd_sum', lambda o: lib.reduce_simd(xr, o, nr, threads=256 * 640, group_size=256))):
    o = torch.zeros(1, device=dev)
    t = timeit(lambda: (o.zero_(), f(o)), 5)
    o.zero_(); f(o); torch.mps.synchronize()
    res[name] = dict(ms=t * 1e3, gbs=4 * nr / t / 1e9, rel_err=float(abs(o.item() - TRUE) / TRUE))
res['torch.sum'] = dict(ms=timeit(lambda: xr.sum()) * 1e3); res['torch.sum']['gbs'] = 4 * nr / res['torch.sum']['ms'] * 1e3 / 1e9
OUT['reduce'] = res
# A5. matrix multiply, N = 2048, FP32
N = 2048; A = torch.rand(N, N, device=dev); B = torch.rand(N, N, device=dev); C = torch.empty(N, N, device=dev)
ref = A @ B; mm = {}
for name, f in (('naive', lambda: lib.mm_naive(A, B, C, N, threads=(N, N), group_size=(16, 16))),
                ('threadgroup tiles 16x16', lambda: lib.mm_tiled(A, B, C, N, threads=(N, N), group_size=(16, 16))),
                ('simdgroup 8x8 matrix units', lambda: lib.mm_simdgroup(A, B, C, N, threads=(N // 32 * 32, N // 32), group_size=(32, 1))),
                ('torch (MPS)', lambda: torch.mm(A, B, out=C))):
    t = timeit(f, 5); f(); torch.mps.synchronize()
    mm[name] = dict(ms=t * 1e3, gflops=2 * N ** 3 / t / 1e9, max_rel_err=float(((C - ref).abs().max() / ref.abs().max())))
OUT['matmul'] = dict(N=N, rows=mm)
# A6. transpose
NT = 8192; xt = torch.rand(NT, NT, device=dev); yt = torch.empty_like(xt); tr = {}
for name, f in (('naive', lambda: lib.transpose_naive(xt, yt, NT, threads=(NT, NT), group_size=(32, 32))),
                ('tiled, 32x32 + padding', lambda: lib.transpose_tiled(xt, yt, NT, threads=(NT, NT), group_size=(32, 32))),
                ('tiled, 32x32, no padding', lambda: lib.transpose_tiled_nopad(xt, yt, NT, threads=(NT, NT), group_size=(32, 32)))):
    t = timeit(f, 5); f(); torch.mps.synchronize()
    tr[name] = dict(ms=t * 1e3, gbs=8 * NT * NT / t / 1e9, ok=bool(torch.equal(yt, xt.t())))
OUT['transpose'] = tr
# A7. launch overhead: 2,000 tiny kernels vs one kernel doing the same work
yy = torch.zeros(1024, device=dev)
t_many = timeit(lambda: [lib.tiny(yy) for _ in range(2000)], 5)
OUT['launch'] = dict(per_launch_us=t_many / 2000 * 1e6)

# B1. online softmax: one pass, and merging partial results (as in split-KV decoding)
rng = np.random.default_rng(0)
s = rng.normal(0, 1, 4096) * 30; v = rng.normal(0, 1, (4096, 64))
def safe(s, v): m = s.max(); p = np.exp(s - m); return (p @ v) / p.sum()
def online(s, v):
    m, l, acc = -np.inf, 0.0, np.zeros(v.shape[1])
    for si, vi in zip(s, v):
        mn = max(m, si); c = math.exp(m - mn) if m > -np.inf else 0.0
        l = l * c + math.exp(si - mn); acc = acc * c + math.exp(si - mn) * vi; m = mn
    return acc / l
def partial(s, v): m = s.max(); p = np.exp(s - m); return m, p.sum(), p @ v
def merge(parts):
    M = max(p[0] for p in parts); L = sum(p[1] * math.exp(p[0] - M) for p in parts); acc = sum(p[2] * math.exp(p[0] - M) for p in parts)
    return acc / L
with np.errstate(over='ignore', invalid='ignore'):
    naive = (np.exp(s * 10) @ v) / np.exp(s * 10).sum()
OUT['softmax'] = dict(online_err=float(np.abs(online(s, v) - safe(s, v)).max()),
                      split8_err=float(np.abs(merge([partial(s[i::8], v[i::8]) for i in range(8)]) - safe(s, v)).max()),
                      naive_overflows=bool(not np.isfinite(naive).all()))
# B2. summation in low precision
xs = (rng.random(1_000_000) * 0.25).astype(np.float32)   # sum of 200,000 stays below FP16's maximum, 65,504; true = float(xs.astype(np.float64).sum())
def run16(a, acc_dtype):
    acc = np.zeros(1, acc_dtype)
    a = a.astype(np.float16)
    out = acc_dtype(0)
    for v in a[:200000]: out = acc_dtype(out + acc_dtype(v))
    return float(out)
true200 = float(xs[:200000].astype(np.float16).astype(np.float64).sum())
def kahan16(a):
    s = np.float16(0); c = np.float16(0)
    for v in a[:200000].astype(np.float16):
        y = np.float16(v - c); t = np.float16(s + y); c = np.float16(np.float16(t - s) - y); s = t
    return float(s)
def pairwise16(a):
    a = a[:200000].astype(np.float16)
    while len(a) > 1:
        if len(a) % 2: a = np.append(a, np.float16(0))
        a = (a[0::2] + a[1::2]).astype(np.float16)
    return float(a[0])
OUT['sum'] = dict(n=200000, true=true200, fp16_sequential=run16(xs, np.float16), fp32_accumulate=run16(xs, np.float32),
                  kahan_fp16=kahan16(xs), pairwise_fp16=pairwise16(xs))
# B3. shared-memory bank conflicts (NVIDIA model: 32 banks of 4 bytes; a warp reads one column of a 32x32 float tile)
def conflicts(addr):
    banks = [a % 32 for a in addr]; return max(banks.count(b) for b in set(banks))
col = 5
OUT['banks'] = dict(
    row=conflicts([col * 32 + t for t in range(32)]),
    column=conflicts([t * 32 + col for t in range(32)]),
    column_padded=conflicts([t * 33 + col for t in range(32)]),
    column_xor_swizzle=conflicts([t * 32 + (col ^ t) for t in range(32)]))
# B4. roofline ridge points and Little's law (vendor peak figures)
HW = [('H100 SXM', 989e12, 3.35e12, 0.6e-6), ('B200', 2250e12, 8e12, 0.6e-6), ('MI300X', 1307e12, 5.3e12, 0.7e-6), ('Apple M4 (this machine)', 4.3e12, 120e9, 0.3e-6)]
OUT['roof'] = [dict(name=n, ridge=f / b, inflight_mb=b * lat / 1e6) for n, f, b, lat in HW]
def gemm_ai(bm, bn, bk, bytes_el=2): return 2 * bm * bn * bk / ((bm * bk + bk * bn) * bytes_el)
OUT['tile_ai'] = {f'{m}x{n}': gemm_ai(m, n, 64) for m, n in ((16, 16), (64, 64), (128, 128), (128, 256), (256, 256))}
json.dump(OUT, open(f'{HERE}/demo39_out.json', 'w'), indent=1)
print(json.dumps({k: OUT[k] for k in OUT if k not in ()}, indent=1, default=str)[:6000])
