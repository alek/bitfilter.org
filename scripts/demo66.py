# Demonstrations for article 5.06 (AI accelerators, quantitatively): python3 scripts/demo66.py
# Runs in a few seconds with numpy. Writes scripts/demo66_out.json.
#  1. A spec table from vendor documentation and papers, with derived ratios (ridge point, FLOPS per watt,
#     bytes per FLOP, the US export-control 'total processing performance' and 'performance density').
#  2. Roofline curves and a decode model: tokens per second per chip for a 70B dense model in 8-bit,
#     with the KV cache read every step.
#  3. A cycle-level output-stationary systolic array (numpy), checked against A @ B, and an analytic
#     weight-stationary utilization model for array sizes 32, 128 and 256 over LLM-shaped matrices.
#  4. Amdahl's law for matrix units fed by slower vector units.
#  5. Energy per operation (Horowitz, ISSCC 2014, 45 nm) and a TCO split between capital and energy.
#  6. Energy efficiency of the top systems in the November 2026 TOP500 list.
import json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = {}

# ---------------------------------------------------------------------------------------------------
# 1. Specifications (dense, per chip; TFLOPS; GB; TB/s; W). None = not published in the cited source.
# Sources are the vendor pages and papers linked in gen66_refs.py; 'announced' marks claims about parts
# not independently measured. bf16: dense BF16/FP16 matrix; f8: dense 8-bit (FP8, MXFP8 or INT8, as
# marked); f4: dense 4-bit; link: scale-up bandwidth per chip (GB/s, bidirectional where stated).
S = [
 dict(name='TPU v1', org='Google', year=2015, node='28 nm', bf16=None, f8=92, f8k='INT8', f4=None, mem=8, bw=0.034, w=75, die=331, link=None, kind='systolic'),
 dict(name='A100 SXM', org='NVIDIA', year=2020, node='7 nm', bf16=312, f8=624, f8k='INT8', f4=None, mem=80, bw=2.0, w=400, die=826, link=600, kind='GPU'),
 dict(name='H100 SXM', org='NVIDIA', year=2022, node='4N', bf16=989, f8=1979, f8k='FP8', f4=None, mem=80, bw=3.35, w=700, die=814, link=900, kind='GPU'),
 dict(name='H200', org='NVIDIA', year=2024, node='4N', bf16=989, f8=1979, f8k='FP8', f4=None, mem=141, bw=4.8, w=700, die=814, link=900, kind='GPU'),
 dict(name='B200 (GB200)', org='NVIDIA', year=2024, node='4NP', bf16=2500, f8=5000, f8k='FP8', f4=10000, mem=186, bw=8.0, w=1200, die=None, link=1800, kind='GPU'),
 dict(name='B300 (GB300)', org='NVIDIA', year=2025, node='4NP', bf16=2500, f8=None, f8k='FP8', f4=15000, mem=288, bw=8.0, w=1400, die=None, link=1800, kind='GPU'),
 dict(name='MI300X', org='AMD', year=2023, node='5/6 nm', bf16=1307, f8=2615, f8k='FP8', f4=None, mem=192, bw=5.3, w=750, die=None, link=None, kind='GPU'),
 dict(name='MI355X', org='AMD', year=2025, node='3/6 nm', bf16=2500, f8=5000, f8k='MXFP8', f4=10100, mem=288, bw=8.0, w=1400, die=None, link=None, kind='GPU'),
 dict(name='Gaudi 3', org='Intel', year=2024, node='5 nm', bf16=1678, f8=1678, f8k='FP8', f4=None, mem=128, bw=3.7, w=900, die=None, link=1200, kind='matrix+VLIW'),
 dict(name='TPU v5p', org='Google', year=2023, node=None, bf16=459, f8=459, f8k='FP8', f4=None, mem=95, bw=2.765, w=None, die=None, link=1200, kind='systolic'),
 dict(name='TPU v6e (Trillium)', org='Google', year=2024, node=None, bf16=918, f8=1836, f8k='INT8', f4=None, mem=32, bw=1.638, w=None, die=None, link=800, kind='systolic'),
 dict(name='TPU7x (Ironwood)', org='Google', year=2025, node=None, bf16=2307, f8=4614, f8k='FP8', f4=None, mem=192, bw=7.38, w=None, die=None, link=1200, kind='systolic'),
 dict(name='Trainium2', org='AWS', year=2024, node=None, bf16=667, f8=1299, f8k='FP8', f4=None, mem=96, bw=2.9, w=None, die=None, link=1280, kind='systolic'),
 dict(name='Trainium3', org='AWS', year=2025, node=None, bf16=671, f8=2517, f8k='FP8', f4=2517, mem=144, bw=4.9, w=None, die=None, link=2560, kind='systolic'),
 dict(name='MTIA v2', org='Meta', year=2024, node='5 nm', bf16=177, f8=354, f8k='INT8', f4=None, mem=128, bw=0.2048, w=90, die=421, link=None, kind='PE grid'),
 dict(name='Maia 200 (claimed)', org='Microsoft', year=2026, node='3 nm', bf16=None, f8=5000, f8k='FP8', f4=10000, mem=216, bw=7.0, w=750, die=None, link=None, kind='announced'),
 dict(name='RNGD', org='FuriosaAI', year=2024, node='5 nm', bf16=None, f8=512, f8k='FP8', f4=None, mem=48, bw=1.5, w=180, die=None, link=None, kind='tensor contraction'),
 dict(name='Ascend 950DT (announced)', org='Huawei', year=2026, node=None, bf16=None, f8=1000, f8k='FP8', f4=2000, mem=144, bw=4.0, w=None, die=None, link=2000, kind='announced'),
]
for s in S:
    best8 = s['f8'] or s['bf16']
    s['ridge_bf16'] = round(s['bf16'] * 1e12 / (s['bw'] * 1e12)) if s['bf16'] else None       # FLOP per byte
    s['ridge_8'] = round(s['f8'] * 1e12 / (s['bw'] * 1e12)) if s['f8'] else None
    s['tf_per_w_8'] = round(s['f8'] / s['w'], 2) if s['f8'] and s['w'] else None
    s['gb_per_pf_8'] = round(s['mem'] / (s['f8'] / 1000), 1) if s['f8'] else None
    s['gbs_per_w'] = round(s['bw'] * 1000 / s['w'], 2) if s['w'] else None
    # 3A090 'total processing performance' (our arithmetic, dense): max over formats of TOPS x bit length.
    cand = [x for x in ((s['bf16'] or 0) * 16, (s['f8'] or 0) * 8, (s['f4'] or 0) * 4)]
    s['tpp'] = round(max(cand))
    s['density'] = round(s['tpp'] / s['die'], 2) if s['die'] else None
