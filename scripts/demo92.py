# Demonstration for article 7.07 (GPU security, December 2026). Defensive measurements only: no attack is attempted.
#   kev   GPU-stack entries in CISA's Known Exploited Vulnerabilities catalog (the copy cached for 6.11 in
#         scripts/demo84_cache/kev.json, version 2026.12.22), hand-classified by layer
#   nvd   GPU-related CVEs per year and weakness class from the NVD 2.0 API (phrase searches, approximate)
#   mps   the cost of three defensive practices on the Apple M4 GPU through torch.mps: zero-filling buffers,
#         bounds checks in a compute shader, and zeroing threadgroup (local) memory at kernel start, the
#         mitigation proposed for LeftoverLocals. The unchecked variants are only ever given in-range indices,
#         and no kernel reads memory it has not written. The measurements run three times (trials).
# Usage: python3 scripts/demo92.py [kev] [nvd] [mps]   (torch with MPS: the Xcode python3 on this machine)
# Output: scripts/demo92_out.json (merged per section); downloads cached in the git-ignored scripts/demo92_cache/.
import json, os, sys, time, re, statistics as st, urllib.request, urllib.parse, collections, platform, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = f'{HERE}/demo92_cache'; os.makedirs(CACHE, exist_ok=True)
OUT = f'{HERE}/demo92_out.json'
R = json.load(open(OUT)) if os.path.exists(OUT) else {}
UA = {'User-Agent': 'bitfilter-research/1.0 (https://bitfilter.org)'}
WANT = set(sys.argv[1:]) or {'kev', 'nvd', 'mps'}

# ---- KEV: hand classification of every GPU-stack entry (checked against each shortDescription) ----
LAYERS = {
 'Mobile GPU kernel drivers': ['CVE-2021-28663', 'CVE-2021-28664', 'CVE-2021-29256', 'CVE-2022-22706', 'CVE-2022-38181',
     'CVE-2023-26083', 'CVE-2023-4211', 'CVE-2024-4610',                       # Arm Mali
     'CVE-2021-25369', 'CVE-2021-25370',                                         # Samsung code on Mali devices
     'CVE-2021-1905', 'CVE-2021-1906', 'CVE-2023-33106', 'CVE-2023-33107', 'CVE-2025-21479', 'CVE-2025-21480',
     'CVE-2025-27038',                                                           # Qualcomm Adreno / graphics
     'CVE-2021-30900', 'CVE-2022-32793'],                                        # Apple GPU drivers
 'Apple display and surface drivers': ['CVE-2021-30807', 'CVE-2022-22587', 'CVE-2023-28206'],
 'Browser GPU and graphics stack': ['CVE-2021-30554', 'CVE-2022-4135', 'CVE-2022-26486', 'CVE-2023-2136', 'CVE-2023-6345',
     'CVE-2024-3157', 'CVE-2025-6558', 'CVE-2025-14174', 'CVE-2026-3909', 'CVE-2026-5281'],
 'Windows graphics kernel and compositor': ['CVE-2018-8405', 'CVE-2018-8406', 'CVE-2021-33739', 'CVE-2023-36033',
     'CVE-2024-30051', 'CVE-2025-30400'],
 'Virtualized GPU (Hyper-V RemoteFX)': ['CVE-2020-1040'],
 'GPU cluster management software': ['CVE-2026-102895'],
 'GPU vendor utility drivers': ['CVE-2018-19320', 'CVE-2018-19321', 'CVE-2018-19322', 'CVE-2018-19323'],
}
def weakness(desc):
    d = desc.lower()
    for k, lab in (('use-after-free', 'use after free'), ('use after free', 'use after free'), ('out-of-bounds', 'out of bounds'),
                   ('out of bounds', 'out of bounds'), ('buffer overflow', 'out of bounds'), ('integer overflow', 'integer overflow'),
                   ('out-of-range pointer', 'out of bounds'), ('authorization', 'authorization / access control'),
                   ('access control', 'authorization / access control'), ('write access to read-only', 'authorization / access control'),
                   ('information disclosure', 'information disclosure'), ('input validation', 'input validation'),
                   ('memory corruption', 'memory corruption (unspecified)'), ('privilege', 'unspecified'), ('error condition', 'error handling')):
        if k in d: return lab
    return 'unspecified'

