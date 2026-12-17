# Geocoding for article 5.10: venues listed at least twice in Bklyn Sounds, placed with OpenStreetMap Nominatim
# (1 request per second, no personal data sent) and checked against NYC Department of City Planning 2020 NTA polygons.
# Results cached in scripts/demo70_geo/geocode_cache.json; output scripts/demo70_geo/venues_geo.json.
import json, os, re, time, urllib.request, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__)); G = f'{HERE}/demo70_geo'
D = json.load(open(f'{HERE}/demo70_out.json'))
NTA = json.load(open(f'{G}/nta.geojson'))['features']
CF = f'{G}/geocode_cache.json'; cache = json.load(open(CF)) if os.path.exists(CF) else {}
UA = {'User-Agent': 'bitfilter-research/1.0 (venue map for a zine article)'}

def pip(x, y, poly):
    inside = False
    for ring in poly:
        n = len(ring)
        for i in range(n):
            x1, y1 = ring[i]; x2, y2 = ring[(i + 1) % n]
            if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: inside = not inside
    return inside
BB = []
for f in NTA:
    g = f['geometry']; polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
    xs = [pt[0] for p in polys for pt in p[0]]; ys = [pt[1] for p in polys for pt in p[0]]
    BB.append((min(xs), min(ys), max(xs), max(ys), polys, f['properties']))
def nta_of(lon, lat):
    for x0, y0, x1, y1, polys, pr in BB:
        if x0 <= lon <= x1 and y0 <= lat <= y1 and any(pip(lon, lat, p) for p in polys): return pr['ntaname'], pr['boroname']
    return None, None

def q(s):
    if s in cache: return cache[s]
    u = 'https://nominatim.openstreetmap.org/search?' + urllib.parse.urlencode(dict(q=s, format='jsonv2', limit=3, viewbox='-74.27,40.93,-73.68,40.49', bounded=1, countrycodes='us'))
    try: r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30))
    except Exception as e: print('ERR', s, e); r = None
    cache[s] = r; json.dump(cache, open(CF, 'w')); time.sleep(1.1)
    return r

import unicodedata
def norm(x): return re.sub(r'[^a-z0-9 ]', '', ''.join(c for c in unicodedata.normalize('NFKD', x.lower()) if not unicodedata.combining(c)).replace('&', 'and'))
# Street addresses for venues whose names Nominatim does not resolve, or resolves to the wrong place; from the newsletter's
# own listings where it gives one, otherwise from the venue's published address.
ADDR = {
 'The Stone': '55 West 13th Street, Manhattan', 'Blue Note': '131 West 3rd Street, Manhattan', 'The Owl': '497 Rogers Avenue, Brooklyn',
 'CloseUp': '154 Orchard Street, Manhattan', '360 Record Shop': '360 Van Brunt Street, Brooklyn', 'Artists Space': '11 Cortlandt Alley, Manhattan',
 'Sony Hall': '235 West 46th Street, Manhattan', 'ISSUE Project Room': '22 Boerum Place, Brooklyn', 'Giorno Poetry Systems': '222 Bowery, Manhattan',
 'Blank Forms': '468 Grand Avenue, Brooklyn', "Sista's Place": '456 Nostrand Avenue, Brooklyn', 'Zürcher Gallery': '33 Bleecker Street, Manhattan',
 'NYU Bobst Library': '70 Washington Square South, Manhattan', 'Theatre for a New Audience': '262 Ashland Place, Brooklyn',
 'Lena Horne Bandshell': 'Prospect Park Bandshell, Brooklyn', 'Mark Morris Dance Center': '3 Lafayette Avenue, Brooklyn', 'Intercom': '584 Woodward Avenue, Queens',
 'Dance Floor': 'Josie Robertson Plaza, Manhattan', 'Coney Island Amphitheater': '3052 West 21st Street, Brooklyn', 'Zinc Bar': '82 West 3rd Street, Manhattan',
 'Bowery Electric': '327 Bowery, Manhattan', 'Smalls': '183 West 10th Street, Manhattan', 'Film Forum': '209 West Houston Street, Manhattan',
 'Harlem Stage': '150 Convent Avenue, Manhattan', 'Fridman Gallery': '169 Bowery, Manhattan', 'Judson Church': '55 Washington Square South, Manhattan', 'Pianos': '158 Ludlow Street, Manhattan',
}
BORO_OF = {'Theatre for a New Audience': 'Brooklyn', 'Mark Morris Dance Center': 'Brooklyn', 'Zinc Bar': 'Manhattan', 'Smalls': 'Manhattan', 'Film Forum': 'Manhattan', 'Harlem Stage': 'Manhattan', 'Fridman Gallery': 'Manhattan', 'Dance Floor': 'Manhattan'}
# Newsletter neighborhoods -> 2020 NTA names, for placing venues that could not be geocoded at their neighborhood's center (marked approximate).
HOOD_NTA = {'Bushwick': 'Bushwick (West)', 'Ridgewood': 'Ridgewood', 'Williamsburg': 'Williamsburg', 'East Williamsburg': 'East Williamsburg', 'Greenpoint': 'Greenpoint',
 'Gowanus': 'Carroll Gardens-Cobble Hill-Gowanus-Red Hook', 'Red Hook': 'Carroll Gardens-Cobble Hill-Gowanus-Red Hook', 'Downtown Brooklyn': 'Downtown Brooklyn-DUMBO-Boerum Hill',
 'Bed-Stuy': 'Bedford-Stuyvesant (West)', 'Crown Heights': 'Crown Heights (North)', 'Clinton Hill': 'Clinton Hill', 'Park Slope': 'Park Slope', 'Prospect Heights': 'Prospect Heights',
 'Prospect Lefferts Gardens': 'Prospect Lefferts Gardens-Wingate', 'Sunset Park': 'Sunset Park (West)', 'Fort Greene': 'Fort Greene', 'Maspeth': 'Maspeth', 'Coney Island': 'Coney Island-Sea Gate',
 'East Village': 'East Village', 'Greenwich Village': 'Greenwich Village', 'West Village': 'West Village', 'Lower East Side': 'Lower East Side', 'Chelsea': 'Chelsea-Hudson Yards',
 'Midtown': 'Midtown-Times Square', 'Tribeca': 'Tribeca-Civic Center', 'Upper West Side': 'Upper West Side-Lincoln Square', 'Harlem': 'Harlem (South)', 'Long Island City': 'Long Island City-Hunters Point', 'Prospect Park': 'Prospect Park', 'Central Park': 'Central Park'}
