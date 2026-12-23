# Demonstrations for article 6.11 (the state of cybersecurity at the end of 2026). Defensive, public data only;
# downloads are cached in demo84_cache/ (git-ignored) and never committed.
#  1. CISA's Known Exploited Vulnerabilities (KEV) catalog: additions per year, vendor concentration, weakness classes
#     (memory-safety CWEs against injection, authentication and path traversal), edge and network appliances, known
#     ransomware use, and the delay from CVE publication (CVE Services API, cveawg.mitre.org) to KEV listing.
#  2. FIRST's Exploit Prediction Scoring System (EPSS) scores for the whole CVE corpus as of the run date: where the
#     KEV entries sit in the EPSS ranking, and how many KEV entries a defender would cover by working down the list.
# Run: python3 scripts/demo84.py  (about 5 minutes on first run; one metadata request per KEV CVE, 8 at a time).
import os, re, json, csv, gzip, time, math, statistics, collections, urllib.request
import concurrent.futures as cf
from datetime import date, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); C = os.path.join(HERE, 'demo84_cache'); os.makedirs(C, exist_ok=True)
OUT = os.path.join(HERE, 'demo84_out.json'); T0 = time.time()
UA = {'User-Agent': 'bitfilter-research-demo/1.0 (+https://bitfilter.org/)'}

def get(url, path, timeout=120):
    if not os.path.exists(path):
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout) as f: open(path, 'wb').write(f.read())
    return path

# ------------------------------------------------------------------ 1. KEV
kev = json.load(open(get('https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json', f'{C}/kev.json')))
V = kev['vulnerabilities']

def cve_meta(cid):
    p = os.path.join(C, 'cve', cid + '.json')
    if os.path.exists(p): return cid, json.load(open(p))
    m = None
    for k in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(f'https://cveawg.mitre.org/api/cve/{cid}', headers=UA), timeout=30) as f:
                m = json.load(f)['cveMetadata']; break
        except Exception as e: m = {'error': type(e).__name__}; time.sleep(2 * (k + 1))
    json.dump(m, open(p, 'w')); return cid, m
os.makedirs(os.path.join(C, 'cve'), exist_ok=True)
with cf.ThreadPoolExecutor(8) as ex: META = dict(ex.map(cve_meta, [v['cveID'] for v in V]))

MEM = {'CWE-787', 'CWE-416', 'CWE-119', 'CWE-125', 'CWE-122', 'CWE-121', 'CWE-120', 'CWE-190', 'CWE-191', 'CWE-415',
       'CWE-476', 'CWE-843', 'CWE-824', 'CWE-823', 'CWE-822', 'CWE-680', 'CWE-1284', 'CWE-129', 'CWE-131', 'CWE-908', 'CWE-401', 'CWE-763', 'CWE-762'}
INJ = {'CWE-78', 'CWE-77', 'CWE-94', 'CWE-89', 'CWE-917', 'CWE-1336', 'CWE-74', 'CWE-95', 'CWE-470', 'CWE-502', 'CWE-79', 'CWE-611', 'CWE-918'}
AUTH = {'CWE-287', 'CWE-288', 'CWE-306', 'CWE-284', 'CWE-285', 'CWE-862', 'CWE-863', 'CWE-639', 'CWE-798', 'CWE-269', 'CWE-290', 'CWE-305', 'CWE-1390', 'CWE-640', 'CWE-266'}
PATH = {'CWE-22', 'CWE-23', 'CWE-35', 'CWE-36', 'CWE-73', 'CWE-434', 'CWE-552', 'CWE-59'}
def wclass(cwes):
    s = set(cwes or [])
    for name, S in (('memory', MEM), ('injection', INJ), ('auth', AUTH), ('path/file', PATH)):
        if s & S: return name
    return 'other' if s and s != {'NVD-CWE-noinfo'} and s != {'NVD-CWE-Other'} else 'unknown'

