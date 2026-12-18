# Demonstrations for article 5.11 (frugal petabyte-scale code search). Runs in a few minutes, no network.
# Corpus: the Python standard libraries installed on this machine (3.9, 3.11, 3.14), *.py only, which stand in
# for "many versions of the same code". Measures: whole-file, fixed-block and content-defined-chunking dedup;
# zstd per file, with a trained dictionary, solid and long-range; a document-level trigram index and its posting
# compression (raw, delta+varint, Elias-Fano); trigram query selectivity; Bloom, blocked Bloom and xor filters;
# per-shard trigram Bloom filters for shard routing. Writes scripts/demo71_out.json. Temp files in scripts/demo71_tmp
# (deleted at the end).
import os, sys, json, glob, hashlib, math, random, shutil, subprocess, time, collections
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TMP = f'{HERE}/demo71_tmp'
ROOTS = {
 '3.9': '/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9',
 '3.11': '/opt/homebrew/Cellar/python@3.11/3.11.15/Frameworks/Python.framework/Versions/3.11/lib/python3.11',
 '3.14': '/opt/homebrew/Cellar/python@3.14/3.14.5/Frameworks/Python.framework/Versions/3.14/lib/python3.14',
}
OUT = {}
rng = random.Random(71)

def files(root):
    r = []
    for p in sorted(glob.glob(f'{root}/**/*.py', recursive=True)):
        if '/site-packages/' in p or os.path.islink(p): continue
        r.append((os.path.relpath(p, root), open(p, 'rb').read()))
    return r

t0 = time.time()
V = {v: files(r) for v, r in ROOTS.items()}
OUT['corpus'] = {v: {'files': len(f), 'bytes': sum(len(b) for _, b in f)} for v, f in V.items()}
ALL = [(v, p, b) for v, f in V.items() for p, b in f]
TOTAL = sum(len(b) for _, _, b in ALL)
OUT['corpus']['total_bytes'] = TOTAL
print('corpus', OUT['corpus'], f'{time.time()-t0:.1f}s')

# ---------- dedup ----------
def sha(b): return hashlib.sha1(b).digest()
uniq_files = {}
for v, p, b in ALL: uniq_files.setdefault(sha(b), b)
file_unique = sum(len(b) for b in uniq_files.values())

def fixed_chunks(b, n=4096): return [b[i:i + n] for i in range(0, len(b), n)]

# Gear-hash content-defined chunking (FastCDC-style, single mask, min/max), vectorized with numpy.
G = np.random.default_rng(5).integers(0, 2**32, 256, dtype=np.uint64).astype(np.uint32)
def gear_hash(b):
    a = np.frombuffer(b, dtype=np.uint8)
    g = G[a]
    h = np.zeros(len(a), dtype=np.uint32)
    for j in range(32):  # h_i = sum_j G[b_{i-j}] << j  (mod 2^32): the gear hash over a 32-byte window
        if j: h[j:] += g[:-j] << np.uint32(j)
        else: h += g
    return h
def cdc_chunks(b, bits=12, mn=1024, mx=16384):
    if len(b) <= mn: return [b]
    h = gear_hash(b)
    mask = np.uint32(((1 << bits) - 1) << (32 - bits))  # test high bits, which see the whole window
    cand = np.nonzero((h & mask) == 0)[0] + 1
    out, start = [], 0
    ci = 0
    while start < len(b):
        end = None
        while ci < len(cand) and cand[ci] < start + mn: ci += 1
        if ci < len(cand) and cand[ci] <= start + mx: end = int(cand[ci])
        else: end = min(start + mx, len(b))
        out.append(b[start:end]); start = end
    return out

def dedup(chunker):
    seen, uniq, n = set(), 0, 0
    for _, _, b in ALL:
        for c in chunker(b):
            n += 1; k = sha(c)
            if k not in seen: seen.add(k); uniq += len(c)
    return uniq, n, len(seen)