def centroid(ntaname):
    for x0, y0, x1, y1, polys, pr in BB:
        if pr['ntaname'] == ntaname:
            pts = [pt for p in polys for pt in p[0]]; return sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
    return None

out = []
for v in D['venues']:
    if v['n'] < 2: continue
    boro = v['borough'] or BORO_OF.get(v['name'])
    if boro in (None, 'Upstate NY'):
        out.append(dict(name=v['name'], status='outside or unknown borough')); continue
    tries = []
    if v['name'] in ADDR: tries.append((ADDR[v['name']] + ', New York', True))
    addr = next((re.sub(r'^.*?(\d[\d-]*\s+.*)$', r'\1', r) for r in v['raw'] if re.search(r'\d+[-\d]*\s+\w', r)), None)
    if addr: tries.append((f"{addr}, {boro}, New York", True))
    tries += [(f"{v['name']}, {boro}, New York", False), (f"{v['name']}, New York", False)]
    got = None
    for t, is_addr in tries:
        for hit in q(t) or []:
            lon, lat = float(hit['lon']), float(hit['lat'])
            nta, b = nta_of(lon, lat)
            dn = norm(hit.get('display_name', ''))
            key = norm(re.sub(r'^the ', '', v['name'].lower()))
            if b == boro and (is_addr or dn.startswith(key[:max(4, min(len(key), 12))]) or dn.startswith('the ' + key[:8])):
                got = dict(name=v['name'], lon=lon, lat=lat, nta=nta, boro=b, query=t, osm=hit.get('display_name', '')[:120], status='ok'); break
        if got: break
    if not got and v['hood'] in HOOD_NTA:
        c = centroid(HOOD_NTA[v['hood']])
        if c: got = dict(name=v['name'], lon=c[0], lat=c[1], nta=HOOD_NTA[v['hood']], boro=boro, status='approx')
    out.append(got or dict(name=v['name'], borough=boro, hood=v['hood'], status='not found'))
json.dump(out, open(f'{G}/venues_geo.json', 'w'), indent=1)
print('venues 2+', len(out), 'geocoded', sum(o['status'] == 'ok' for o in out), 'approximate', sum(o['status'] == 'approx' for o in out))
