# Demonstrations for article 3.08 (storage engines for RDMA, NVMe and GPU clusters).
# python3 scripts/demo44.py [scratch_dir] -> scripts/demo44_out.json. About 30 seconds.
# Section 1 measures this laptop's SSD on a 1 GiB temporary file (deleted afterward); the rest are models
# whose assumptions are written next to the numbers.
import os, sys, time, json, math, fcntl, threading, random, platform
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = {'machine': platform.machine()}
SCRATCH = sys.argv[1] if len(sys.argv) > 1 else '/tmp'
F_NOCACHE = 48   # macOS fcntl: bypass the unified buffer cache for this descriptor

# ---------------------------------------------------------------- 1. the laptop SSD
path = os.path.join(SCRATCH, 'demo44.bin'); SIZE = 1 << 30
fd = os.open(path, os.O_CREAT | os.O_RDWR | os.O_TRUNC, 0o600); fcntl.fcntl(fd, F_NOCACHE, 1)
blk = os.urandom(8 << 20)
for off in range(0, SIZE, len(blk)): os.pwrite(fd, blk, off)
os.fsync(fd); os.close(fd)
def rand_reads(qd, secs=2.0, nocache=True, bs=4096):
    stop = time.perf_counter() + secs; counts = [0] * qd; lat = []
    def worker(k):
        f = os.open(path, os.O_RDONLY)
        if nocache: fcntl.fcntl(f, F_NOCACHE, 1)
        r = random.Random(k); n = 0; mylat = []
        while time.perf_counter() < stop:
            off = r.randrange(SIZE // bs) * bs; t = time.perf_counter(); os.pread(f, bs, off); mylat.append(time.perf_counter() - t); n += 1
        counts[k] = n; lat.extend(mylat[::7]); os.close(f)
    th = [threading.Thread(target=worker, args=(k,)) for k in range(qd)]
    t0 = time.perf_counter(); [t.start() for t in th]; [t.join() for t in th]; dt = time.perf_counter() - t0
    lat.sort(); return dict(iops=sum(counts) / dt, mbs=sum(counts) * bs / dt / 1e6, p50_us=lat[len(lat) // 2] * 1e6, p99_us=lat[int(len(lat) * .99)] * 1e6)
def seq_read(bs=1 << 20):
    f = os.open(path, os.O_RDONLY); fcntl.fcntl(f, F_NOCACHE, 1); t = time.perf_counter(); n = 0
    for off in range(0, SIZE, bs): n += len(os.pread(f, bs, off))
    dt = time.perf_counter() - t; os.close(f); return n / dt / 1e9
ssd = {'sequential 1 MiB, uncached (GB/s)': seq_read()}
ssd['random 4 KiB, uncached'] = {qd: rand_reads(qd) for qd in (1, 4, 16, 64)}
# warm the cache with buffered reads of the whole file, then measure buffered random reads
f = os.open(path, os.O_RDONLY)
for off in range(0, SIZE, 1 << 20): os.pread(f, 1 << 20, off)
os.close(f)
ssd['random 4 KiB, page cache'] = {qd: rand_reads(qd, nocache=False) for qd in (1, 16)}
os.remove(path)
OUT['ssd'] = ssd

# ---------------------------------------------------------------- 2. write amplification, models
# Records of 128 B into a 1 TiB dataset. B-tree: each update rewrites its page (4 or 16 KiB) unless
# k updates to the same page are batched before the flush; plus a write-ahead log (1x).
# Leveled LSM (size ratio T, memtable 256 MiB): WA ~ 1 (log) + 1 (flush) + (L-1)(T+1)/2 (compactions).
# Tiered LSM: WA ~ 2 + (L-1). Device write amplification (garbage collection) multiplies all of these.
rec, data, mem = 128, 1 << 40, 256 << 20
def levels(T): return max(1, math.ceil(math.log(data / mem, T)))
wa = {}
for page in (4096, 16384):
    for k in (1, 8):
        wa[f'B-tree, {page // 1024} KiB pages, {k} update(s) per page flush'] = 1 + page / rec / k
for T in (4, 10):
    L = levels(T); wa[f'Leveled LSM, T={T} ({L} levels)'] = 2 + (L - 1) * (T + 1) / 2
    wa[f'Tiered LSM, T={T} ({L} levels)'] = 2 + (L - 1)
OUT['wa'] = wa

# ---------------------------------------------------------------- 3. erasure codes, models
# Drives of 30 TB, annual failure rate 1.5%, independent failures. Repair rate: a failed drive's data is
# rebuilt by reading k surviving chunks per lost chunk. Rebuild time = capacity / (per-drive rebuild
# bandwidth x number of drives sharing the rebuild). Two settings: rebuild confined to the stripe's
# n drives, or declustered across a 1,000-drive pool at 200 MB/s per drive.
AFR, CAP = 0.015, 30e12
lam = -math.log(1 - AFR) / 8760          # failures per hour per drive
def mttdl_years(n, m, rebuild_h):
    # classic Markov approximation for an n-drive group tolerating m failures
    mu = 1 / rebuild_h; prod = 1.0
    for i in range(m + 1): prod *= (n - i) * lam
    return mu ** m / prod / 8760
schemes = [('3-way replication', 1, 2, 3), ('RS 6+3', 6, 3, 9), ('RS 10+4', 10, 4, 14), ('36+4', 36, 4, 40), ('146+4', 146, 4, 150)]
ec = []
for name, k, m, n in schemes:
    t_local = CAP / (200e6 * min(n - 1, 20)) / 3600          # stripe-local rebuild, at most 20 readers
    t_decl = CAP / (200e6 * 1000) / 3600 * k                 # declustered over 1,000 drives, k reads per chunk
    stripes_per_pb = 1e15 / (k * 1e9)                       # 1 GB chunks: stripes holding 1 PB of data
    ec.append(dict(name=name, k=k, m=m, overhead=(n - k) / k, repair_reads=k,
                   rebuild_local_h=t_local, rebuild_declustered_h=t_decl,
                   p_loss_per_pb_year_declustered=min(1.0, stripes_per_pb / mttdl_years(n, m, t_decl))))
OUT['ec'] = dict(afr=AFR, cap_tb=CAP / 1e12, rows=ec)

# ---------------------------------------------------------------- 4. media cost model (assumptions, rounded)
# Illustrative 2025-2026 prices and per-device bandwidths; real prices move a lot (DRAM rose sharply in
# late 2025). The point is the ratios, not the dollars.
media = [('DDR5 DRAM (64 GB RDIMM)', 64, 6.0, 38.4), ('HBM3e (per GPU, bundled)', 192, None, 8000),
         ('Enterprise TLC NVMe Gen5 (7.68 TB)', 7680, 0.10, 14.0), ('QLC NVMe (61.44 TB)', 61440, 0.07, 7.0),
         ('Nearline HDD (24 TB)', 24000, 0.015, 0.28)]
OUT['media'] = [dict(name=n, gb=g, usd_per_gb=p, gbs=b, usd_per_tb=None if p is None else p * 1000,
                     gbs_per_1000usd=None if p is None else b / (g * p) * 1000, gbs_per_tb=b / g * 1000) for n, g, p, b in media]

# ---------------------------------------------------------------- 5. index lookups on disaggregated memory
# B+tree over 1 billion 16-byte keys, 1 KiB nodes (fanout ~64), one-sided RDMA read 2.0 us, RPC 2.0 us +
# 1.5 us of memory-node CPU work, NIC message rate 100 M ops/s per compute node.
N, fan, node = 1e9, 64, 1024
depth = math.ceil(math.log(N / fan, fan)) + 1
internal_bytes = sum(N / fan / fan ** i for i in range(1, depth)) * node
rtt, cpu = 2.0, 1.5
OUT['lookup'] = dict(depth=depth, internal_gb=internal_bytes / 1e9, rows=[
    ('One-sided reads, no cache', depth * rtt, depth),
    ('One-sided, internal nodes cached on compute side', rtt, 1),
    ('RPC to memory node', rtt + cpu, 1),
    ('Learned model cached, one wider read', rtt + 0.3, 1),
    ('Hash index, one-sided', rtt, 1)])

# ---------------------------------------------------------------- 6. checkpoints and scans, arithmetic
# Training state ~16 bytes per parameter (BF16 weights, FP32 master copy, two Adam moments).
OUT['ckpt'] = [dict(params=p, tb=p * 16 / 1e12, gbs_30s=p * 16 / 30 / 1e9, gbs_300s=p * 16 / 300 / 1e9) for p in (8e9, 70e9, 405e9, 1e12)]
tiers = [('HBM3 (one H100)', 3350), ('DDR5, one socket', 400), ('PCIe 5.0 x16', 63), ('Eight Gen5 NVMe drives', 112), ('One 400G NIC', 50)]
OUT['scan'] = [dict(name=n, gbs=b, s_per_tb=1000 / b) for n, b in tiers]
json.dump(OUT, open(f'{HERE}/demo44_out.json', 'w'), indent=1)
print(json.dumps(OUT, indent=1)[:5000])
