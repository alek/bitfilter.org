# Demonstrations for article 4.06 (NYC creative computing map). Runs in about two minutes.
#   python3 scripts/demo54.py REPO_DIR [BOROUGHS_GEOJSON]
# BOROUGHS_GEOJSON is NYC Open Data's Borough Boundaries (gthc-hcne); it is simplified into demo54_boroughs.json.
# REPO_DIR holds treeless bare clones (git clone --bare --filter=tree:0) of the repositories listed in REPOS.
# 1. Commit history of creative-coding tools with New York roots (commits, active and first-time authors per year).
# 2. OpenAlex per-year counts of works mentioning scene vocabulary (no email sent; cached).
# 3. Approximate coordinates of venues from public addresses via Nominatim (cached, 1 request per second).
import os, sys, json, time, subprocess, urllib.request, urllib.parse, collections
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = f'{HERE}/demo54_out.json'
UA = {'User-Agent': 'bitfilter-zine-demo/1.0 (article research script)'}
def get(url):
    for k in range(4):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40))
        except Exception as e:
            if k == 3: raise
            time.sleep(3 * (k + 1))
res = {}
# 1. git
REPOS = [('processing/p5.js', 'p5.js'), ('processing/processing', 'Processing 1-3'), ('processing/processing4', 'Processing 4'),
         ('openframeworks/openFrameworks', 'openFrameworks'), ('ml5js/ml5-library', 'ml5.js (0.x)'), ('ml5js/ml5-next-gen', 'ml5.js (1.x)'),
         ('hydra-synth/hydra', 'Hydra'), ('CodingTrain/thecodingtrain.com', 'Coding Train site'), ('tidalcycles/Tidal', 'TidalCycles (comparison, not NYC)')]
if len(sys.argv) > 1:
    rd = sys.argv[1]; G = {}
    for repo, label in REPOS:
        d = f"{rd}/{repo.replace('/', '_')}.git"
        log = subprocess.run(['git', '-C', d, 'log', 'HEAD', '--no-merges', '--format=%ad|%ae|%an', '--date=format:%Y'], capture_output=True, text=True).stdout.split('\n')
        per = collections.defaultdict(lambda: {'commits': 0, 'authors': set()}); first = {}
        rows = [l.split('|', 2) for l in log if l]
        for y, e, n in reversed(rows):
            key = (n.strip().lower() if 'noreply' in e or 'users.noreply' in e else e.lower())
            if 'bot' in key and ('[bot]' in n or 'dependabot' in key): continue
            per[y]['commits'] += 1; per[y]['authors'].add(key); first.setdefault(key, y)
        newby = collections.Counter(first.values())
        years = sorted(per)
        cnt = collections.Counter(); 
        for y, e, nm in rows:
            k = (nm.strip().lower() if 'noreply' in e else e.lower())
            if 'bot' in k and ('[bot]' in nm or 'dependabot' in k): continue
            cnt[k] += 1
        tot = sum(cnt.values())
        G[label] = {'repo': repo, 'first_year': years[0], 'commits': sum(per[y]['commits'] for y in years), 'authors': len(first),
                    'top5_share': round(sum(v for _, v in cnt.most_common(5)) / tot, 3), 'single_commit_authors': sum(1 for v in cnt.values() if v == 1),
                    'by_year': {y: {'commits': per[y]['commits'], 'authors': len(per[y]['authors']), 'new_authors': newby.get(y, 0)} for y in years}}
        print(label, G[label]['first_year'], G[label]['commits'], 'commits', G[label]['authors'], 'authors')
    res['git'] = G
# 2. OpenAlex
CACHE = f'{HERE}/demo54_openalex.json'; C = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
PHRASES = ['creative coding', 'live coding', 'net art', 'new media art', 'hackerspace', 'makerspace', 'algorave', 'p5.js', 'openFrameworks', 'Processing language']
for p in PHRASES:
    q = p if p != 'Processing language' else 'Processing programming language'
    if p not in C:
        u = 'https://api.openalex.org/works?' + urllib.parse.urlencode({'filter': f'title_and_abstract.search:"{q}",publication_year:2000-2025', 'group_by': 'publication_year'})
        C[p] = {g['key']: g['count'] for g in get(u)['group_by']}; time.sleep(1)
json.dump(C, open(CACHE, 'w'), indent=1)
res['openalex'] = {'retrieved': 'December 15, 2026', 'counts': C}
# 3. venues
VCACHE = f'{HERE}/demo54_geo.json'; V = json.load(open(VCACHE)) if os.path.exists(VCACHE) else {}
VENUES = json.load(open(f'{HERE}/demo54_venues.json'))
for v in VENUES:
    if v['addr'] not in V:
        u = 'https://nominatim.openstreetmap.org/search?' + urllib.parse.urlencode({'q': v['addr'], 'format': 'json', 'limit': 1})
        r = get(u); V[v['addr']] = [float(r[0]['lat']), float(r[0]['lon'])] if r else None; time.sleep(1.1)
json.dump(V, open(VCACHE, 'w'), indent=1)
res['venues'] = [dict(v, latlon=V[v['addr']]) for v in VENUES]
miss = [v['name'] for v in res['venues'] if not v['latlon']]
print('venues', len(VENUES), 'missing', miss)
# 4. borough outlines (simplified) and point-in-polygon assignment of venues
BFILE = f'{HERE}/demo54_boroughs.json'
if len(sys.argv) > 2:
    gj = json.load(open(sys.argv[2])); B = {}
    for f in gj['features']:
        name = f['properties']['boroname']; polys = []
        coords = f['geometry']['coordinates'] if f['geometry']['type'] == 'MultiPolygon' else [f['geometry']['coordinates']]
        for poly in coords:
            ring = poly[0]
            if len(ring) < 40: continue
            step = max(1, len(ring) // 400); polys.append([[round(x, 5), round(y, 5)] for x, y in ring[::step]])
        B[name] = polys
    json.dump(B, open(BFILE, 'w'))
B = json.load(open(BFILE))
def inside(pt, ring):
    x, y = pt; c = False
    for i in range(len(ring)):
        x1, y1 = ring[i]; x2, y2 = ring[i - 1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c
for v in res['venues']:
    lat, lon = v['latlon']; v['borough'] = next((b for b, ps in B.items() if any(inside((lon, lat), r) for r in ps)), 'Manhattan (island)')
res['borough_counts'] = dict(collections.Counter(v['borough'] for v in res['venues']))
dt = [v for v in res['venues'] if 40.683 <= v['latlon'][0] <= 40.697 and -73.995 <= v['latlon'][1] <= -73.975]
res['downtown_brooklyn'] = [v['name'] for v in dt]
print(res['borough_counts'], len(dt), 'in Downtown Brooklyn box')
old = json.load(open(OUT)) if os.path.exists(OUT) else {}
old.update(res); json.dump(old, open(OUT, 'w'), indent=1)