t1 = time.time()
fx_u, fx_n, fx_k = dedup(fixed_chunks)
cdc_u, cdc_n, cdc_k = dedup(cdc_chunks)
OUT['dedup'] = {
 'total': TOTAL, 'file_unique': file_unique, 'files': len(ALL), 'unique_files': len(uniq_files),
 'fixed4k_unique': fx_u, 'fixed4k_chunks': fx_n, 'cdc_unique': cdc_u, 'cdc_chunks': cdc_n, 'cdc_unique_chunks': cdc_k,
 'cdc_avg_chunk': TOTAL / cdc_n,
}
# within one version only (how much a single snapshot dedups)
one = V['3.14']; s = set(); u = 0
for _, b in one:
    k = sha(b)
    if k not in s: s.add(k); u += len(b)
OUT['dedup']['single_314_file_unique'] = u
print('dedup', OUT['dedup'], f'{time.time()-t1:.1f}s')

# ---------- compression (zstd CLI) ----------
shutil.rmtree(TMP, ignore_errors=True); os.makedirs(f'{TMP}/blobs'); os.makedirs(f'{TMP}/z'); os.makedirs(f'{TMP}/zd')
for k, b in uniq_files.items(): open(f'{TMP}/blobs/{k.hex()}', 'wb').write(b)
blobs = sorted(glob.glob(f'{TMP}/blobs/*'))
def zrun(args): subprocess.run(['zstd', '-q', '-f'] + args, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
def dirsize(d): return sum(os.path.getsize(p) for p in glob.glob(f'{d}/*'))
comp = {'unique_raw': file_unique}
for lvl in (3, 19):
    shutil.rmtree(f'{TMP}/z'); os.makedirs(f'{TMP}/z')
    zrun([f'-{lvl}', '--output-dir-flat', f'{TMP}/z'] + blobs)
    comp[f'per_file_z{lvl}'] = dirsize(f'{TMP}/z')
# dictionary trained on a 10% sample of blobs, then every blob compressed with it
sample = rng.sample(blobs, max(100, len(blobs) // 10))
subprocess.run(['zstd', '-q', '-f', '--train'] + sample + ['--maxdict=112640', '-o', f'{TMP}/dict'], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
comp['dict_bytes'] = os.path.getsize(f'{TMP}/dict')
zrun(['-3', '-D', f'{TMP}/dict', '--output-dir-flat', f'{TMP}/zd'] + blobs)
comp['per_file_z3_dict'] = dirsize(f'{TMP}/zd')
# small files: where dictionaries matter most
small = [p for p in blobs if os.path.getsize(p) < 4096]
comp['small_files'] = len(small); comp['small_raw'] = sum(os.path.getsize(p) for p in small)
comp['small_z3'] = sum(os.path.getsize(f'{TMP}/z/' + os.path.basename(p) + '.zst') for p in small) if False else None
shutil.rmtree(f'{TMP}/z'); os.makedirs(f'{TMP}/z')
zrun(['-3', '--output-dir-flat', f'{TMP}/z'] + small)
comp['small_z3'] = dirsize(f'{TMP}/z')
comp['small_z3_dict'] = sum(os.path.getsize(f'{TMP}/zd/' + os.path.basename(p) + '.zst') for p in small)
# solid: concatenate all versions in path order (no dedup) and compress as one stream
with open(f'{TMP}/solid_all', 'wb') as f:
    for v, p, b in sorted(ALL, key=lambda x: (x[1], x[0])): f.write(b)
with open(f'{TMP}/solid_uniq', 'wb') as f:
    for b in uniq_files.values(): f.write(b)
for name in ('solid_all', 'solid_uniq'):
    for args, tag in ((['-3'], 'z3'), (['-19'], 'z19'), (['-19', '--long=27'], 'z19long')):
        zrun(args + [f'{TMP}/{name}', '-o', f'{TMP}/{name}.{tag}.zst'])
        comp[f'{name}_{tag}'] = os.path.getsize(f'{TMP}/{name}.{tag}.zst')
# decompression speed of the solid z19 stream (best of 3)
best = 1e9
for _ in range(3):
    t = time.time(); subprocess.run(['zstd', '-q', '-d', '-f', f'{TMP}/solid_uniq.z19.zst', '-o', f'{TMP}/dec'], check=True); best = min(best, time.time() - t)
comp['decompress_MBps_z19'] = file_unique / best / 1e6
best = 1e9
for _ in range(3):
    t = time.time(); subprocess.run(['xz', '-9', '-k', '-f', '-T1', f'{TMP}/solid_uniq'], check=True); best = min(best, time.time() - t); break
comp['solid_uniq_xz9'] = os.path.getsize(f'{TMP}/solid_uniq.xz')
OUT['compression'] = comp
print('compression', comp)

# ---------- trigram index over 3.14 ----------
t2 = time.time()
docs = [b for _, b in V['3.14']]
post = collections.defaultdict(list)
for d, b in enumerate(docs):
    for t in set(b[i:i + 3] for i in range(len(b) - 2)): post[t].append(d)
N = len(docs); U = N
nposts = sum(len(v) for v in post.values())
def varint_len(x): return 1 if x < 128 else 2 if x < 16384 else 3 if x < 2097152 else 4
vb = 0; ef = 0
for t, lst in post.items():
    prev = -1
    for d in lst: vb += varint_len(d - prev); prev = d
    n = len(lst); l = max(0, math.floor(math.log2(U / n))) if n < U else 0
    ef += n * (2 + l)  # Elias-Fano: n(2 + log(u/n)) bits
corpus_bytes = sum(len(b) for b in docs)
occ = sum(max(0, len(b) - 2) for b in docs)
OUT['trigram'] = {'docs': N, 'corpus_bytes': corpus_bytes, 'distinct_trigrams': len(post), 'postings': nposts,
 'raw32_bytes': nposts * 4, 'varint_bytes': vb, 'ef_bytes': ef // 8, 'positional_occurrences': occ,
 'secs': time.time() - t2}
# queries: identifiers sampled across the frequency range
import re
idents = collections.Counter()
for b in docs: idents.update(set(re.findall(rb'[A-Za-z_][A-Za-z0-9_]{5,}', b)))
pool = sorted(idents.items(), key=lambda x: x[1])
qs = [pool[int(q * (len(pool) - 1))][0] for q in (0.05, 0.2, 0.4, 0.6, 0.8, 0.9, 0.95, 0.99, 0.999)] + rng.sample([w for w, _ in pool], 41)
res = []
for q in qs:
    tris = set(q[i:i + 3] for i in range(len(q) - 2))
    cand = None
    for t in sorted(tris, key=lambda t: len(post.get(t, []))):
        s = set(post.get(t, []))
        cand = s if cand is None else cand & s
        if not cand: break
    true = sum(1 for b in docs if q in b)
    res.append({'q': q.decode(), 'cand': len(cand or ()), 'true': true})
prec = [r['true'] / r['cand'] for r in res if r['cand']]
OUT['trigram']['queries'] = res
OUT['trigram']['mean_precision'] = sum(prec) / len(prec)
OUT['trigram']['median_cand_frac'] = float(np.median([r['cand'] / N for r in res]))
OUT['trigram']['mean_cand_frac'] = float(np.mean([r['cand'] / N for r in res]))
print('trigram', {k: v for k, v in OUT['trigram'].items() if k != 'queries'})

# ---------- filters ----------
def splitmix(x):
    x = (x + np.uint64(0x9E3779B97F4A7C15))
    x = (x ^ (x >> np.uint64(30))) * np.uint64(0xBF58476D1CE4E5B9)
    x = (x ^ (x >> np.uint64(27))) * np.uint64(0x94D049BB133111EB)
    return x ^ (x >> np.uint64(31))
nk = 200_000
keys = np.unique(np.random.default_rng(1).integers(0, 2**63, nk + 1000, dtype=np.uint64))[:nk]
probe = np.random.default_rng(2).integers(0, 2**63, 1_000_000, dtype=np.uint64)
probe = probe[~np.isin(probe, keys)]
filt = []
np.seterr(over='ignore')
def bloom_fpr(bpk):
    m = int(nk * bpk); k = max(1, round(bpk * math.log(2)))
    bits = np.zeros(m, dtype=bool)
    h1 = splitmix(keys); h2 = splitmix(h1) | np.uint64(1)
    for i in range(k): bits[((h1 + np.uint64(i) * h2) % np.uint64(m)).astype(np.int64)] = True
    p1 = splitmix(probe); p2 = splitmix(p1) | np.uint64(1)
    hit = np.ones(len(probe), dtype=bool)
    for i in range(k): hit &= bits[((p1 + np.uint64(i) * p2) % np.uint64(m)).astype(np.int64)]
    return hit.mean(), k
def blocked_fpr(bpk, block=512):
    m = int(nk * bpk) // block * block; nb = m // block; k = max(1, round(bpk * math.log(2)))
    bits = np.zeros(m, dtype=bool)
    def idx(x):
        h = splitmix(x); b = (h % np.uint64(nb)).astype(np.int64) * block
        g = splitmix(h)
        return [b + ((g >> np.uint64(9 * i)) % np.uint64(block)).astype(np.int64) for i in range(k)]
    for ix in idx(keys): bits[ix] = True
    hit = np.ones(len(probe), dtype=bool)
    for ix in idx(probe): hit &= bits[ix]
    return hit.mean(), k
def xor_filter(fbits=8):
    # Graf and Lemire's xor filter: three hash locations, peeling construction, fingerprint = xor of three cells.
    cap = int(32 + 1.23 * nk); cap -= cap % 3; seg = cap // 3
    for seed in range(1, 20):
        h = splitmix(keys + np.uint64(seed * 0x51ED27));
        pos = np.stack([(h % np.uint64(seg)).astype(np.int64), seg + ((h >> np.uint64(21)) % np.uint64(seg)).astype(np.int64), 2 * seg + ((h >> np.uint64(42)) % np.uint64(seg)).astype(np.int64)], 1)
        cnt = np.zeros(cap, dtype=np.int64); xr = np.zeros(cap, dtype=np.int64)
        for j in range(3):
            np.add.at(cnt, pos[:, j], 1); np.bitwise_xor.at(xr, pos[:, j], np.arange(nk))
        stack = []; q = list(np.nonzero(cnt == 1)[0])
        P = pos.tolist(); cntl = cnt.tolist(); xrl = xr.tolist()
        while q:
            c = q.pop()
            if cntl[c] != 1: continue
            kidx = xrl[c]; stack.append((kidx, c))
            for p in P[kidx]:
                cntl[p] -= 1; xrl[p] ^= kidx
                if cntl[p] == 1: q.append(p)
        if len(stack) == nk: break
    fp = (splitmix(h) & np.uint64((1 << fbits) - 1)).astype(np.int64).tolist()
    B = [0] * cap
    for kidx, c in reversed(stack):
        a, b_, d = P[kidx]
        B[c] = 0; B[c] = fp[kidx] ^ B[a] ^ B[b_] ^ B[d]
    B = np.array(B, dtype=np.int64)
    ph = splitmix(probe + np.uint64(seed * 0x51ED27))
    pp = [(ph % np.uint64(seg)).astype(np.int64), seg + ((ph >> np.uint64(21)) % np.uint64(seg)).astype(np.int64), 2 * seg + ((ph >> np.uint64(42)) % np.uint64(seg)).astype(np.int64)]
    pf = (splitmix(ph) & np.uint64((1 << fbits) - 1)).astype(np.int64)
    hit = (B[pp[0]] ^ B[pp[1]] ^ B[pp[2]]) == pf
    # verify no false negatives
    kh = splitmix(keys + np.uint64(seed * 0x51ED27))
    kp = [(kh % np.uint64(seg)).astype(np.int64), seg + ((kh >> np.uint64(21)) % np.uint64(seg)).astype(np.int64), 2 * seg + ((kh >> np.uint64(42)) % np.uint64(seg)).astype(np.int64)]
    ok = ((B[kp[0]] ^ B[kp[1]] ^ B[kp[2]]) == (splitmix(kh) & np.uint64((1 << fbits) - 1)).astype(np.int64)).all()
    return hit.mean(), cap * fbits / nk, bool(ok)
for bpk in (8, 10, 12, 16):
    f, k = bloom_fpr(bpk); fb, _ = blocked_fpr(bpk)
    filt.append({'bpk': bpk, 'k': k, 'bloom': float(f), 'blocked512': float(fb), 'bloom_theory': (1 - math.exp(-k / bpk)) ** k})
xo = {}
for fb in (8, 16):
    f, bpk, ok = xor_filter(fb); xo[fb] = {'fpr': float(f), 'bpk': bpk, 'no_false_neg': ok}
OUT['filters'] = {'keys': nk, 'probes': int(len(probe)), 'bloom': filt, 'xor': xo}
print('filters', OUT['filters'])

# ---------- shard routing with per-shard trigram Bloom filters ----------
S = 64
order = list(range(N)); rng.shuffle(order)
shards = [order[i::S] for i in range(S)]
shard_tris = []
for sh in shards:
    st = set()
    for d in sh:
        b = docs[d]; st.update(b[i:i + 3] for i in range(len(b) - 2))
    shard_tris.append(st)
def tri_int(t): return int.from_bytes(t, 'little')
route = []
for bpk in (4, 8, 12):
    blooms = []
    for st in shard_tris:
        ks = np.array([tri_int(t) for t in st], dtype=np.uint64)
        m = max(64, int(len(ks) * bpk)); k = max(1, round(bpk * math.log(2)))
        bits = np.zeros(m, dtype=bool); h1 = splitmix(ks); h2 = splitmix(h1) | np.uint64(1)
        for i in range(k): bits[((h1 + np.uint64(i) * h2) % np.uint64(m)).astype(np.int64)] = True
        blooms.append((bits, m, k))
    tot_b = sum(m for _, m, _ in blooms) / 8
    exact, viaf, need = 0, 0, 0
    for r in res:
        q = r['q'].encode(); tris = [q[i:i + 3] for i in range(len(q) - 2)]
        qa = np.array([tri_int(t) for t in tris], dtype=np.uint64); h1 = splitmix(qa); h2 = splitmix(h1) | np.uint64(1)
        for si, (bits, m, k) in enumerate(blooms):
            e = all(t in shard_tris[si] for t in tris); exact += e
            f = all(bits[((h1 + np.uint64(i) * h2) % np.uint64(m)).astype(np.int64)].all() for i in range(k)); viaf += f
            need += any(q in docs[d] for d in shards[si])
    route.append({'bpk': bpk, 'filter_bytes': tot_b, 'shards_needed': need / len(res), 'shards_exact': exact / len(res), 'shards_via_filter': viaf / len(res)})
OUT['routing'] = {'shards': S, 'distinct_trigrams_per_shard': float(np.mean([len(s) for s in shard_tris])), 'rows': route}
# exact (filter-free) variants: random vs path-ordered shards, 3-grams vs 5-grams
paths = [p for p, _ in V['3.14']]
by_path = sorted(range(N), key=lambda d: paths[d])
variants = []
for sname, shs in (('random', shards), ('by path', [by_path[i * N // S:(i + 1) * N // S] for i in range(S)])):
    for n in (3, 5):
        grams = []
        for sh in shs:
            st = set()
            for d in sh:
                b = docs[d]; st.update(b[i:i + n] for i in range(len(b) - n + 1))
            grams.append(st)
        ex = nd = 0
        for r in res:
            q = r['q'].encode(); gs = [q[i:i + n] for i in range(len(q) - n + 1)]
            for si, sh in enumerate(shs):
                ex += all(g in grams[si] for g in gs); nd += any(q in docs[d] for d in sh)
        variants.append({'shards': sname, 'n': n, 'keys_per_shard': float(np.mean([len(g) for g in grams])), 'kept': ex / len(res), 'needed': nd / len(res)})
OUT['routing']['variants'] = variants
print('routing', OUT['routing'])

# ---------- growth of distinct n-grams with corpus size (Heaps-style), over the concatenated 3.14 corpus ----------
cat = np.frombuffer(b'\n'.join(docs), dtype=np.uint8).astype(np.uint64)
heaps = []
for n in (3, 4, 5, 8):
    g = np.zeros(len(cat) - n + 1, dtype=np.uint64)
    for j in range(n): g = (g << np.uint64(8)) | cat[j:len(cat) - n + 1 + j]
    row = {'n': n, 'points': []}
    for size in (1 << 20, 1 << 22, 1 << 24, len(g)):
        row['points'].append([int(size), int(len(np.unique(g[:size])))])
    heaps.append(row)
OUT['heaps'] = heaps
print('heaps', heaps)

shutil.rmtree(TMP, ignore_errors=True)
OUT['seconds'] = time.time() - t0
json.dump(OUT, open(f'{HERE}/demo71_out.json', 'w'), indent=1)
print('done', f'{OUT["seconds"]:.0f}s')
