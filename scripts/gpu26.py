# Experiments for article 1.10 (GPU computing): numerics and scheduling, emulated in NumPy.
#   A. Low-precision formats: FP8 (per tensor), MXFP8, MXFP4, NVFP4, INT4 (block absmax) on three kinds of data;
#      quantisation error, matrix-multiply error, and the effect of a random Hadamard rotation.
#   B. Wave quantisation: share of a GPU's SMs busy when a GEMM's output tiles are spread over 132 (H100) or 148 (B200) SMs.
#   C. Floating-point order: one dot product summed in different split-K orders, as different kernels or batch sizes do.
# Writes scripts/gpu_data.json. Takes a few minutes.
import json, os, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
t0 = time.time(); rng = np.random.default_rng(26)

# ---------- A. formats ----------
def minifloat(x, ebits, mbits, maxval):
    """Round to the nearest value of a sign-magnitude float with ebits/mbits (IEEE-style bias, subnormals), saturating at maxval."""
    bias = 2 ** (ebits - 1) - 1
    emin = 1 - bias
    a = np.abs(x)
    e = np.floor(np.log2(np.maximum(a, 1e-38)))
    e = np.maximum(e, emin)
    step = 2.0 ** (e - mbits)
    q = np.round(a / step) * step  # numpy rounds half to even
    return np.sign(x) * np.minimum(q, maxval)
