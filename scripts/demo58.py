# Demonstration for article 4.10 (New York avant-garde map): python3 scripts/demo58.py
# 1. Geocodes the venues on the map with OpenStreetMap's Nominatim (cached in demo58_geo.json, seeded from demo54_geo.json),
#    assigns boroughs with NYC Open Data's Borough Boundaries (demo54_boroughs.json) and counts clusters.
# 2. Collects the opening and closing years used in the lifespans chart (each with the source cited in the article).
# Writes scripts/demo58_out.json. Runs in under two minutes on a cold cache, seconds afterwards.
import os, json, time, math, urllib.request, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__))
UA = {'User-Agent': 'bitfilter-zine-demo/1.0 (article research script)'}
def get(url):
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30))

# kind: theater, dance, music, club, art, film, word, crossover; status as of December 2026.
VENUES = [
 ('La MaMa', 'theater', 'active', '66 East 4th Street, New York, NY'),
 ('Performance Space New York', 'theater', 'active', '150 First Avenue, New York, NY'),
 ('The Performing Garage (Wooster Group)', 'theater', 'active', '33 Wooster Street, New York, NY'),
 ('Soho Rep', 'theater', 'active', '46 Walker Street, New York, NY'),
 ('HERE', 'theater', 'active', '145 Avenue of the Americas, New York, NY'),
 ('Abrons Arts Center', 'theater', 'active', '466 Grand Street, New York, NY'),
 ('Dixon Place', 'theater', 'active', '161 Chrystie Street, New York, NY'),
 ('The Bushwick Starr', 'theater', 'active', '419 Eldert Street, Brooklyn, NY'),
 ("St. Ann's Warehouse", 'theater', 'active', '45 Water Street, Brooklyn, NY'),
 ('Danspace Project', 'dance', 'active', '131 East 10th Street, New York, NY'),
 ('Movement Research at Judson Church', 'dance', 'active', '55 Washington Square South, New York, NY'),
 ('New York Live Arts', 'dance', 'active', '219 West 19th Street, New York, NY'),
 ('The Kitchen (at Westbeth)', 'dance', 'moved', '55 Bethune Street, New York, NY'),
 ('The Stone at the New School', 'music', 'active', '55 West 13th Street, New York, NY'),
 ('Blank Forms (151 Lafayette)', 'music', 'moved', '151 Lafayette Street, New York, NY'),
 ('Roulette', 'music', 'active', '509 Atlantic Avenue, Brooklyn, NY'),
 ('ISSUE Project Room', 'music', 'active', '22 Boerum Place, Brooklyn, NY'),
 ('BAM', 'music', 'active', '30 Lafayette Avenue, Brooklyn, NY'),
 ('Public Records', 'club', 'active', '233 Butler Street, Brooklyn, NY'),
 ('Elsewhere', 'club', 'active', '599 Johnson Avenue, Brooklyn, NY'),
 ('Bossa Nova Civic Club', 'club', 'active', '1271 Myrtle Avenue, Brooklyn, NY'),
 ('Nowadays', 'club', 'active', '56-06 Cooper Avenue, Queens, NY'),
 ('Knockdown Center', 'club', 'active', '52-19 Flushing Avenue, Queens, NY'),
 ('Saint Vitus', 'club', 'closed', '1120 Manhattan Avenue, Brooklyn, NY'),
 ('TBA', 'club', 'closed', '395 Wythe Avenue, Brooklyn, NY'),
 ('Black Flamingo', 'club', 'closed', '168 Borinquen Place, Brooklyn, NY'),
 ('Artists Space', 'art', 'active', '80 White Street, New York, NY'),
 ('White Columns', 'art', 'active', '91 Horatio Street, New York, NY'),
 ('Participant Inc', 'art', 'active', '253 East Houston Street, New York, NY'),
 ('Swiss Institute (250 Bowery from 2027)', 'art', 'moved', '250 Bowery, New York, NY'),
 ('New Museum', 'art', 'active', '235 Bowery, New York, NY'),
 ('Whitney Museum', 'art', 'active', '99 Gansevoort Street, New York, NY'),
 ('MoMA PS1', 'art', 'active', '22-25 Jackson Avenue, Queens, NY'),
 ('Brooklyn Museum', 'art', 'active', '200 Eastern Parkway, Brooklyn, NY'),
 ('Anthology Film Archives', 'film', 'active', '32 Second Avenue, New York, NY'),
 ('Light Industry', 'film', 'active', '361 Stagg Street, Brooklyn, NY'),
 ('Spectacle Theater', 'film', 'active', '124 South 3rd Street, Brooklyn, NY'),
 ('Metrograph', 'film', 'active', '7 Ludlow Street, New York, NY'),
 ('The Poetry Project', 'word', 'active', '131 East 10th Street, New York, NY'),
 ('Printed Matter', 'word', 'active', '231 11th Avenue, New York, NY'),
 ('The Shed', 'crossover', 'active', '545 West 30th Street, New York, NY'),
 ('Park Avenue Armory', 'crossover', 'active', '643 Park Avenue, New York, NY'),
 ('Little Island', 'crossover', 'active', 'Little Island, New York, NY'),
 ('Lincoln Center', 'crossover', 'active', '10 Lincoln Center Plaza, New York, NY'),
 ('Pioneer Works', 'music', 'active', '159 Pioneer Street, Brooklyn, NY'),
]