OUT['specs'] = S

# ---------------------------------------------------------------------------------------------------
# 2. Roofline and a decode model.
ROOF = ['H100 SXM', 'MI355X', 'B300 (GB300)', 'TPU7x (Ironwood)', 'Trainium3', 'Gaudi 3', 'MTIA v2', 'RNGD']
xs = np.logspace(-1, 4, 200)
roof = {}
for s in S:
    if s['name'] in ROOF:
        peak = s['f8'] or s['bf16']
        roof[s['name']] = dict(peak=peak, bw=s['bw'], y=[float(min(peak, s['bw'] * x)) for x in xs])
OUT['roof'] = dict(x=[float(x) for x in xs], chips=roof)

# 70B dense decoder, 8-bit weights (70e9 bytes), grouped-query attention like Llama-style 70B models:
# 80 layers, 8 KV heads of dimension 128, K and V, 1 byte each = 163,840 bytes of KV per token of context.
P = 70e9; Wb = 70e9; KV = 80 * 8 * 128 * 2 * 1; CTX = 4096
def tok_per_s(peak_tf, bw_tbs, b, ctx=CTX):
    t_mem = (Wb + b * ctx * KV) / (bw_tbs * 1e12)
    t_cmp = 2 * P * b / (peak_tf * 1e12)
    return b / max(t_mem, t_cmp), ('memory' if t_mem >= t_cmp else 'compute')
