# Demonstration for article 7.04 (metaxological art and the wire): python3 scripts/demo89.py [stage ...]
# Stages (default: all):
#   cables   per-cable length and ready-for-service year from TeleGeography's public submarine cable map API
#            (aggregate statistics only; the raw records stay in the git-ignored cache), plus light time in glass
#   trace    traceroute and ping to a few file mirrors on five continents. Only hop numbers and round-trip times are
#            kept: no addresses or host names of any hop, and nothing about this machine's own network.
#   page     one page of bitfilter.org fetched over a raw TLS socket, timing every read: how a page arrives in pieces
#   rot      the original addresses of the net artworks cited in the article: live, moved or gone, and the first
#            Internet Archive capture of each
# Output: scripts/demo89_out.json (derived numbers only). Cache: scripts/demo89_cache/ (git-ignored).
import json, os, re, sys, time, math, socket, ssl, subprocess, statistics as st, urllib.request, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = f'{HERE}/demo89_cache'; os.makedirs(CACHE, exist_ok=True)
OUT = f'{HERE}/demo89_out.json'
R = json.load(open(OUT)) if os.path.exists(OUT) else {}
UA = 'bitfilter-demo/1.0 (https://bitfilter.org; article 7.04)'
stages = sys.argv[1:] or ['cables', 'trace', 'page', 'rot']
C_FIBER = 299792.458 / 1.468          # km per second in silica fiber (group index about 1.468)

def get(url, path=None, timeout=40):
    if path and os.path.exists(path): return open(path, 'rb').read()
    b = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=timeout).read()
    if path: open(path, 'wb').write(b)
    return b

if 'cables' in stages:
    d = f'{CACHE}/cables'; os.makedirs(d, exist_ok=True)
    ids = [c['id'] for c in json.loads(get('https://www.submarinecablemap.com/api/v3/cable/all.json', f'{CACHE}/cables_all.json'))]
    rows = []
    for i in ids:
        p = f'{d}/{i}.json'
        fresh = not os.path.exists(p)
        try: c = json.loads(get(f'https://www.submarinecablemap.com/api/v3/cable/{i}.json', p))
        except Exception as e: print('skip', i, e); continue
        if fresh: time.sleep(0.25)
        km = None
        m = re.match(r'([\d,\.]+)\s*km', c.get('length') or '')
        if m: km = float(m.group(1).replace(',', ''))
        rows.append({'km': km, 'rfs': c.get('rfs_year'), 'planned': bool(c.get('is_planned')), 'landings': len(c.get('landing_points') or []), 'name': c['name']})
    have = [r for r in rows if r['km']]
    live = [r for r in have if not r['planned']]
    lens = sorted(r['km'] for r in live)
    longest = sorted(live, key=lambda r: -r['km'])[:5]
    years = {}
    for r in rows:
        if r['rfs']: years[r['rfs']] = years.get(r['rfs'], 0) + 1
    R['cables'] = {
        'fetched': time.strftime('%B %d, %Y'), 'n_cables': len(rows), 'n_planned': sum(r['planned'] for r in rows),
        'n_with_length': len(have), 'total_km_in_service': round(sum(lens)), 'median_km': round(st.median(lens)),
        'longest': [{'name': r['name'], 'km': r['km'], 'one_way_ms': round(r['km'] / C_FIBER * 1000, 1)} for r in longest],
        'share_under_1000km': round(sum(1 for x in lens if x < 1000) / len(lens), 3),
        'by_year': dict(sorted(years.items())),
        'light_seconds_all_cable': round(sum(lens) / C_FIBER, 2),
        'lengths_km': lens,
    }
    # Bits in flight in one long cable at its design capacity (MAREA: 6,605 km; 8 fiber pairs x 25 channels x
    # 400 Gbit/s = 160 Tbit/s, as Wikipedia gives it). Capacity times one-way light time is what is "in the glass" at
    # any instant.
    km, tbps = 6605, 160
    R['cables']['marea_in_flight_GB'] = round(tbps * 1e12 * (km / C_FIBER) / 8 / 1e9)
    print('cables', {k: v for k, v in R['cables'].items() if k not in ('lengths_km', 'by_year')})

