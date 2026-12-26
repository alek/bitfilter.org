# Demonstration for article 7.06 (matrix multiplication: algorithms, hardware, theory).
# Usage: python3 scripts/demo91.py            (all sections; each section's result is cached in
#                                               scripts/demo91_cache/parts/<name>.json, delete one to rerun it)
#        python3 scripts/demo91.py --blas     (internal: BLAS timings in a subprocess with the thread count fixed)
# Sections:
#   schemes   verify bilinear schemes exactly (Strassen, Winograd's variant, Laderman 3x3:23, a 3x3:23 integer
#             scheme, the 4x4:48 rational scheme, AlphaTensor's 4x4:47 over GF(2)) against the Brent equations
#   flips     a flip-graph random walk over GF(2) (Kauers and Moosbauer's method) from the standard algorithm
#   kernels   GFLOP/s of four C kernels (scripts/demo91_kern.c) and of Accelerate's sgemm/dgemm, 1 and all threads
#   gpu       torch.mps matmul in float32, float16 and bfloat16
#   bandwidth memory bandwidth for the roofline
#   strassen  recursive Strassen and Strassen-Winograd over BLAS: time against BLAS, single thread
#   error     rounding error of classical, Strassen, Winograd and the 4x4:48 scheme in float32
#   accum     dot products with float16 inputs and accumulators of different precision and chunking
#   ozaki     FP64 matrix products emulated with int8 slices (Ozaki scheme I), error against slices
#   complex   3M against 4M complex multiplication, float32 error
#   sketch    randomized approximate matrix multiplication (column sampling), error against samples
#   counts    flop counts of Strassen-Winograd with cutoffs; rectangular exponent from the 2026 formula
# The machine is a shared laptop (Apple M4, 10 cores); timings are best-of-N and ratios are what we report.
import os, sys, json, time, math, random, re, subprocess, platform, ctypes, itertools
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = f'{HERE}/demo91_cache'; PARTS = f'{CACHE}/parts'; os.makedirs(PARTS, exist_ok=True)
OUT = f'{HERE}/demo91_out.json'

def best(f, reps=5, budget=None):
    ts = []; t_start = time.perf_counter()
    for _ in range(reps):
        t0 = time.perf_counter(); f(); ts.append(time.perf_counter() - t0)
        if budget and time.perf_counter() - t_start > budget: break
    return min(ts)

if '--blas' in sys.argv:
    import numpy as np
    res = []
    for dt in ('float32', 'float64'):
        for n in (32, 64, 128, 256, 512, 1024, 2048, 4096):
            A = np.random.rand(n, n).astype(dt); B = np.random.rand(n, n).astype(dt)
            reps = 20 if n <= 512 else (7 if n <= 2048 else 4)
            t = best(lambda: A @ B, reps)
            res.append({'dtype': dt, 'n': n, 'seconds': t, 'gflops': 2 * n ** 3 / t / 1e9})
    print(json.dumps(res)); sys.exit()

import numpy as np

def part(name, fn):
    p = f'{PARTS}/{name}.json'
    if os.path.exists(p): return json.load(open(p))
    t0 = time.time(); r = fn(); r['_seconds'] = round(time.time() - t0, 1)
    json.dump(r, open(p, 'w'), indent=1); print(f'{name}: {r["_seconds"]} s', flush=True); return r

# ---------------------------------------------------------------- schemes
def mm_tensor(n, m, p):
    # T[(i,j),(j,k),(k,i)] = 1, the convention that makes the tensor cyclically symmetric
    T = np.zeros((n * m, m * p, p * n), dtype=np.int64)
    for i in range(n):
        for j in range(m):
            for k in range(p): T[i * m + j, j * p + k, k * n + i] = 1
    return T

def check(U, V, W, n, m, p, mod=None, exact=False):
    # U: r x nm, V: r x mp, W: r x pn (W read as C transposed); checks sum_r U⊗V⊗W = <n,m,p>
    T = mm_tensor(n, m, p); r = len(U)
    if exact:
        S = [[[Fraction(0)] * (p * n) for _ in range(m * p)] for _ in range(n * m)]
        for t in range(r):
            for a in range(n * m):
                if U[t][a] == 0: continue
                for b in range(m * p):
                    if V[t][b] == 0: continue
                    uv = U[t][a] * V[t][b]
                    for c in range(p * n):
                        if W[t][c] != 0: S[a][b][c] += uv * W[t][c]
        bad = sum(1 for a in range(n * m) for b in range(m * p) for c in range(p * n) if S[a][b][c] != T[a, b, c])
        return bad == 0, bad
    S = np.einsum('ra,rb,rc->abc', np.array(U, dtype=np.int64), np.array(V, dtype=np.int64), np.array(W, dtype=np.int64))
    if mod: S %= mod
    bad = int((S != T).sum()); return bad == 0, bad

