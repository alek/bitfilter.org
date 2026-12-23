# Link check for article 6.12: Wikipedia titles through the MediaWiki API (existence and redirects), DOIs through
# Crossref (title), everything else fetched with curl. Usage: python3 scripts/demo85_linkcheck.py [extra URLs...]
# Writes scripts/demo85_cache/linkcheck.json; prints failures.
import json, os, re, sys, subprocess, urllib.parse, urllib.request, time
HERE = os.path.dirname(os.path.abspath(__file__)); CACHE = f'{HERE}/demo85_cache'
ns = {}; exec(open(f'{HERE}/gen85_refs.py').read(), ns)
urls = set()
for k, v in ns.items():
    if k.isupper() and isinstance(v, str) and v.startswith('http'): urls.add(v)
    if isinstance(v, dict): urls |= {x for x in v.values() if isinstance(x, str) and x.startswith('http')}
urls |= {u for u in sys.argv[1:]}
UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15'
path = f'{CACHE}/linkcheck.json'
res = json.load(open(path)) if os.path.exists(path) else {}
def api(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'bitfilter-linkcheck/1.0 (https://bitfilter.org)'}), timeout=40) as r: return json.load(r)
wp = [u for u in urls if '.wikipedia.org/wiki/' in u]
for i in range(0, len(wp), 40):
    batch = [u for u in wp[i:i + 40] if not res.get(u, {}).get('ok')]
    if not batch: continue
    titles = {urllib.parse.unquote(u.split('/wiki/')[1].split('#')[0]).replace('_', ' '): u for u in batch}
    d = api('https://en.wikipedia.org/w/api.php?' + urllib.parse.urlencode({'action': 'query', 'format': 'json', 'redirects': 1, 'titles': '|'.join(titles)}))
    q = d['query']; norm = {x['from']: x['to'] for x in q.get('normalized', [])}; red = {x['from']: x['to'] for x in q.get('redirects', [])}
    pages = {p['title']: p for p in q['pages'].values()}
    for t, u in titles.items():
        t2 = norm.get(t, t); t3 = red.get(t2, t2); p = pages.get(t3, {})
        res[u] = {'ok': 'missing' not in p and 'invalid' not in p, 'title': t3, 'redirect': t3 != t2}
for u in sorted(urls):
    if res.get(u, {}).get('ok') or '.wikipedia.org/wiki/' in u: continue
    if u.startswith('https://doi.org/'):
        try:
            d = api('https://api.crossref.org/works/' + urllib.parse.quote(u[16:]))['message']
            res[u] = {'ok': True, 'title': (d.get('title') or [''])[0], 'year': (d.get('issued', {}).get('date-parts') or [[None]])[0][0], 'journal': (d.get('container-title') or [''])[0]}
        except Exception as e: res[u] = {'ok': False, 'err': str(e)[:100]}
        continue
    r = subprocess.run(['curl', '-sL', '-m', '30', '-A', UA, '-o', '/dev/null', '-w', '%{http_code} %{url_effective}', u], capture_output=True, text=True)
    code, _, eff = r.stdout.partition(' ')
    res[u] = {'ok': code.startswith('2'), 'code': code, 'final': eff}
    time.sleep(0.2)
json.dump(res, open(path, 'w'), indent=1)
bad = {u: v for u, v in res.items() if u in urls and not v.get('ok')}
print(len(urls), 'urls;', len(bad), 'failing')
for u, v in sorted(bad.items()): print(' ', u, v)
for u, v in sorted(res.items()):
    if u in urls and u.startswith('https://doi.org/'): print(' DOI', u[16:], v.get('year'), (v.get('title') or '')[:80], '|', v.get('journal', '')[:40])
