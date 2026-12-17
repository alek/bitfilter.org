# Verifies every company website and source page for article 5.08 (polite: 6 workers, one request per site,
# a browser-like User-Agent with no personal data). Writes scripts/demo68_verify.json.
# Usage: python3 scripts/demo68_verify.py [--only-failed]
import json, os, re, sys, time, html, urllib.request, ssl, concurrent.futures as cf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import demo68_companies as DB
OUT = f'{HERE}/demo68_verify.json'
UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15'
CTX = ssl.create_default_context()
def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'text/html,*/*', 'Accept-Language': 'en'})
    try:
        with urllib.request.urlopen(req, timeout=25, context=CTX) as r:
            body = r.read(400000).decode('utf-8', 'ignore'); return r.status, r.geturl(), body
    except urllib.error.HTTPError as e: return e.code, url, ''
    except Exception as e: return 0, url, str(e)[:80]
import subprocess
def curl(url):
    try:
        out = subprocess.run(['curl', '-sL', '-m', '30', '-A', UA, '-H', 'Accept-Language: en', '-w', '\n%{http_code} %{url_effective}', url], capture_output=True, timeout=40)
        txt = out.stdout.decode('utf-8', 'ignore'); body, _, tail = txt.rpartition('\n'); code, _, final = tail.partition(' ')
        return int(code or 0), final, body
    except Exception: return 0, url, ''
def norm(s): return re.sub(r'[^a-z0-9]', '', s.lower())
def check(r):
    st, final, body = fetch(r['url'])
    if st != 200: st, final, body = curl(r['url'])
    title = re.search(r'<title[^>]*>(.*?)</title>', body, re.S | re.I)
    title = html.unescape(title.group(1)).strip()[:120] if title else ''
    toks = [t for t in re.split(r'[\s.\-]+', r['name']) if len(t) >= 3] or [r['name']]
    nb = norm(body); host = norm(final)
    named = any(norm(t) in nb or norm(t) in host for t in toks)
    parked = bool(re.search(r'/lander|domain (is|may be) for sale|buy this domain|hugedomains|sedoparking|parkingcrew', body, re.I)) or (len(body) < 300 and 'location' in body)
    return dict(name=r['name'], url=r['url'], status=st, final=final, title=title, named=named, size=len(body), parked=parked)
rows = DB.resolve()
prev = json.load(open(OUT)) if os.path.exists(OUT) else {}
todo = [r for r in rows if not ('--only-failed' in sys.argv and prev.get('sites', {}).get(r['name'], {}).get('status') == 200)]
sites = dict(prev.get('sites', {}))
with cf.ThreadPoolExecutor(6) as ex:
    for res in ex.map(check, todo): sites[res['name']] = res
srcs = sorted({r['src_url'] for r in rows if r['src'] != 'yc'})
src_res = {}
for u in srcs:
    st, final, _ = fetch(u); src_res[u] = st; time.sleep(0.5)
yc = {}
ycpages = [r['src_url'] for r in rows if r['src'] == 'yc']
def ycf(u):
    time.sleep(0.4); st, _, body = fetch(u); return u, st
with cf.ThreadPoolExecutor(3) as ex:
    for u, st in ex.map(ycf, ycpages): yc[u] = st
json.dump(dict(sites=sites, sources=src_res, yc_pages=yc, checked='2026-12-17'), open(OUT, 'w'), indent=1)
ok = [s for s in sites.values() if s['status'] == 200 and s['named'] and not s.get('parked')]
print('parked:', [s['name'] for s in sites.values() if s.get('parked')])
print('small:', [(s['name'], s['size']) for s in sites.values() if s.get('size', 9999) < 1500])
print('sites', len(sites), 'ok+named', len(ok), 'status!=200', sum(s['status'] != 200 for s in sites.values()), 'unnamed', sum(s['status'] == 200 and not s['named'] for s in sites.values()))
print('sources not 200:', {u: s for u, s in src_res.items() if s != 200})
print('yc pages not 200:', sum(1 for s in yc.values() if s != 200))