batches = [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024]
dec = {}
for s in S:
    if s['name'] in ROOF:
        peak = s['f8'] or s['bf16']
        r = [tok_per_s(peak, s['bw'], b) for b in batches]
        dec[s['name']] = dict(tps=[round(x[0], 1) for x in r], bound=[x[1] for x in r],
                              asymptote=round(s['bw'] * 1e12 / (CTX * KV), 1),
                              b1=round(r[0][0], 1), tps_per_w_b64=(round(r[6][0] / s['w'], 3) if s['w'] else None))
OUT['decode'] = dict(batches=batches, ctx=CTX, kv_bytes_per_token=KV, chips=dec,
                     note='per chip, perfect sharding, 8-bit weights, KV cache read once per step, no overheads')

# ---------------------------------------------------------------------------------------------------
# 3a. Cycle-level output-stationary systolic array: PE(i,j) accumulates C[i,j]; A enters from the left
# skewed by row, B from the top skewed by column; each cycle every PE multiplies the operands it holds,
# adds into its accumulator and passes A right and B down.
def systolic_os(A, B):
    n, k = A.shape; k2, m = B.shape; assert k == k2
    a_reg = np.zeros((n, m)); b_reg = np.zeros((n, m)); acc = np.zeros((n, m)); cyc = 0; macs = 0
    total = k + n + m - 2
    for t in range(total):
        a_reg[:, 1:] = a_reg[:, :-1].copy(); b_reg[1:, :] = b_reg[:-1, :].copy()
        for i in range(n):                       # feed row i of A with skew i
            kk = t - i; a_reg[i, 0] = A[i, kk] if 0 <= kk < k else 0
        for j in range(m):                       # feed column j of B with skew j
            kk = t - j; b_reg[0, j] = B[kk, j] if 0 <= kk < k else 0
        prod = a_reg * b_reg; acc += prod; macs += int(np.count_nonzero(prod)); cyc += 1
    return acc, cyc
rng = np.random.default_rng(66)
A = rng.integers(-8, 8, (16, 16)); B = rng.integers(-8, 8, (16, 16))
C, cyc = systolic_os(A.astype(float), B.astype(float))
ref = np.einsum('ik,kj->ij', A, B)
OUT['systolic_check'] = dict(n=16, correct=bool(np.array_equal(C.astype(np.int64), ref)), cycles=cyc, ideal=16,
                             utilization=round(16 ** 3 / (16 * 16 * cyc), 3))

# 3b. Weight-stationary utilization, analytic: an S x S array holds an S x S tile of weights; M rows of
# activations stream through. Cycles per tile = M + 2S - 2 (fill and drain) + S (weight load, hidden if
# double-buffered). Utilization = useful MACs / (S^2 x cycles).
def ws_util(M, K, N, S, dbuf=True):
    tiles = math.ceil(K / S) * math.ceil(N / S)
    cyc = tiles * (M + 2 * S - 2 + (0 if dbuf else S))
    return M * K * N / (S * S * cyc)
shapes = [('decode, batch 1', 1, 8192, 8192), ('decode, batch 16', 16, 8192, 8192), ('decode, batch 128', 128, 8192, 8192),
          ('prefill, 4,096 tokens', 4096, 8192, 8192), ('attention head, 4,096 x 128', 4096, 128, 4096), ('small K, 64', 4096, 64, 4096)]
OUT['ws_util'] = [dict(shape=n, M=M, K=K, N=N, **{f'S{s}': round(ws_util(M, K, N, s), 3) for s in (32, 128, 256)}) for n, M, K, N in shapes]
Ms = [int(x) for x in np.unique(np.logspace(0, 4, 60).astype(int))]
OUT['ws_curve'] = dict(M=Ms, **{f'S{s}': [round(ws_util(m, 8192, 8192, s), 4) for m in Ms] for s in (32, 128, 256)})

