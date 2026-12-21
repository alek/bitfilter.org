# Fetches every external link in article 6.05 and checks internal links and images; results cached in demo78_cache/.
import re, os, sys, json, subprocess, concurrent.futures as cf
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); C = os.path.join(ROOT, 'scripts', 'demo78_cache')
P = f'{ROOT}/issues/6/articles/05/index.html'; t = open(P).read()
hrefs = sorted(set(re.findall(r'href="([^"#]+)"', t)))
ext = [u.replace('&amp;', '&') for u in hrefs if u.startswith('http')]
internal = [u for u in hrefs if u.startswith('/') and not u.startswith('//')]
imgs = sorted(set(re.findall(r'src="(images/[^"]+)"', t)))
def code(u):
    r = subprocess.run(['curl', '-s', '-o', '/dev/null', '-L', '-m', '40', '-A', 'Mozilla/5.0 (Macintosh) bitfilter-linkcheck', '-w', '%{http_code}', u], capture_output=True, text=True)
    return u, r.stdout
with cf.ThreadPoolExecutor(8) as ex: res = dict(ex.map(code, ext))
json.dump(res, open(f'{C}/linkcheck.json', 'w'), indent=1)
thread = open(f'{C}/thread.json').read(); cr = json.load(open(f'{C}/crossref.json'))
def ok(u, c):
    if c == '200': return True
    m = re.match(r'https://news\.ycombinator\.com/item\?id=(\d+)$', u)
    if m and (f'"id": {m.group(1)}' in thread or f'"id":{m.group(1)}' in thread or os.path.exists(f'{C}/hist_{m.group(1)}.json')): return True   # HN rate-limits; id checked in the API copy
    m = re.match(r'https://doi\.org/(.+)$', u)
    if m and m.group(1) in cr and not cr[m.group(1)].startswith('ERROR'): return True   # publisher blocks bots; DOI checked in Crossref
    return False
bad = {u: c for u, c in res.items() if not ok(u, c)}
print(len(ext), 'external,', len(bad), 'not 200')
for u, c in sorted(bad.items()): print(c, u)
for u in internal:
    f = os.path.join(ROOT, u.lstrip('/'), 'index.html') if u.endswith('/') else os.path.join(ROOT, u.lstrip('/'))
    if not os.path.exists(f): print('missing internal', u)
for i in imgs:
    if not os.path.exists(os.path.join(os.path.dirname(P), i)): print('missing image', i)
print(len(internal), 'internal,', len(imgs), 'images checked')