# Edge and network appliances: the product classes exposed at the network edge (VPN, firewall, gateway, load balancer,
# remote access, file transfer appliances). Classified by vendor and product keywords; a heuristic, stated as such.
EDGE_VENDORS = {'Fortinet', 'Ivanti', 'Palo Alto Networks', 'Citrix', 'SonicWall', 'F5', 'Juniper', 'Check Point', 'Zyxel',
    'Pulse Secure', 'Array Networks', 'Sophos', 'WatchGuard', 'Barracuda Networks', 'DrayTek', 'Progress', 'Cleo', 'Accellion',
    'SolarWinds', 'Netgear', 'D-Link', 'TP-Link', 'MikroTik', 'Tenda', 'Linksys', 'QNAP', 'Synology', 'BeyondTrust', 'CrushFTP', 'Fortra', 'Versa', 'Commvault'}
EDGE_WORDS = re.compile(r'VPN|Firewall|FortiOS|FortiGate|FortiProxy|FortiWeb|FortiManager|PAN-OS|NetScaler|ADC|Gateway|Connect Secure|Policy Secure|BIG-IP|ASA|Firepower|IOS XE|Adaptive Security|Router|SMA|Edge|Load Balanc|Secure Access|MOVEit|GoAnywhere|File Transfer|Remote Access|NAS|Endpoint Manager Mobile|EPMM|Junos|SSL', re.I)
def is_edge(v):
    p = v['product']
    if EDGE_WORDS.search(p): return True
    return v['vendorProject'] in EDGE_VENDORS and not re.search(r'Windows|Office|Chrome|Exchange', p)

def days(a, b): return (date.fromisoformat(b[:10]) - date.fromisoformat(a[:10])).days
rows = []
for v in V:
    m = META.get(v['cveID']) or {}
    pub = m.get('datePublished')
    rows.append({'cve': v['cveID'], 'vendor': v['vendorProject'], 'product': v['product'], 'added': v['dateAdded'],
        'year': int(v['dateAdded'][:4]), 'cve_year': int(v['cveID'].split('-')[1]), 'pub': pub,
        'lag': days(pub, v['dateAdded']) if pub else None, 'class': wclass(v.get('cwes')),
        'edge': is_edge(v), 'ransom': v.get('knownRansomwareCampaignUse') == 'Known', 'cwes': v.get('cwes') or []})
years = sorted({r['year'] for r in rows})
def q(xs, p):
    xs = sorted(xs); return xs[min(len(xs) - 1, int(p * len(xs)))] if xs else None
per_year = {}
for y in years:
    R = [r for r in rows if r['year'] == y]
    lags = [r['lag'] for r in R if r['lag'] is not None]
    fresh = [r for r in R if r['pub'] and int(r['pub'][:4]) == y]   # CVE published the same year it was listed
    fl = [r['lag'] for r in fresh]
    per_year[y] = {'n': len(R), 'same_year': len(fresh), 'old5': sum(1 for r in R if r['pub'] and y - int(r['pub'][:4]) >= 5),
        'median_lag_fresh': statistics.median(fl) if fl else None, 'within7_fresh': sum(1 for x in fl if x <= 7),
        'within0_fresh': sum(1 for x in fl if x <= 0), 'p75_lag_fresh': q(fl, 0.75),
        'edge': sum(r['edge'] for r in R), 'ransom': sum(r['ransom'] for r in R),
        'classes': dict(collections.Counter(r['class'] for r in R)), 'vendors': len({r['vendor'] for r in R}),
        'microsoft': sum(r['vendor'] == 'Microsoft' for r in R)}