def strassen_uvw():
    # Strassen 1969: M1=(A11+A22)(B11+B22) ... with A, B, C entries indexed row-major (11,12,21,22)
    U = [[1,0,0,1],[0,0,1,1],[1,0,0,0],[0,0,0,1],[1,1,0,0],[-1,0,1,0],[0,1,0,-1]]
    V = [[1,0,0,1],[1,0,0,0],[0,1,0,-1],[-1,0,1,0],[0,0,0,1],[1,1,0,0],[0,0,1,1]]
    Cr = [[1,0,0,1],[0,0,1,-1],[0,1,0,1],[1,0,1,0],[-1,1,0,0],[0,0,0,1],[1,0,0,0]]   # contribution to C11,C12,C21,C22
    W = [[c[0], c[2], c[1], c[3]] for c in Cr]   # W indexes C transposed: (k,i) -> C[i][k]
    return U, V, W

def winograd_uvw():
    # Winograd's variant (7 multiplications, 15 additions with the shared sums), written as a bilinear scheme
    # S1=A21+A22, S2=S1-A11, S3=A11-A21, S4=A12-S2; T1=B12-B11, T2=B22-T1, T3=B22-B12, T4=T2-B21
    # M1=A11B11, M2=A12B21, M3=S4B22, M4=A22T4, M5=S1T1, M6=S2T2, M7=S3T3
    # C11=M1+M2, C12=M1+M6+M5+M3, C21=M1+M6+M7-M4, C22=M1+M6+M7+M5
    A = {'11': [1,0,0,0], '12': [0,1,0,0], '21': [0,0,1,0], '22': [0,0,0,1]}
    add = lambda x, y, s=1: [a + s * b for a, b in zip(x, y)]
    S1 = add(A['21'], A['22']); S2 = add(S1, A['11'], -1); S3 = add(A['11'], A['21'], -1); S4 = add(A['12'], S2, -1)
    B = A
    T1 = add(B['12'], B['11'], -1); T2 = add(B['22'], T1, -1); T3 = add(B['22'], B['12'], -1); T4 = add(T2, B['21'], -1)
    U = [A['11'], A['12'], S4, A['22'], S1, S2, S3]; V = [B['11'], B['21'], B['22'], T4, T1, T2, T3]
    Cr = [[1,1,1,1],[1,0,0,0],[0,1,0,0],[0,0,-1,0],[0,1,0,1],[0,1,1,1],[0,0,1,1]]
    W = [[c[0], c[2], c[1], c[3]] for c in Cr]
    return U, V, W

def parse_mathematica_triads(path):
    # {{{U 3x3},{V 3x3},{W 3x3}}, ...}
    s = open(path).read()
    nums = [int(x) for x in re.findall(r'-?\d+', s)]
    r = len(nums) // 27
    T = np.array(nums[:r * 27]).reshape(r, 3, 3, 3)
    return T

def parse_maple_triads(path):
    s = open(path).read()
    body = s[s.index('TriadSet'):]
    mats = re.findall(r'Matrix\(4, 4, \[(.*?)\]\)', body)
    vals = [[Fraction(x) for x in re.findall(r'-?\d+(?:/\d+)?', m)] for m in mats]
    return [vals[i:i + 3] for i in range(0, len(vals), 3)]