def kev():
    k = json.load(open(f'{HERE}/demo84_cache/kev.json'))
    by = {v['cveID']: v for v in k['vulnerabilities']}
    rows = []
    for layer, ids in LAYERS.items():
        for c in ids:
            v = by[c]
            rows.append({'cve': c, 'layer': layer, 'vendor': v['vendorProject'], 'product': v['product'], 'added': v['dateAdded'],
                         'weakness': weakness(v['shortDescription'] + ' ' + v['vulnerabilityName']),
                         'ransomware': v.get('knownRansomwareCampaignUse', '')})
    vendors = collections.Counter(v['vendorProject'] for v in k['vulnerabilities'])
    return {'catalog_version': k['catalogVersion'], 'total': len(by), 'rows': rows,
            'by_layer': collections.Counter(r['layer'] for r in rows), 'by_weakness': collections.Counter(r['weakness'] for r in rows),
            'by_year_added': collections.Counter(r['added'][:4] for r in rows),
            'vendor_totals': {v: vendors.get(v, 0) for v in ('NVIDIA', 'AMD', 'Intel', 'Imagination Technologies', 'Arm', 'Qualcomm')}}

# ---- NVD: phrase searches ----
QUERIES = {   # name: (exact phrase sent to NVD, regular expression the description must also match)
 'NVIDIA GPU display driver': ('GPU Display Driver', r'NVIDIA'),
 'NVIDIA vGPU software': ('vGPU', r'NVIDIA'),
 'NVIDIA Container Toolkit': ('NVIDIA Container Toolkit', r'.'),
 'Arm Mali GPU kernel driver': ('GPU Kernel Driver', r'Arm|Mali|Bifrost|Valhall'),
 'Intel graphics drivers': ('Intel(R) Graphics', r'.'),
 'AMD graphics drivers': ('Graphics Driver', r'\bAMD\b'),
}
def nvd_get(phrase):
    f = f'{CACHE}/nvd_' + re.sub(r'\W+', '_', phrase) + '.json'
    if os.path.exists(f): return json.load(open(f))
    out, start = [], 0
    while True:
        q = urllib.parse.urlencode({'keywordSearch': phrase, 'keywordExactMatch': '', 'resultsPerPage': 2000, 'startIndex': start})
        d = json.load(urllib.request.urlopen(urllib.request.Request('https://services.nvd.nist.gov/rest/json/cves/2.0?' + q, headers=UA), timeout=120))
        out += d['vulnerabilities']; start += d['resultsPerPage']; time.sleep(7)
        if start >= d['totalResults']: break
    json.dump(out, open(f, 'w')); return out
CWE_GROUP = {'CWE-787': 'out-of-bounds write', 'CWE-125': 'out-of-bounds read', 'CWE-119': 'memory bounds (generic)',
             'CWE-120': 'memory bounds (generic)', 'CWE-129': 'improper index validation', 'CWE-416': 'use after free',
             'CWE-476': 'null dereference', 'CWE-190': 'integer overflow', 'CWE-191': 'integer overflow', 'CWE-20': 'input validation',
             'CWE-367': 'race / TOCTOU', 'CWE-362': 'race / TOCTOU', 'CWE-284': 'access control', 'CWE-285': 'access control',
             'CWE-269': 'access control', 'CWE-264': 'access control', 'CWE-732': 'access control', 'CWE-863': 'access control',
             'CWE-862': 'access control', 'CWE-200': 'information exposure', 'CWE-908': 'uninitialized resource',
             'CWE-909': 'uninitialized resource', 'CWE-457': 'uninitialized resource', 'CWE-401': 'resource leak / DoS',
             'CWE-400': 'resource leak / DoS', 'CWE-770': 'resource leak / DoS', 'CWE-822': 'untrusted pointer dereference',
             'CWE-823': 'untrusted pointer dereference', 'CWE-824': 'untrusted pointer dereference', 'CWE-59': 'link following',
             'CWE-427': 'search path', 'CWE-426': 'search path', 'CWE-78': 'injection', 'CWE-77': 'injection', 'CWE-94': 'injection'}