vend = collections.Counter(r['vendor'] for r in rows)
N = len(rows); hhi = sum((c / N) ** 2 for c in vend.values())
top10 = vend.most_common(10)
# the same concentration, for listings since 2024
recent = [r for r in rows if r['year'] >= 2024]; vr = collections.Counter(r['vendor'] for r in recent)
cw = collections.Counter(c for r in rows for c in r['cwes'])
edge_products = collections.Counter(f"{r['vendor']} {r['product']}" for r in rows if r['edge'] and r['year'] >= 2024)
lag_all = [r['lag'] for r in rows if r['lag'] is not None and r['year'] >= 2023]
out = {'kev': {'catalog_version': kev['catalogVersion'], 'count': N, 'per_year': per_year,
    'vendors': len(vend), 'top10': top10, 'top10_share': sum(c for _, c in top10) / N, 'hhi': hhi,
    'top10_recent': vr.most_common(10), 'recent_n': len(recent), 'top10_recent_share': sum(c for _, c in vr.most_common(10)) / len(recent),
    'top_cwes': cw.most_common(15), 'edge_products_recent': edge_products.most_common(15),
    'meta_missing': sum(1 for r in rows if not r['pub']),
    'lag_2023plus': {'n': len(lag_all), 'neg_or_zero': sum(1 for x in lag_all if x <= 0), 'le7': sum(1 for x in lag_all if x <= 7),
                     'le30': sum(1 for x in lag_all if x <= 30), 'gt365': sum(1 for x in lag_all if x > 365), 'median': statistics.median(lag_all)},
    'ransom_total': sum(r['ransom'] for r in rows), 'edge_total': sum(r['edge'] for r in rows)}}
# Lag samples for the figure: (listing year, lag in days) for CVEs listed in 2022-2026 and published within 3 years.
out['kev']['lag_points'] = [(r['year'], r['lag']) for r in rows if r['lag'] is not None and r['year'] >= 2022]

# ------------------------------------------------------------------ 2. EPSS
ep = get('https://epss.empiricalsecurity.com/epss_scores-current.csv.gz', f'{C}/epss_current.csv.gz')
E = {}; model = ''
with gzip.open(ep, 'rt') as f:
    first = f.readline(); model = first.strip()
    for row in csv.DictReader(f): E[row['cve']] = (float(row['epss']), float(row['percentile']))
ranked = sorted(E.items(), key=lambda kv: -kv[1][0]); rank = {c: i for i, (c, _) in enumerate(ranked)}
kevset = {r['cve'] for r in rows}
inE = [c for c in kevset if c in E]
def covered(frac): k = int(frac * len(ranked)); return sum(1 for c in inE if rank[c] < k)
k26 = [r['cve'] for r in rows if r['year'] == 2026 and r['cve'] in E]
out['epss'] = {'model_line': model, 'n_cves': len(E), 'kev_in_epss': len(inE),
    'coverage': {str(f): covered(f) for f in (0.001, 0.005, 0.01, 0.02, 0.05, 0.10, 0.25)},
    'kev_median_pct': statistics.median(E[c][1] for c in inE),
    'kev_below_p50': sum(1 for c in inE if E[c][1] < 0.5),
    'kev2026_n': len(k26), 'kev2026_top1': sum(1 for c in k26 if rank[c] < int(0.01 * len(ranked))),
    'over_0_1': sum(1 for _, (s, _) in ranked if s >= 0.1), 'over_0_5': sum(1 for _, (s, _) in ranked if s >= 0.5),
    'expected_exploited_sum': sum(s for _, (s, _) in ranked),
    'curve': [(round(i / len(ranked), 5), sum(1 for c in inE if rank[c] < i)) for i in [int(len(ranked) * x) for x in [j / 200 for j in range(0, 41)]]]}
out['seconds'] = time.time() - T0; out['run_date'] = datetime.utcnow().strftime('%Y-%m-%d')
json.dump(out, open(OUT, 'w'), indent=1)
k = out['kev']
print('KEV', k['count'], 'entries,', k['vendors'], 'vendors; top10 share %.2f; HHI %.3f; metadata missing %d' % (k['top10_share'], k['hhi'], k['meta_missing']))
for y in years: print(y, per_year[y])
print('top10', k['top10']); print('recent top10', k['top10_recent'], '%.2f' % k['top10_recent_share'])
print('cwes', k['top_cwes']); print('edge recent', k['edge_products_recent']); print('lag', k['lag_2023plus'])
print('ransom', k['ransom_total'], 'edge', k['edge_total'])
e = dict(out['epss']); e.pop('curve'); print('EPSS', e)
print('seconds', round(out['seconds']))