E4M3 = lambda x: minifloat(x, 4, 3, 448.0)
E2M1 = lambda x: minifloat(x, 2, 1, 6.0)
def blocks(x, b):  # last axis into blocks of b
    return x.reshape(*x.shape[:-1], x.shape[-1] // b, b)
def fp8_tensor(x):
    s = np.abs(x).max() / 448.0
    return E4M3(x / s) * s
def mx(x, elem, emax_elem, b=32):
    xb = blocks(x, b); amax = np.abs(xb).max(-1, keepdims=True)
    scale = 2.0 ** (np.floor(np.log2(np.maximum(amax, 1e-38))) - emax_elem)  # E8M0 shared scale, OCP MX v1.0
    return (elem(xb / scale) * scale).reshape(x.shape)
MXFP8 = lambda x: mx(x, E4M3, 8)
MXFP4 = lambda x: mx(x, E2M1, 2)
def NVFP4(x, b=16):
    g = np.abs(x).max() / (6.0 * 448.0)  # per-tensor FP32 scale so block scales fit E4M3
    xb = blocks(x, b) / g; amax = np.abs(xb).max(-1, keepdims=True)
    s = E4M3(amax / 6.0); s = np.where(s == 0, 1.0, s)
    return (E2M1(xb / s) * s * g).reshape(x.shape)
def INT4(x, b=32):
    xb = blocks(x, b); s = np.abs(xb).max(-1, keepdims=True) / 7.0; s = np.where(s == 0, 1.0, s)
    return (np.clip(np.round(xb / s), -8, 7) * s).reshape(x.shape)
FORMATS = {'FP8 (tensor)': fp8_tensor, 'MXFP8': MXFP8, 'MXFP4': MXFP4, 'NVFP4': NVFP4, 'INT4 (block 32)': INT4}
BITS = {'FP8 (tensor)': 8, 'MXFP8': 8.25, 'MXFP4': 4.25, 'NVFP4': 4.5, 'INT4 (block 32)': 4.5}

def sqnr(x, q): return 10 * np.log10((x ** 2).sum() / ((x - q) ** 2).sum())
M, K, N = 512, 4096, 1024
def data(kind, shape):
    if kind == 'gaussian': return rng.standard_normal(shape)
    if kind == 'heavy-tailed': return rng.standard_t(3, shape)
    x = rng.standard_normal(shape)  # activations with outlier channels: 0.5% of columns x 40
    cols = rng.choice(shape[-1], max(1, shape[-1] // 200), replace=False); x[..., cols] *= 40; return x
def hadamard(n):
    H = np.array([[1.0]])
    while H.shape[0] < n: H = np.block([[H, H], [H, -H]])
    return H / np.sqrt(n)
def rotate(x, Hd):  # blockwise random Hadamard along last axis
    b = Hd.shape[0]; return (blocks(x, b) @ Hd).reshape(x.shape)

Ares = []
W = rng.standard_normal((K, N)) * 0.02
Ref = None
for kind in ['gaussian', 'heavy-tailed', 'outlier channels']:
    X = data(kind, (M, K)); ref = X @ W
    D = np.diag(rng.choice([-1.0, 1.0], 128)); Hd = D @ hadamard(128)
    Xr, Wr = rotate(X, Hd), rotate(W.T, Hd).T  # (X Hd)(Hd^T W) = X W
    for name, f in FORMATS.items():
        Xq = f(X); Wq = f(W.T).T  # weights blocked along K, like activations
        err = np.linalg.norm(Xq @ Wq - ref) / np.linalg.norm(ref)
        Xrq = f(Xr); Wrq = f(Wr.T).T
        err_r = np.linalg.norm(Xrq @ Wrq - ref) / np.linalg.norm(ref)
        Ares.append({'data': kind, 'format': name, 'bits': BITS[name], 'sqnr_db': float(sqnr(X, Xq)), 'gemm_rel_err': float(err),
                     'sqnr_db_rotated': float(sqnr(Xr, Xrq)), 'gemm_rel_err_rotated': float(err_r)})
        print(Ares[-1])
print('A done', round(time.time() - t0))

# ---------- B. wave quantisation ----------
Bres = []
for sms, gpu in [(132, 'H100 SXM'), (148, 'B200')]:
    for n in range(1024, 16385, 128):
        tiles = -(-n // 128) * -(-n // 256)
        waves = -(-tiles // sms)
        Bres.append({'gpu': gpu, 'sms': sms, 'n': n, 'tiles': tiles, 'waves': waves, 'busy': tiles / (waves * sms)})
for gpu in ['H100 SXM', 'B200']:
    r = [x for x in Bres if x['gpu'] == gpu]
    print(gpu, 'mean busy', np.mean([x['busy'] for x in r]), 'min', min(x['busy'] for x in r))
print('B done', round(time.time() - t0))

# ---------- C. summation order ----------
Kd = 8192; trials = 2000
a = rng.standard_normal((trials, Kd)).astype(np.float32); b = (rng.standard_normal((trials, Kd)) * 0.02).astype(np.float32)
exact = np.einsum('ij,ij->i', a.astype(np.float64), b.astype(np.float64))
prod = a * b
def splitk(p, s):  # s partial sums of contiguous chunks (each summed sequentially), then summed in order
    parts = np.zeros((p.shape[0], s), np.float32)
    for j, ch in enumerate(np.split(p, s, axis=1)):
        acc = np.zeros(p.shape[0], np.float32)
        for c in range(0, ch.shape[1], 1):
            acc = (acc + ch[:, c]).astype(np.float32)
        parts[:, j] = acc
    tot = np.zeros(p.shape[0], np.float32)
    for j in range(s): tot = (tot + parts[:, j]).astype(np.float32)
    return tot
Cres = []
results = {}
for s in [1, 2, 4, 8, 16, 32, 64, 128, 256]:
    r = splitk(prod, s); results[s] = r
    Cres.append({'splits': s, 'mean_abs_err_vs_exact': float(np.mean(np.abs(r - exact))), 'max_rel_err': float(np.max(np.abs(r - exact) / np.abs(exact)))})
    print(Cres[-1])
allr = np.stack([results[s] for s in results])
distinct = [len(set(allr[:, i].tolist())) for i in range(trials)]
summary = {'trials': trials, 'orders': len(results), 'mean_distinct': float(np.mean(distinct)), 'share_all_equal': float(np.mean(np.array(distinct) == 1)),
           'share_differ_from_1split': float(np.mean(np.any(allr != allr[0], axis=0)))}
print(summary)
json.dump({'A': Ares, 'B': Bres, 'C': {'by_splits': Cres, **summary}, 'seconds': time.time() - t0}, open(f'{HERE}/gpu_data.json', 'w'), indent=1)
print('done', round(time.time() - t0))