# File mirrors run on physical machines in known places (unlike content delivery networks, which answer from the
# nearest city). Coordinates are those of the city the mirror is operated from.
MIRRORS = [
 ('Erlangen, Germany', 'ftp.fau.de', 49.597, 11.004),
 ('Nomi, Japan', 'ftp.jaist.ac.jp', 36.444, 136.593),
 ('Canberra, Australia', 'mirror.aarnet.edu.au', -35.281, 149.128),
 ('Johannesburg, South Africa', 'mirror.ac.za', -26.204, 28.047),
 ('São Carlos, Brazil', 'mirror.ufscar.br', -22.007, -47.891),
]
ORIGIN = ('New York', 40.713, -74.006)
def gc_km(a, b, c, d):
    p = math.pi / 180
    x = math.sin((c - a) * p / 2) ** 2 + math.cos(a * p) * math.cos(c * p) * math.sin((d - b) * p / 2) ** 2
    return 2 * 6371.0 * math.asin(math.sqrt(x))

if 'trace' in stages:
    out = []
    for place, host, la, lo in MIRRORS:
        tr = subprocess.run(['traceroute', '-n', '-q', '3', '-w', '2', '-m', '30', host], capture_output=True, text=True, timeout=400).stdout
        hops = []
        for line in tr.splitlines():
            m = re.match(r'\s*(\d+)\s+(.*)', line)
            if not m: continue
            ms = [float(x) for x in re.findall(r'([\d.]+) ms', m.group(2))]
            hops.append({'hop': int(m.group(1)), 'rtt_ms': round(min(ms), 1) if ms else None})
        pg = subprocess.run(['ping', '-c', '10', '-i', '0.5', host], capture_output=True, text=True, timeout=60).stdout
        mm = re.search(r'= ([\d.]+)/([\d.]+)/([\d.]+)', pg)
        rtt = float(mm.group(1)) if mm else None
        km = gc_km(ORIGIN[1], ORIGIN[2], la, lo)
        floor = 2 * km / C_FIBER * 1000
        out.append({'place': place, 'host': host, 'great_circle_km': round(km), 'fiber_floor_ms': round(floor, 1),
                    'ping_min_ms': rtt, 'stretch': round(rtt / floor, 2) if rtt else None,
                    'hops_total': len(hops), 'hops_silent': sum(1 for h in hops if h['rtt_ms'] is None),
                    # The first three hops (home router and the access network) are dropped entirely.
                    'hops': [h for h in hops if h['hop'] > 3]})
        print(place, km, floor, rtt, len(hops))
    R['trace'] = {'run': time.strftime('%B %d, %Y'), 'origin': ORIGIN[0], 'mirrors': out}

if 'page' in stages:
    host, path = 'bitfilter.org', '/issues/7/articles/03/'
    runs = []
    for k in range(5):
        t0 = time.perf_counter()
        raw = socket.create_connection((host, 443), timeout=20)
        t_tcp = time.perf_counter()
        s = ssl.create_default_context().wrap_socket(raw, server_hostname=host)
        t_tls = time.perf_counter()
        s.sendall(f'GET {path} HTTP/1.1\r\nHost: {host}\r\nUser-Agent: {UA}\r\nAccept-Encoding: identity\r\nConnection: close\r\n\r\n'.encode())
        reads = []; t_first = None
        while True:
            b = s.recv(65536)
            t = time.perf_counter()
            if not b: break
            if t_first is None: t_first = t
            reads.append((round((t - t0) * 1000, 2), len(b)))
        s.close()
        total = sum(n for _, n in reads)
        runs.append({'tcp_ms': round((t_tcp - t0) * 1000, 1), 'tls_ms': round((t_tls - t_tcp) * 1000, 1),
                     'first_byte_ms': round((t_first - t0) * 1000, 1), 'done_ms': reads[-1][0], 'bytes': total,
                     'reads': len(reads), 'read_sizes': [n for _, n in reads], 'read_times': [x for x, _ in reads],
                     'segments_at_1448': math.ceil(total / 1448), 'tls_records_at_16k': math.ceil(total / 16384)})
        time.sleep(1)
    best = min(runs, key=lambda r: r['done_ms'])
    R['page'] = {'url': f'https://{host}{path}', 'run': time.strftime('%B %d, %Y'), 'runs': runs, 'best': best,
                 'median_done_ms': st.median(r['done_ms'] for r in runs), 'median_reads': st.median(r['reads'] for r in runs)}
    print('page', {k: v for k, v in best.items() if k not in ('read_sizes', 'read_times')})