# ---------------------------------------------------------------------------------------------------
# 4. Amdahl for matrix units fed by vector units: a fraction f of the FLOPs must run on vector units
# that are r times slower. Effective fraction of matrix peak = 1 / ((1 - f) + f r).
ratios = {'MTIA v2 (177 / 5.53)': 177 / 5.53, 'Gaudi 2 (432 / 11)': 432 / 11, 'Gaudi 3 (1,678 / 28.7)': 1678 / 28.7, 'MI355X (2,500 / 157.3)': 2500 / 157.3}
fs = [0.001, 0.005, 0.01, 0.02, 0.05]
OUT['amdahl'] = {k: dict(ratio=round(r, 1), eff=[round(1 / ((1 - f) + f * r), 3) for f in fs]) for k, r in ratios.items()}
OUT['amdahl_f'] = fs

# ---------------------------------------------------------------------------------------------------
# 5. Energy per operation, 45 nm (Horowitz 2014), pJ; and a TCO split.
E = {'8-bit add': 0.03, '32-bit add': 0.1, '8-bit multiply': 0.2, '32-bit multiply': 3.1, '16-bit FP multiply': 1.1,
     '32-bit FP multiply': 3.7, '64-bit read, 8 KB SRAM': 10, '64-bit read, 1 MB SRAM': 100, '64-bit read, DRAM': (1300 + 2600) / 2}
mac8 = E['8-bit add'] + E['8-bit multiply']
OUT['energy'] = dict(pj=E, mac8=mac8, dram_byte=round(E['64-bit read, DRAM'] / 8, 1),
                     dram_byte_over_mac8=round(E['64-bit read, DRAM'] / 8 / mac8))
# TCO: capital per kW of IT load C (USD), five years, electricity p (USD/kWh), PUE u.
def energy_share(C, p, u, years=5): e = u * 8760 * years * p; return e / (e + C)
caps = [10000, 20000, 30000, 40000, 50000]; prices = [0.04, 0.08, 0.12, 0.16]
OUT['tco'] = dict(capex_per_kw=caps, prices=prices, pue=1.2, years=5,
                  share=[[round(energy_share(c, p, 1.2), 3) for c in caps] for p in prices],
                  energy_5y_per_kw={str(p): round(1.2 * 8760 * 5 * p) for p in prices})

# ---------------------------------------------------------------------------------------------------
# 6. TOP500, November 2026 (Rmax and power as listed): GFLOPS per watt and Rmax / Rpeak.
T = [('LineShine (CPU only, China)', 2198.40, 2735.82, 42220), ('El Capitan (MI300A)', 1809.00, 2821.10, 29685),
     ('Frontier (MI250X)', 1353.00, 2055.72, 24607), ('Aurora (Ponte Vecchio)', 1012.00, 1980.01, 38698),
     ('JUPITER Booster (GH200)', 1000.00, 1226.28, 15794)]
OUT['top500'] = [dict(name=n, rmax=r, rpeak=p, kw=k, gflops_w=round(r * 1e6 / (k * 1e3), 1), eff=round(r / p, 3)) for n, r, p, k in T]

json.dump(OUT, open(f'{HERE}/demo66_out.json', 'w'), indent=1)
print('systolic check', OUT['systolic_check'])
for s in S: print(f"{s['name']:26s} ridge8 {s['ridge_8']}  tf/w {s['tf_per_w_8']}  gb/pf {s['gb_per_pf_8']}  tpp {s['tpp']}  dens {s['density']}")
for k, v in dec.items(): print(f'{k:22s} b1 {v["b1"]:8.1f}  b64 {v["tps"][6]:8.1f} b1024 {v["tps"][-1]:8.1f} asym {v["asymptote"]:7.1f} {v["bound"][6]}')
for r in OUT['ws_util']: print(r)
print(OUT['amdahl']); print(OUT['energy']); print(OUT['tco']); print(OUT['top500'])