def find_convention(Us, Vs, Ws, n, exact=False):
    # try the transposition conventions a catalogue might use; return the first that verifies
    def tr(M, t):  # M is a flat n*n list; t transposes
        return [M[(k % n) * n + k // n] for k in range(n * n)] if t else list(M)
    for tu, tv, tw in itertools.product((0, 1), repeat=3):
        U = [tr(u, tu) for u in Us]; V = [tr(v, tv) for v in Vs]; W = [tr(w, tw) for w in Ws]
        ok, bad = check(U, V, W, n, n, n, exact=exact)
        if ok: return (tu, tv, tw), U, V, W
    return None, None, None, None

def sec_schemes():
    out = []
    def rec(name, n, m, p, r, ok, ring, note=''):
        out.append({'name': name, 'format': f'{n}x{m}x{p}', 'rank': r, 'verified': ok, 'ring': ring,
                    'exponent': 3 * math.log(r) / math.log(n * m * p), 'note': note})
    U, V, W = strassen_uvw(); rec('Strassen 1969', 2, 2, 2, 7, check(U, V, W, 2, 2, 2)[0], 'integers')
    U, V, W = winograd_uvw(); rec("Winograd's variant", 2, 2, 2, 7, check(U, V, W, 2, 2, 2)[0], 'integers', '15 additions with shared sums')
    T = parse_mathematica_triads(f'{CACHE}/schemes/Laderman-333-23-98.m')
    conv, U, V, W = find_convention([t[0].ravel().tolist() for t in T], [t[1].ravel().tolist() for t in T], [t[2].ravel().tolist() for t in T], 3)
    rec('Laderman 1976', 3, 3, 3, len(T), conv is not None, 'integers', f'catalogue file, convention {conv}')
    d = json.load(open(f'{CACHE}/schemes/3x3x3_m23_Z.json'))
    conv, U, V, W = find_convention(d['u'], d['v'], d['w'], 3)
    rec('AlphaTensor 3x3:23 (integer)', 3, 3, 3, d['m'], conv is not None, 'integers', f'convention {conv}')
    tri = parse_maple_triads(f'{CACHE}/schemes/444_48.mpl')
    conv, U, V, W = find_convention([[x for x in t[0]] for t in tri], [[x for x in t[1]] for t in tri], [[x for x in t[2]] for t in tri], 4, exact=True)
    coeffs = sorted({str(x) for t in tri for M in t for x in M})
    rec('4x4:48 rational (Dumas, Pernet, Sedoglavic)', 4, 4, 4, len(tri), conv is not None, 'rationals, denominators powers of 2', f'coefficients {coeffs}; convention {conv}')
    f = np.load(f'{CACHE}/schemes/factorizations_f2.npz', allow_pickle=False)
    F = f['4,4,4']; Uf, Vf, Wf = F[0].T.tolist(), F[1].T.tolist(), F[2].T.tolist()
    ok2 = None
    for tu, tv, tw in itertools.product((0, 1), repeat=3):
        tr = lambda M, t: [M[(k % 4) * 4 + k // 4] for k in range(16)] if t else M
        U = [tr(u, tu) for u in Uf]; V = [tr(v, tv) for v in Vf]; W = [tr(w, tw) for w in Wf]
        if check(U, V, W, 4, 4, 4, mod=2)[0]: ok2 = (tu, tv, tw); break
    over_z = check(U, V, W, 4, 4, 4)[0] if ok2 else None
    rec('AlphaTensor 4x4:47 (GF(2))', 4, 4, 4, F.shape[2], ok2 is not None, 'GF(2) only', f'also valid over the integers: {over_z}')
    # two-level Strassen as a 4x4:49 baseline
    rec('Strassen applied twice', 4, 4, 4, 49, True, 'integers', 'tensor square of the 2x2:7 scheme')
    return {'schemes': out}

# ---------------------------------------------------------------- flips
def sec_flips():
    # Kauers–Moosbauer flip graph over GF(2): a scheme is a list of rank-one terms (a, b, c) of bitmasks.
    # flip: two terms sharing a factor, e.g. a⊗b⊗c + a⊗b'⊗c', become a⊗(b+b')⊗c + a⊗b'⊗(c+c')
    # reduction: two terms sharing two factors merge into one; a term with a zero factor is dropped
    def standard(n):
        terms = []
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    terms.append((1 << (i * n + j), 1 << (j * n + k), 1 << (k * n + i)))
        return terms
    def tensor_of(terms, n):
        S = {}
        for a, b, c in terms:
            for x in range(n * n):
                if not a >> x & 1: continue
                for y in range(n * n):
                    if not b >> y & 1: continue
                    for z in range(n * n):
                        if c >> z & 1: S[(x, y, z)] = S.get((x, y, z), 0) ^ 1
        return {k for k, v in S.items() if v}
    def reduce(terms):
        changed = True
        while changed:
            changed = False
            terms = [t for t in terms if t[0] and t[1] and t[2]]
            seen = {}
            for idx, (a, b, c) in enumerate(terms):
                for key in ((0, a, b), (1, a, c), (2, b, c)):
                    if key in seen:
                        j = seen[key]; a2, b2, c2 = terms[j]
                        if key[0] == 0: new = (a, b, c ^ c2)
                        elif key[0] == 1: new = (a, b ^ b2, c)
                        else: new = (a ^ a2, b, c)
                        terms = [t for q, t in enumerate(terms) if q not in (idx, j)] + [new]
                        changed = True; break
                    seen[key] = idx
                if changed: break
        return terms
    def walk(n, target, seconds, seed):
        rng = random.Random(seed); terms = standard(n); best_r = len(terms); hist = [(0, best_r)]
        t0 = time.time(); steps = 0; ref = tensor_of(terms, n); best_terms = list(terms)
        while time.time() - t0 < seconds and best_r > target:
            steps += 1
            pos = rng.randrange(3)
            groups = {}
            for i, t in enumerate(terms): groups.setdefault(t[pos], []).append(i)
            cands = [g for g in groups.values() if len(g) > 1]
            if not cands:
                # plateau escape ("plus transition"): split a random term into two
                i = rng.randrange(len(terms)); a, b, c = terms[i]; x = rng.randrange(1, 1 << (n * n))
                terms[i] = (a ^ x, b, c); terms.append((x, b, c)); continue
            g = rng.choice(cands); i, j = rng.sample(g, 2)
            a, b, c = terms[i]; a2, b2, c2 = terms[j]
            if pos == 0: terms[i] = (a, b ^ b2, c); terms[j] = (a2, b2, c2 ^ c)
            elif pos == 1: terms[i] = (a ^ a2, b, c); terms[j] = (a2, b2, c2 ^ c)
            else: terms[i] = (a ^ a2, b, c); terms[j] = (a2, b2 ^ b, c2)
            terms = reduce(terms)
            if len(terms) < best_r:
                best_r = len(terms); hist.append((steps, best_r)); best_terms = list(terms)
        ok = tensor_of(best_terms, n) == ref
        return {'n': n, 'seed': seed, 'start_rank': n ** 3, 'final_rank': best_r, 'steps': steps,
                'seconds': round(time.time() - t0, 1), 'history': hist, 'still_correct': ok}
    runs = [walk(2, 7, 20, s) for s in range(5)]
    runs += [walk(3, 23, 75, s) for s in range(3)]
    return {'runs': runs}

def sec_flips2():
    # longer walks: 3x3 aiming at 22 (no rank-22 scheme is known in any ring) and 4x4 from the standard 64 toward 47
    out = {'runs': []}
    # reuse the walk defined inside sec_flips by re-executing its body with different targets
    g = dict(globals())
    body = open(__file__).read()
    start = body.index('def sec_flips():'); end = body.index('    runs = [walk(2, 7, 20, s)')
    exec(body[start:end].replace('def sec_flips():', 'if True:'), g)
    walk = g['walk']
    out['runs'] += [walk(3, 22, 60, s) for s in (10, 11)]
    out['runs'] += [walk(4, 47, 150, s) for s in (20, 21)]
    steps = [walk(2, 7, 5, s)['steps'] for s in range(100, 160)]
    out['steps_2x2'] = sorted(steps)
    return out

# ---------------------------------------------------------------- kernels
def build_lib():
    so = f'{CACHE}/libmm.so'
    src = f'{HERE}/demo91_kern.c'
    if not os.path.exists(so) or os.path.getmtime(so) < os.path.getmtime(src):
        subprocess.check_call(['cc', '-O3', '-mcpu=native', '-ffast-math', '-shared', '-fPIC', '-o', so, src])
    lib = ctypes.CDLL(so)
    for f in ('mm_ijk', 'mm_ikj', 'mm_blocked', 'mm_packed'):
        getattr(lib, f).argtypes = [ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p]
    return lib

def sec_kernels():
    lib = build_lib(); res = []
    for n in (128, 256, 512, 1024, 2048):
        A = np.random.rand(n, n).astype(np.float32); B = np.random.rand(n, n).astype(np.float32)
        ref = A.astype(np.float64) @ B.astype(np.float64)
        for k in ('mm_ijk', 'mm_ikj', 'mm_blocked', 'mm_packed'):
            if k == 'mm_ijk' and n > 1024: continue
            C = np.zeros((n, n), np.float32)
            def run(): C[:] = 0; getattr(lib, k)(n, A.ctypes.data, B.ctypes.data, C.ctypes.data)
            t = best(run, 5 if n <= 512 else 3, budget=20)
            err = float(np.abs(C - ref).max() / np.abs(ref).max())
            res.append({'kernel': k, 'n': n, 'seconds': t, 'gflops': 2 * n ** 3 / t / 1e9, 'rel_err': err})
    blas = {}
    for th in ('1', 'all'):
        env = dict(os.environ)
        if th == '1': env['VECLIB_MAXIMUM_THREADS'] = '1'; env['OMP_NUM_THREADS'] = '1'
        out = subprocess.check_output([sys.executable, __file__, '--blas'], env=env).decode()
        blas[th] = json.loads(out)
    return {'c_kernels': res, 'blas': blas, 'numpy': np.__version__,
            'blas_lib': 'Accelerate (numpy build config)', 'cpu': subprocess.check_output(['sysctl', '-n', 'machdep.cpu.brand_string']).decode().strip()}

# ---------------------------------------------------------------- gpu
def sec_gpu():
    import torch
    res = []
    if not torch.backends.mps.is_available(): return {'available': False}
    for dt in (torch.float32, torch.float16, torch.bfloat16):
        for n in (512, 1024, 2048, 4096, 8192):
            A = torch.rand(n, n, device='mps', dtype=dt); B = torch.rand(n, n, device='mps', dtype=dt)
            for _ in range(2): (A @ B); torch.mps.synchronize()
            reps = 10 if n <= 2048 else 4
            def run(): (A @ B); torch.mps.synchronize()
            ts = []
            for trial in range(3):
                ts.append(best(run, reps))
            t = min(ts)
            res.append({'dtype': str(dt).split('.')[-1], 'n': n, 'seconds': t, 'gflops': 2 * n ** 3 / t / 1e9,
                        'spread': max(ts) / min(ts)})
    return {'available': True, 'torch': torch.__version__, 'results': res}

# ---------------------------------------------------------------- bandwidth
def sec_bandwidth():
    n = 1 << 27  # 512 MB of float32
    a = np.ones(n, np.float32); b = np.empty_like(a)
    t = best(lambda: np.copyto(b, a), 7)
    copy = 2 * a.nbytes / t / 1e9
    t2 = best(lambda: a.sum(), 7)
    read = a.nbytes / t2 / 1e9
    return {'copy_GBps': copy, 'read_GBps': read, 'bytes': a.nbytes}

# ---------------------------------------------------------------- strassen
def strassen(A, B, cutoff, winograd=False):
    n = A.shape[0]
    if n <= cutoff: return A @ B
    h = n // 2
    A11, A12, A21, A22 = A[:h, :h], A[:h, h:], A[h:, :h], A[h:, h:]
    B11, B12, B21, B22 = B[:h, :h], B[:h, h:], B[h:, :h], B[h:, h:]
    C = np.empty_like(A)
    if not winograd:
        M1 = strassen(A11 + A22, B11 + B22, cutoff); M2 = strassen(A21 + A22, B11, cutoff)
        M3 = strassen(A11, B12 - B22, cutoff); M4 = strassen(A22, B21 - B11, cutoff)
        M5 = strassen(A11 + A12, B22, cutoff); M6 = strassen(A21 - A11, B11 + B12, cutoff)
        M7 = strassen(A12 - A22, B21 + B22, cutoff)
        C[:h, :h] = M1 + M4 - M5 + M7; C[:h, h:] = M3 + M5
        C[h:, :h] = M2 + M4; C[h:, h:] = M1 - M2 + M3 + M6
    else:
        S1 = A21 + A22; S2 = S1 - A11; S3 = A11 - A21; S4 = A12 - S2
        T1 = B12 - B11; T2 = B22 - T1; T3 = B22 - B12; T4 = T2 - B21
        M1 = strassen(A11, B11, cutoff, True); M2 = strassen(A12, B21, cutoff, True)
        M3 = strassen(S4, B22, cutoff, True); M4 = strassen(A22, T4, cutoff, True)
        M5 = strassen(S1, T1, cutoff, True); M6 = strassen(S2, T2, cutoff, True); M7 = strassen(S3, T3, cutoff, True)
        U2 = M1 + M6; U3 = U2 + M7; U4 = U2 + M5
        C[:h, :h] = M1 + M2; C[:h, h:] = U4 + M3; C[h:, :h] = U3 - M4; C[h:, h:] = U3 + M5
    return C

def sec_strassen():
    # single-threaded BLAS so that the comparison is not about thread scheduling
    code = r'''
import os, sys, json, time, numpy as np
sys.path.insert(0, %r)
from demo91 import strassen, best
res = []
for n in (1024, 2048, 4096, 8192):
    A = np.random.rand(n, n).astype(np.float32); B = np.random.rand(n, n).astype(np.float32)
    reps = 5 if n <= 2048 else 3
    tb = best(lambda: A @ B, reps)
    row = {'n': n, 'blas': tb}
    for levels in (1, 2, 3):
        cut = n >> levels
        if cut < 256: continue
        row[f'strassen_L{levels}'] = best(lambda: strassen(A, B, cut), reps)
        row[f'winograd_L{levels}'] = best(lambda: strassen(A, B, cut, True), reps)
    res.append(row)
print(json.dumps(res))
''' % HERE
    out = {}
    for th in ('1', 'all'):
        env = dict(os.environ)
        if th == '1': env['VECLIB_MAXIMUM_THREADS'] = '1'; env['OMP_NUM_THREADS'] = '1'
        out[th] = json.loads(subprocess.check_output([sys.executable, '-c', code], env=env).decode())
    return out

# ---------------------------------------------------------------- error
def rule48(A, B, tri, conv):
    # one level of the 4x4:48 scheme over 4x4 blocks, products by BLAS (float32 throughout)
    n = A.shape[0]; q = n // 4
    blk = lambda M, k: M[(k // 4) * q:(k // 4 + 1) * q, (k % 4) * q:(k % 4 + 1) * q]
    tu, tv, tw = conv
    tr = lambda k, t: (k % 4) * 4 + k // 4 if t else k
    C = np.zeros_like(A)
    for U, V, W in tri:
        L = sum(np.float32(float(U[k])) * blk(A, tr(k, tu)) for k in range(16) if U[k] != 0)
        R = sum(np.float32(float(V[k])) * blk(B, tr(k, tv)) for k in range(16) if V[k] != 0)
        P = L @ R
        for k in range(16):
            if W[k] != 0:
                kk = tr(k, tw); c = (kk % 4, kk // 4)   # W indexes C transposed
                C[c[0] * q:(c[0] + 1) * q, c[1] * q:(c[1] + 1) * q] += np.float32(float(W[k])) * P
    return C

def sec_error():
    tri = parse_maple_triads(f'{CACHE}/schemes/444_48.mpl')
    conv, U, V, W = find_convention([t[0] for t in tri], [t[1] for t in tri], [t[2] for t in tri], 4, exact=True)
    res = []
    rng = np.random.default_rng(0)
    for dist in ('uniform01', 'uniform11', 'scaled'):
        n = 2048
        if dist == 'uniform01': A = rng.random((n, n)); B = rng.random((n, n))
        elif dist == 'uniform11': A = rng.uniform(-1, 1, (n, n)); B = rng.uniform(-1, 1, (n, n))
        else:
            # rows of A and columns of B with magnitudes spread over 2^-8 to 2^8 (badly scaled inputs)
            A = rng.uniform(-1, 1, (n, n)) * 2.0 ** rng.integers(-8, 9, (n, 1)); B = rng.uniform(-1, 1, (n, n)) * 2.0 ** rng.integers(-8, 9, (1, n))
        ref = A @ B  # float64 reference; float32 errors are 2^29 times larger than its own
        scale = np.abs(A) @ np.abs(B)
        A32, B32 = A.astype(np.float32), B.astype(np.float32)
        def err(C):
            e = np.abs(C.astype(np.float64) - ref)
            return {'max_rel_to_absAB': float((e / scale).max()), 'norm_rel': float(np.linalg.norm(e) / np.linalg.norm(ref))}
        row = {'dist': dist, 'n': n, 'classical': err(A32 @ B32)}
        for L in (1, 2, 3, 4, 5):
            row[f'strassen_L{L}'] = err(strassen(A32, B32, n >> L))
            row[f'winograd_L{L}'] = err(strassen(A32, B32, n >> L, True))
        row['rule48_L1'] = err(rule48(A32, B32, tri, conv))
        res.append(row)
    return {'results': res}

# ---------------------------------------------------------------- accum
def sec_accum():
    rng = np.random.default_rng(1); res = []
    for K in (256, 1024, 4096, 16384):
        m = 400
        x = rng.uniform(0, 1, (m, K)).astype(np.float16); y = rng.uniform(0, 1, (m, K)).astype(np.float16)
        exact = (x.astype(np.float64) * y.astype(np.float64)).sum(1)
        prod16 = (x.astype(np.float32) * y.astype(np.float32))  # products exact in fp32
        # accumulator in float16 (every partial sum rounded to fp16)
        acc16 = np.zeros(m, np.float16)
        for k in range(K): acc16 = (acc16 + prod16[:, k].astype(np.float16)).astype(np.float16)
        acc32 = prod16.astype(np.float32).cumsum(1, dtype=np.float32)[:, -1]
        # chunked: accumulate 128 products in fp16, then add the chunk to an fp32 total (promotion every 128)
        tot = np.zeros(m, np.float32)
        for c0 in range(0, K, 128):
            a = np.zeros(m, np.float16)
            for k in range(c0, min(K, c0 + 128)): a = (a + prod16[:, k].astype(np.float16)).astype(np.float16)
            tot += a.astype(np.float32)
        # a narrow accumulator with 14 significant bits, truncating or rounding to nearest (DeepSeek-V3 reports about
        # 14 bits of accumulation precision in FP8 tensor-core GEMM on H800)
        def round_bits(v, bits):
            mnt, ex = np.frexp(v); return np.ldexp(np.trunc(mnt * 2 ** bits) / 2 ** bits, ex)
        def near_bits(v, bits):
            mnt, ex = np.frexp(v); return np.ldexp(np.round(mnt * 2 ** bits) / 2 ** bits, ex)
        accn = np.zeros(m); accr = np.zeros(m)
        for k in range(K):
            accn = round_bits(accn + prod16[:, k].astype(np.float64), 14)
            accr = near_bits(accr + prod16[:, k].astype(np.float64), 14)
        rel = lambda v: float(np.median(np.abs(v - exact) / exact))
        res.append({'K': K, 'fp16_acc': rel(acc16.astype(np.float64)), 'fp32_acc': rel(acc32.astype(np.float64)),
                    'fp16_chunk128_then_fp32': rel(tot.astype(np.float64)), 'trunc14_acc': rel(accn), 'round14_acc': rel(accr)})
    return {'results': res}

# ---------------------------------------------------------------- ozaki
def sec_ozaki():
    # Ozaki scheme I with int8 slices: scale each row of A (column of B) by a power of two so that its largest
    # entry lies in [1/2, 1); cut the significand into s signed 7-bit slices; every slice product is an exact
    # integer matrix product; sum the products with i + j <= s + 1 (the ones that matter) and rescale.
    rng = np.random.default_rng(2); res = []; S = 20   # slices for the exact reference: 140 bits
    def slices(M, s, axis):
        e = np.ceil(np.log2(np.abs(M).max(axis=axis, keepdims=True) + 1e-300))
        X = M / 2.0 ** e                       # |X| < 1, exact (power-of-two scaling)
        out = []
        for i in range(s):
            X = X * 128.0; q = np.trunc(X); X = X - q; out.append(q.astype(np.int64))  # q in [-127, 127]
        return out, e
    def exact_product(A, B):
        # exact product of the float64 inputs: split each into 60-bit integers per row/column, multiply as Python ints
        sa, ea = slices(A, S, 1); sb, eb = slices(B, S, 0)
        IA = sum(sa[i].astype(object) * (128 ** (S - 1 - i)) for i in range(S))
        IB = sum(sb[i].astype(object) * (128 ** (S - 1 - i)) for i in range(S))
        P = IA.dot(IB)
        return P, ea, eb
    for dist in ('uniform', 'wide'):
        n = 192
        A = rng.uniform(-1, 1, (n, n)); B = rng.uniform(-1, 1, (n, n))
        if dist == 'wide':
            A = A * 2.0 ** rng.integers(-30, 31, (n, n)); B = B * 2.0 ** rng.integers(-30, 31, (n, n))
        P, ea, eb = exact_product(A, B)
        # convert exact integer product to float with correct scaling: value = P / 128^18 * 2^(ea+eb)
        ref = np.array([[float(Fraction(int(P[i, j]), 128 ** (2 * S))) for j in range(n)] for i in range(n)]) * 2.0 ** (ea + eb)
        scale = np.abs(A) @ np.abs(B)
        f64 = A @ B
        row = {'dist': dist, 'n': n, 'fp64_blas': float((np.abs(f64 - ref) / scale).max()), 'slices': []}
        for s in range(1, 15):
            sa, ea2 = slices(A, s, 1); sb, eb2 = slices(B, s, 0)
            C = np.zeros((n, n))
            prods = 0
            for i in range(s):
                for j in range(s):
                    if i + j > s - 1: continue
                    C += (sa[i] @ sb[j]).astype(np.float64) * 2.0 ** (-7 * (i + j + 2)); prods += 1
            C *= 2.0 ** (ea2 + eb2)
            row['slices'].append({'s': s, 'products': prods, 'err': float((np.abs(C - ref) / scale).max())})
        res.append(row)
    return {'results': res, 'note': 'error is max |C - exact| / (|A||B|), entrywise'}

# ---------------------------------------------------------------- complex
def sec_complex():
    rng = np.random.default_rng(3); n = 1024
    Ar, Ai, Br, Bi = (rng.uniform(-1, 1, (n, n)) for _ in range(4))
    ref = (Ar + 1j * Ai) @ (Br + 1j * Bi)
    f = lambda M: M.astype(np.float32)
    ar, ai, br, bi = map(f, (Ar, Ai, Br, Bi))
    t4 = best(lambda: (ar @ br - ai @ bi, ar @ bi + ai @ br), 3)
    Cr4, Ci4 = ar @ br - ai @ bi, ar @ bi + ai @ br
    def m3():
        P1 = ar @ br; P2 = ai @ bi; P3 = (ar + ai) @ (br + bi); return P1 - P2, P3 - P1 - P2
    t3 = best(m3, 3); Cr3, Ci3 = m3()
    sc_r = np.abs(Ar) @ np.abs(Br) + np.abs(Ai) @ np.abs(Bi); sc_i = np.abs(Ar) @ np.abs(Bi) + np.abs(Ai) @ np.abs(Br)
    e = lambda C, R, S: float((np.abs(C.astype(np.float64) - R) / S).max())
    return {'n': n, '4M': {'real': e(Cr4, ref.real, sc_r), 'imag': e(Ci4, ref.imag, sc_i), 'seconds': t4},
            '3M': {'real': e(Cr3, ref.real, sc_r), 'imag': e(Ci3, ref.imag, sc_i), 'seconds': t3}}

# ---------------------------------------------------------------- sketch
def sec_sketch():
    rng = np.random.default_rng(4); res = []
    n, K = 512, 8192
    cases = {'random': (rng.standard_normal((n, K)), rng.standard_normal((K, n)))}
    # low-rank-plus-noise inputs: what approximate methods are designed for
    L = rng.standard_normal((n, 16)) @ rng.standard_normal((16, K)); R = rng.standard_normal((K, 16)) @ rng.standard_normal((16, n))
    cases['low rank'] = (L + 0.05 * rng.standard_normal((n, K)), R + 0.05 * rng.standard_normal((K, n)))
    # heavy columns: a few inner indices carry most of the mass (sampling by norm helps)
    w = rng.pareto(1.2, K) + 0.1
    cases['heavy columns'] = (rng.standard_normal((n, K)) * w, (rng.standard_normal((K, n)).T * w).T)
    for name, (A, B) in cases.items():
        ref = A @ B; nr = np.linalg.norm(ref)
        p = np.linalg.norm(A, axis=0) * np.linalg.norm(B, axis=1); p = p / p.sum()
        for c in (64, 256, 1024, 4096):
            errs = []; erru = []
            for trial in range(3):
                idx = rng.choice(K, c, p=p); sc = 1 / (c * p[idx])
                errs.append(np.linalg.norm((A[:, idx] * sc) @ B[idx] - ref) / nr)
                iu = rng.choice(K, c); su = K / c
                erru.append(np.linalg.norm((A[:, iu] * su) @ B[iu] - ref) / nr)
            res.append({'case': name, 'c': c, 'norm_sampling': float(np.median(errs)), 'uniform_sampling': float(np.median(erru)),
                        'bound_fro': float(np.linalg.norm(A) * np.linalg.norm(B) / math.sqrt(c) / nr)})
    return {'n': n, 'K': K, 'results': res}

# ---------------------------------------------------------------- counts
def sec_counts():
    # operation counts: classical n^3 multiplications and n^3 - n^2 additions; Strassen-Winograd one level on
    # n = 2h: 7 products of size h plus 15 additions of h x h blocks
    def classical(n): return 2 * n ** 3 - n ** 2
    def sw(n, cut, adds=15):
        if n <= cut or n % 2: return classical(n)
        h = n // 2; return 7 * sw(h, cut, adds) + adds * h * h
    rows = []
    for n in (8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096, 8192, 16384):
        best_cut = min((sw(n, c), c) for c in [n >> k for k in range(0, 14) if n >> k >= 1])
        rows.append({'n': n, 'classical': classical(n), 'sw_best': best_cut[0], 'sw_best_cut': best_cut[1],
                     'strassen18_best': min(sw(n, n >> k, 18) for k in range(0, 14) if n >> k >= 1),
                     'ratio': best_cut[0] / classical(n)})
    # smallest n where one level of Strassen-Winograd needs fewer operations than classical
    first = next(n for n in range(2, 200, 2) if 7 * classical(n // 2) + 15 * (n // 2) ** 2 < classical(n))
    first_s = next(n for n in range(2, 200, 2) if 7 * classical(n // 2) + 18 * (n // 2) ** 2 < classical(n))
    # 2026 rectangular formula (Lean scope of OpenAI's formalization): x >= y >= z the sorted weights
    def omega(a, b, c):
        x, y, z = sorted((a, b, c), reverse=True)
        return x + y + max(0.0, (x + y) * z - x * y) ** 2 / (4 * x * y * z)
    rect = [{'t': t / 100, 'omega_11t': omega(1, 1, t / 100)} for t in range(1, 101)]
    return {'counts': rows, 'one_level_wins_from_n': first, 'one_level_strassen18_wins_from_n': first_s,
            'rect': rect, 'omega_111': omega(1, 1, 1), 'omega_1_0709_1': omega(1, 0.709, 1), 'alpha': max(r['t'] for r in rect if r['omega_11t'] <= 2 + 1e-12)}

if __name__ == '__main__':
    started = time.strftime('%B %d, %Y %H:%M'); t0 = time.time()
    R = {'started': started, 'load_start': os.getloadavg()[0], 'machine': platform.machine()}
    for name, fn in [('schemes', sec_schemes), ('counts', sec_counts), ('flips', sec_flips), ('flips2', sec_flips2), ('kernels', sec_kernels),
                     ('gpu', sec_gpu), ('bandwidth', sec_bandwidth), ('strassen', sec_strassen), ('error', sec_error),
                     ('accum', sec_accum), ('ozaki', sec_ozaki), ('complex', sec_complex), ('sketch', sec_sketch)]:
        R[name] = part(name, fn)
    R['load_end'] = os.getloadavg()[0]; R['total_seconds'] = round(sum(R[k]['_seconds'] for k in R if isinstance(R[k], dict) and '_seconds' in R[k]), 1)
    json.dump(R, open(OUT, 'w'), indent=1)
    print('done', R['total_seconds'], 's')
