# Demonstration for article 7.01 (the New York underground and its scenes, 2024 to December 2026).
# 1. Attention curves: monthly English Wikipedia pageviews (Wikimedia REST API, user agents only), January 2020 to
#    November 2026, for the scene's people, media, places and artifacts that have articles. For each: peak month,
#    the share of all views that came in 2026, and the ratio of 2026's monthly average to the peak month, which
#    sorts artifacts into rising, holding and fading.
# 2. The map: the public places discussed in the article (scripts/demo86_places.py), geocoded with OpenStreetMap's
#    Nominatim at one request a second (cached), assigned to 2020 Neighborhood Tabulation Areas, and compared with
#    the venues of the two earlier bitfilter New York maps (4.10, scripts/demo58_geo.json; 5.10,
#    scripts/demo70_geo/venues_geo.json) to show how little this article overlaps with them.
# Downloads are cached in the git-ignored scripts/demo86_cache/. Output: scripts/demo86_out.json.
# Runs in about two minutes cold, a second warm. Usage: python3 scripts/demo86.py
import json, os, sys, time, urllib.parse, urllib.request, statistics, re
HERE = os.path.dirname(os.path.abspath(__file__)); CACHE = f'{HERE}/demo86_cache'; os.makedirs(CACHE, exist_ok=True)
sys.path.insert(0, HERE)
from demo86_places import PLACES
UA = {'User-Agent': 'bitfilter-research/1.0 (https://bitfilter.org; scene map and pageview analysis for a zine article)'}

def get(url, path):
    if os.path.exists(path): return json.load(open(path))
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r: d = json.load(r)
    except urllib.error.HTTPError as e:
        d = {'error': e.code}
    json.dump(d, open(path, 'w')); time.sleep(1.0)
    return d

# ---- 1. attention curves -------------------------------------------------------------------------------------------
ARTIFACTS = [  # (Wikipedia title, label, kind)
 ('Dimes_Square', 'Dimes Square', 'scene'), ('Red_Scare_(podcast)', 'Red Scare', 'media'),
 ('Anna_Khachiyan', 'Anna Khachiyan', 'person'), ('Dasha_Nekrasova', 'Dasha Nekrasova', 'person'),
 ('The_Adam_Friedland_Show', 'The Adam Friedland Show', 'media'), ('Throwing_Fits', 'Throwing Fits', 'media'),
 ('The_Drift_(magazine)', 'The Drift', 'media'), ('Heavy_Traffic_(magazine)', 'Heavy Traffic', 'media'),
 ('The_Drunken_Canal', 'The Drunken Canal', 'media'), ('Hell_Gate_NYC', 'Hell Gate', 'media'),
 ('Montez_Press_Radio', 'Montez Press Radio', 'media'), ('Archway_Editions', 'Archway Editions', 'media'),
 ('Indie_sleaze', 'Indie sleaze', 'scene'), ('Club_Kids', 'Club Kids', 'scene'),
 ('Geese_(band)', 'Geese', 'music'), ('Cameron_Winter', 'Cameron Winter', 'music'),
 ('Water_from_Your_Eyes', 'Water From Your Eyes', 'music'),
 ('Frost_Children', 'Frost Children', 'music'), ('Model/Actriz', 'Model/Actriz', 'music'),
 ('Bluestockings_(bookstore)', 'Bluestockings', 'place'),
 ('Zohran_Mamdani', 'Zohran Mamdani', 'politics'),
 ('Supreme_(brand)', 'Supreme', 'clothes'), ('Aimé_Leon_Dore', 'Aimé Leon Dore', 'clothes'),
 ('Eckhaus_Latta', 'Eckhaus Latta', 'clothes'),
 ('Elena_Velez', 'Elena Velez', 'clothes'),
]
START, END = '20200101', '20261130'
curves = {}
for title, label, kind in ARTIFACTS:
    u = ('https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia/all-access/user/'
         + urllib.parse.quote(title, safe='') + f'/monthly/{START}00/{END}00')
    d = get(u, f"{CACHE}/pv_{re.sub(r'[^A-Za-z0-9]+', '_', title)}.json")
    if 'items' not in d: print('no pageviews:', title, d); continue
    s = {it['timestamp'][:6]: it['views'] for it in d['items']}
    curves[title] = {'label': label, 'kind': kind, 'months': s}

def summarize(c):
    m = c['months']; ks = sorted(m); tot = sum(m.values())
    peak = max(ks, key=lambda k: m[k])
    y = lambda yr: [m[k] for k in ks if k.startswith(yr)]
    a26 = statistics.mean(y('2026')) if y('2026') else 0
    a24 = statistics.mean(y('2024')) if y('2024') else 0
    first = ks[0]
    r = a26 / m[peak] if m[peak] else 0
    trend = 'rising' if a24 and a26 > 1.5 * a24 else ('fading' if a24 and a26 < 0.67 * a24 else 'holding')
    if not a24: trend = 'new'
    return {'label': c['label'], 'kind': c['kind'], 'first': first, 'peak': peak, 'peak_views': m[peak],
            'avg2024': round(a24), 'avg2026': round(a26), 'share2026': round(sum(y('2026')) / tot, 3) if tot else 0,
            'ratio_to_peak': round(r, 3), 'trend': trend, 'total': tot}