def nvd():
    res = {}
    for name, (phrase, must) in QUERIES.items():
        vs = [x for x in nvd_get(phrase) if re.search(must, x['cve']['descriptions'][0]['value'])]
        years = collections.Counter(); cwes = collections.Counter(); grp = collections.Counter(); sev = collections.Counter()
        for x in vs:
            c = x['cve']; years[c['published'][:4]] += 1
            ids = sorted({d['value'] for w in c.get('weaknesses', []) for d in w['description'] if d['value'].startswith('CWE-')})
            for i in ids: cwes[i] += 1
            g = sorted({CWE_GROUP.get(i, 'other') for i in ids}) or ['no CWE']
            for i in g: grp[i] += 1
            m = c.get('metrics', {}); s = None
            for key in ('cvssMetricV31', 'cvssMetricV30'):
                if m.get(key): s = m[key][0]['cvssData']['baseSeverity']; break
            sev[s or 'none'] += 1
        res[name] = {'phrase': phrase, 'n': len(vs), 'years': dict(sorted(years.items())), 'top_cwe': cwes.most_common(8),
                     'groups': grp.most_common(), 'severity': dict(sev)}
    return res

# ---- MPS measurements ----
SHADERS = r'''
#include <metal_stdlib>
using namespace metal;
kernel void gather_raw(device const float* src [[buffer(0)]], device const int* idx [[buffer(1)]], device float* out [[buffer(2)]],
                       constant uint& n [[buffer(3)]], uint i [[thread_position_in_grid]]) { out[i] = src[idx[i]]; }
kernel void gather_chk(device const float* src [[buffer(0)]], device const int* idx [[buffer(1)]], device float* out [[buffer(2)]],
                       constant uint& n [[buffer(3)]], uint i [[thread_position_in_grid]]) {
  uint j = (uint)idx[i]; out[i] = j < n ? src[j] : 0.0f; }
kernel void gather_clamp(device const float* src [[buffer(0)]], device const int* idx [[buffer(1)]], device float* out [[buffer(2)]],
                       constant uint& n [[buffer(3)]], uint i [[thread_position_in_grid]]) {
  out[i] = src[min((uint)idx[i], n - 1)]; }
kernel void chase_raw(device const int* nxt [[buffer(0)]], device int* out [[buffer(1)]], constant uint& n [[buffer(2)]],
                      constant uint& steps [[buffer(3)]], uint i [[thread_position_in_grid]]) {
  int p = (int)(i % n); for (uint s = 0; s < steps; s++) p = nxt[p]; out[i] = p; }
kernel void chase_chk(device const int* nxt [[buffer(0)]], device int* out [[buffer(1)]], constant uint& n [[buffer(2)]],
                      constant uint& steps [[buffer(3)]], uint i [[thread_position_in_grid]]) {
  int p = (int)(i % n); for (uint s = 0; s < steps; s++) { uint q = (uint)p; p = q < n ? nxt[q] : 0; } out[i] = p; }
kernel void tg_raw(device const float* src [[buffer(0)]], device float* out [[buffer(1)]], constant uint& reps [[buffer(2)]],
                   uint i [[thread_position_in_grid]], uint t [[thread_position_in_threadgroup]], uint g [[threadgroup_position_in_grid]]) {
  threadgroup float buf[8192];
  for (uint k = t; k < 8192; k += 256) buf[k] = src[(g * 8192 + k) & 0xFFFFF];
  threadgroup_barrier(mem_flags::mem_threadgroup);
  float a = 0; for (uint r = 0; r < reps; r++) a += buf[(t * 31 + r * 17) & 8191];
  out[i] = a; }
kernel void tg_zero(device const float* src [[buffer(0)]], device float* out [[buffer(1)]], constant uint& reps [[buffer(2)]],
                    uint i [[thread_position_in_grid]], uint t [[thread_position_in_threadgroup]], uint g [[threadgroup_position_in_grid]]) {
  threadgroup float buf[8192];
  for (uint k = t; k < 8192; k += 256) buf[k] = 0.0f;
  threadgroup_barrier(mem_flags::mem_threadgroup);
  for (uint k = t; k < 8192; k += 256) buf[k] = src[(g * 8192 + k) & 0xFFFFF];
  threadgroup_barrier(mem_flags::mem_threadgroup);
  float a = 0; for (uint r = 0; r < reps; r++) a += buf[(t * 31 + r * 17) & 8191];
  out[i] = a; }
'''
def mps():
    import torch
    assert torch.backends.mps.is_available()
    lib = torch.mps.compile_shader(SHADERS)
    sync = torch.mps.synchronize
    def best(fn, reps=15, inner=1):
        fn(); sync(); ts = []
        for _ in range(reps):
            t0 = time.perf_counter()
            for _ in range(inner): fn()
            sync(); ts.append((time.perf_counter() - t0) / inner)
        return min(ts), st.median(ts)
    out = {'torch': torch.__version__, 'machine': platform.machine(),
           'chip': subprocess.run(['sysctl', '-n', 'machdep.cpu.brand_string'], capture_output=True, text=True).stdout.strip(),
           'load_start': os.getloadavg()[0]}
    # 1. zero-fill versus no fill, versus one read-modify-write pass over the same buffer
    zf = []
    for mb in (16, 64, 256, 1024):
        n = mb * 2**20 // 4
        x = torch.empty(n, device='mps'); x.fill_(1.0); sync()
        t_empty = best(lambda: torch.empty(n, device='mps'))
        t_zero = best(lambda: x.zero_())
        t_rw = best(lambda: x.mul_(1.0000001))
        zf.append({'MB': mb, 'empty_s': t_empty[0], 'zero_s': t_zero[0], 'zero_med_s': t_zero[1], 'rw_s': t_rw[0],
                   'zero_GBps': mb / 1024 / t_zero[0], 'rw_GBps': 2 * mb / 1024 / t_rw[0]})
        del x; torch.mps.empty_cache()
    out['zero_fill'] = zf
    # 2. bounds checks: random gather (memory bound) and dependent pointer chase (latency bound)
    gb = []
    for n_src in (2**16, 2**24):
        src = torch.rand(n_src, device='mps'); m = 2**24
        idx = torch.randint(0, n_src, (m,), device='mps', dtype=torch.int32); o = torch.empty(m, device='mps')
        r = {'n_src': n_src, 'threads': m}
        for k in ('gather_raw', 'gather_chk', 'gather_clamp'):
            f = getattr(lib, k); r[k] = best(lambda: f(src, idx, o, n_src, threads=m))[0]
        ref = src[idx.long()]; lib.gather_chk(src, idx, o, n_src, threads=m); sync()
        r['check_ok'] = bool(torch.equal(o, ref))
        gb.append(r)
    out['gather'] = gb
    ch = []
    for n in (2**12, 2**22):
        perm = torch.randperm(n, device='mps').to(torch.int32); o = torch.empty(2**16, device='mps', dtype=torch.int32)
        r = {'n': n, 'threads': 2**16, 'steps': 256}
        for k in ('chase_raw', 'chase_chk'):
            f = getattr(lib, k); r[k] = best(lambda: f(perm, o, n, 256, threads=2**16))[0]
        ch.append(r)
    out['chase'] = ch
    # 3. zeroing threadgroup memory (32 KB per group of 256 threads) at kernel start, for several amounts of work after it
    tg = []
    src = torch.rand(2**20, device='mps'); groups = 4096; o = torch.empty(groups * 256, device='mps')
    for reps in (16, 64, 256, 1024):
        r = {'reps': reps, 'groups': groups, 'tg_bytes': 32768}
        for k in ('tg_raw', 'tg_zero'):
            f = getattr(lib, k); r[k] = best(lambda: f(src, o, reps, threads=groups * 256, group_size=256))[0]
        tg.append(r)
    out['threadgroup'] = tg
    out['load_end'] = os.getloadavg()[0]
    return out

t0 = time.time()
if 'kev' in WANT: R['kev'] = kev(); print('kev', R['kev']['by_layer'], R['kev']['vendor_totals'])
if 'nvd' in WANT: R['nvd'] = nvd(); print('nvd', {k: v['n'] for k, v in R['nvd'].items()})
if 'mps' in WANT:
    R['mps_trials'] = [mps() for _ in range(3)]; R.pop('mps', None)
    for t in R['mps_trials']: print(t['zero_fill'][-1]['zero_GBps'], [(r['gather_chk'] / r['gather_raw']) for r in t['gather']], [(r['chase_chk'] / r['chase_raw']) for r in t['chase']], [(r['tg_zero'] / r['tg_raw']) for r in t['threadgroup']])
R.setdefault('runs', []).append({'sections': sorted(WANT), 'seconds': round(time.time() - t0, 1), 'when': time.strftime('%Y-%m-%d %H:%M')})
json.dump(R, open(OUT, 'w'), indent=1, default=lambda o: dict(o))