# Opening and closing years for the lifespans chart, each stated in a source linked in the article.
# end None = still operating in December 2026; 'moved' marks a change of home.
LIFESPANS = [
 ('Sperone Westwater', 1975, 2025), ('Light Industry', 2008, None), ('Spectacle Theater', 2010, None),
 ('Clearing (New York)', 2011, 2025), ('Saint Vitus', 2011, 2024), ('Sleep No More (New York)', 2011, 2025),
 ('Venus Over Manhattan', 2012, 2025), ('JTT', 2012, 2023), ('Prototype festival', 2013, None), ('TBA', 2013, 2025),
 ('Black Flamingo', 2015, 2025), ('Blank Forms', 2016, None), ('The Stone at the New School', 2018, None),
 ('The Shed', 2019, None), ('Public Records', 2019, None), ('Little Island', 2021, None),
 ('The Kitchen at Westbeth (temporary)', 2022, None), ('Stephen Friedman (Tribeca)', 2023, 2026),
 ('Under the Radar (independent)', 2024, None), ('Bushwick Starr (Eldert St.)', 2024, None), ('Life and Trust', 2024, 2025)]

res = {'retrieved': 'December 15, 2026'}
CACHE = f'{HERE}/demo58_geo.json'
V = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
seed = json.load(open(f'{HERE}/demo54_geo.json'))
for name, kind, status, addr in VENUES:
    if addr in V: continue
    if addr in seed: V[addr] = seed[addr]; continue
    r = get('https://nominatim.openstreetmap.org/search?' + urllib.parse.urlencode({'q': addr, 'format': 'json', 'limit': 1}))
    V[addr] = [float(r[0]['lat']), float(r[0]['lon'])] if r else None
    time.sleep(1.1)
# Hand corrections: Nominatim put 38 St Marks Place in Brooklyn and 32 Second Avenue in Westchester, and found no Lincoln Center address.
FIX = {'38 St Marks Place, New York, NY': [40.72775, -73.98625], '32 Second Avenue, New York, NY': [40.72460, -73.99060],
       '10 Lincoln Center Plaza, New York, NY': [40.77250, -73.98350]}
V.update(FIX)
json.dump(V, open(CACHE, 'w'), indent=1)
B = json.load(open(f'{HERE}/demo54_boroughs.json'))
def inside(pt, ring):
    x, y = pt; c = False
    for i in range(len(ring)):
        x1, y1 = ring[i]; x2, y2 = ring[i - 1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c
def borough(lat, lon):
    for name, polys in B.items():
        if any(inside((lon, lat), ring) for ring in polys): return name
    return 'Manhattan' if lon < -74.0 and 40.70 < lat < 40.76 else None  # Hudson River piers (Little Island)
out = []
for name, kind, status, addr in VENUES:
    ll = V.get(addr)
    out.append({'name': name, 'kind': kind, 'status': status, 'addr': addr, 'latlon': ll, 'borough': borough(*ll) if ll else None})
res['venues'] = out
def km(a, b):
    la1, lo1 = map(math.radians, a); la2, lo2 = map(math.radians, b)
    return 6371 * 2 * math.asin(math.sqrt(math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2))
active = [v for v in out if v['status'] != 'closed' and v['latlon']]
from collections import Counter
res['by_borough'] = dict(Counter(v['borough'] for v in out))
res['active_by_borough'] = dict(Counter(v['borough'] for v in active))
res['by_kind'] = dict(Counter(v['kind'] for v in out))
# Neighbors within 1.5 km of the East Village anchor (St. Mark's Church) and of Downtown Brooklyn (BAM)
anchors = {'St. Mark\'s Church': (40.7298, -73.9867), 'BAM': (40.6866, -73.9776), 'Canal and Division': (40.7144, -73.9930)}
res['within_1_5km'] = {k: sorted(v['name'] for v in active if km(a, v['latlon']) <= 1.5) for k, a in anchors.items()}
res['lifespans'] = [{'name': n, 'start': s, 'end': e} for n, s, e in LIFESPANS]
res['closed_2023_2026'] = sum(1 for n, s, e in LIFESPANS if e and 2023 <= e <= 2026)
json.dump(res, open(f'{HERE}/demo58_out.json', 'w'), indent=1)
print('venues', len(out), 'missing', [v['name'] for v in out if not v['latlon']])
print('by borough', res['by_borough'], 'active', res['active_by_borough'])
for k, v in res['within_1_5km'].items(): print(k, len(v), v)
print('closures 2023-2026 in lifespans list', res['closed_2023_2026'])