att = {t: summarize(c) for t, c in curves.items()}

# ---- 2. the map --------------------------------------------------------------------------------------------------
G = f'{HERE}/demo70_geo'
NTA = json.load(open(f'{G}/nta.geojson'))['features']
def rings(geom):
    if geom['type'] == 'Polygon': return [geom['coordinates']]
    return geom['coordinates']
def inside(pt, poly):
    x, y = pt; ok = False
    for ring in poly[:1]:
        n = len(ring)
        for i in range(n):
            x1, y1 = ring[i][:2]; x2, y2 = ring[(i + 1) % n][:2]
            if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1 + 1e-15) + x1: ok = not ok
    return ok
def nta_of(lon, lat):
    for f in NTA:
        for poly in rings(f['geometry']):
            if inside((lon, lat), poly): return f['properties']['ntaname'], f['properties']['boroname']
    return None, None

geo = []
for name, cat, addr, status, note in PLACES:
    if re.match(r'^-?\d+\.\d+,-?\d+\.\d+$', addr):
        lat, lon = map(float, addr.split(',')); src = 'hand'
    else:
        q = addr + ', New York'
        d = get('https://nominatim.openstreetmap.org/search?' + urllib.parse.urlencode(
            dict(q=q, format='jsonv2', limit=1, viewbox='-74.27,40.93,-73.68,40.49', bounded=1, countrycodes='us')),
            f"{CACHE}/geo_{re.sub(r'[^A-Za-z0-9]+', '_', q)[:90]}.json")
        if not d or isinstance(d, dict): print('not geocoded:', name, addr); continue
        lat, lon = float(d[0]['lat']), float(d[0]['lon']); src = 'osm'
    nta, boro = nta_of(lon, lat)
    geo.append({'name': name, 'cat': cat, 'status': status, 'note': note, 'lat': lat, 'lon': lon, 'nta': nta, 'boro': boro, 'src': src})

# Overlap with the two earlier bitfilter New York maps, by normalized name.
def norm(s): return re.sub(r'[^a-z0-9]', '', s.lower().replace('&', 'and').replace('the ', ''))
prev58 = json.load(open(f'{HERE}/demo58_geo.json'))
names58 = {norm(v.get('name', k)) if isinstance(v, dict) else norm(k) for k, v in prev58.items()}
prev70 = json.load(open(f'{G}/venues_geo.json')); names70 = {norm(v['name']) for v in prev70}
prev_pts = [(v['lon'], v['lat']) for v in prev70 if v.get('lon')] + [(v['lon'], v['lat']) for v in prev58.values() if isinstance(v, dict) and v.get('lon')]
for g in geo: g['in_earlier'] = norm(g['name']) in names58 | names70

by = lambda k: {v: sum(1 for g in geo if g[k] == v) for v in sorted({g[k] for g in geo if g[k]})}
out = {'attention': att, 'curves': {t: c['months'] for t, c in curves.items()},
       'places': geo, 'by_boro': by('boro'), 'by_cat': by('cat'), 'by_nta': by('nta'),
       'overlap': sum(g['in_earlier'] for g in geo), 'n_places': len(geo), 'prev_points': prev_pts,
       'closed': [g['name'] for g in geo if g['status'].startswith(('closed', 'closing'))],
       'opened2026': [g['name'] for g in geo if g['status'] == 'opened 2026']}
# Figure orders: strips for artifacts with at least 300 views a month in 2026 and pageviews since 2022, in order of
# peak month; ratio bars for every artifact with a 2024 baseline, highest ratio first.
STRIPS = [t for t, a in att.items() if a['avg2026'] >= 300 and a['first'] <= '202201']
out['curve_order'] = sorted(STRIPS, key=lambda t: att[t]['peak'])
out['ratio_order'] = sorted([(t, a['avg2026'] / a['avg2024']) for t, a in att.items() if a['avg2024'] >= 100],
                            key=lambda x: -x[1])
json.dump(out, open(f'{HERE}/demo86_out.json', 'w'), indent=1, ensure_ascii=False)
print(len(geo), 'places;', 'overlap with earlier maps:', out['overlap']); print('by borough', out['by_boro'])
print('by category', out['by_cat'])
for t, a in sorted(att.items(), key=lambda x: -x[1]['avg2026']):
    print(f"{a['label']:26s} peak {a['peak']} {a['peak_views']:>8,}  avg24 {a['avg2024']:>7,}  avg26 {a['avg2026']:>7,}  2026 share {a['share2026']:.2f}  {a['trend']}")