# Original addresses of works cited in the article (as given by the artists, Rhizome's Net Art Anthology or the works'
# Wikipedia articles). "live" means the address answers 2xx after redirects with the same registered domain.
WORKS = [
 ('JODI, wwwwwwwww.jodi.org', 1995, 'http://wwwwwwwww.jodi.org/'),
 ('Olia Lialina, My Boyfriend Came Back from the War', 1996, 'http://www.teleportacia.org/war/'),
 ('Alexei Shulgin, Form Art', 1997, 'http://www.c3.hu/collection/form/'),
 ('Vuk Ćosić, ASCII History of Moving Images', 1998, 'http://www.ljudmila.org/~vuk/ascii/film/'),
 ('Heath Bunting, _readme', 1998, 'http://www.irational.org/heath/_readme.html'),
 ('I/O/D, The Web Stalker', 1997, 'http://bak.spc.org/iod/'),
 ('Mark Napier, Shredder 1.0', 1998, 'http://www.potatoland.org/shredder/'),
 ('Lisa Jevbratt, 1:1', 1999, 'http://www.c5corp.com/projects/1to1/'),
 ('John F. Simon Jr., Every Icon', 1997, 'http://www.numeral.com/eicon.html'),
 ('Wolfgang Staehle, Empire 24/7', 1999, 'http://www.thing.net/empire.html'),
 ('Eva and Franco Mattes, Life Sharing', 2000, 'http://www.0100101110101101.org/home/life_sharing/'),
 ('Olia Lialina and Dragan Espenschied, One Terabyte of Kilobyte Age', 2009, 'https://blog.geocities.institute/'),
 ('Constant Dullaart, The Revolving Internet', 2010, 'http://www.therevolvinginternet.com/'),
 ('Julian Oliver and Danja Vasiliev, Newstweek', 2011, 'https://newstweek.com/'),
 ('Nicolas Maigret and Brendan Howell, The Pirate Cinema', 2012, 'https://thepiratecinema.com/'),
 ('Olia Lialina, Summer', 2013, 'http://art.teleportacia.org/olia/summer/'),
 ('Joana Moll, CO2GLE', 2014, 'https://www.janavirgin.com/CO2/'),
 ('James Bridle, Citizen Ex', 2015, 'https://citizen-ex.com/'),
 ('Ingrid Burrington, Seeing Networks in New York City', 2014, 'https://seeingnetworks.in/nyc/'),
 ('Tega Brain, Alex Nathanson and Benedetta Piantella, Solar Protocol', 2021, 'https://solarprotocol.net/'),
 ('Joana Moll, Carbolytics', 2022, 'https://carbolytics.org/'),
 ('Aram Bartholl, Dead Drops', 2010, 'https://deaddrops.com/'),
]
def regdom(u):
    h = urllib.parse.urlparse(u).hostname or ''
    return '.'.join(h.split('.')[-2:])
if 'rot' in stages:
    out = []
    for name, year, url in WORKS:
        r = subprocess.run(['curl', '-sL', '-o', '/dev/null', '-m', '25', '-A', 'Mozilla/5.0 (Macintosh) Chrome/131', '-w', '%{http_code} %{url_effective}', url], capture_output=True, text=True)
        code, _, final = (r.stdout or '000 ').partition(' ')
        same = regdom(final) == regdom(url) if final else False
        status = 'live' if code.startswith('2') and same else ('moved' if code.startswith('2') else 'gone')
        first = None
        try:
            cdx = get(f'https://web.archive.org/cdx/search/cdx?url={urllib.parse.quote(url, safe="")}&limit=1&output=json&fl=timestamp',
                      f'{CACHE}/cdx_{re.sub(r"[^a-z0-9]+", "_", url.lower())[:80]}.json', timeout=60)
            j = json.loads(cdx or b'[]')
            if len(j) > 1: first = j[1][0][:8]
        except Exception as e:
            print('cdx', url, e)
        out.append({'work': name, 'year': year, 'url': url, 'code': code, 'final': final, 'status': status, 'first_capture': first})
        print(status, code, url, first)
        time.sleep(1)
    R['rot'] = {'run': time.strftime('%B %d, %Y'), 'works': out,
                'counts': {s: sum(1 for w in out if w['status'] == s) for s in ('live', 'moved', 'gone')}}

R['started'] = R.get('started') or time.strftime('%B %d, %Y')
json.dump(R, open(OUT, 'w'), indent=1, ensure_ascii=False)
