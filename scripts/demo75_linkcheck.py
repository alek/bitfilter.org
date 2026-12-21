# Checks every reference in scripts/gen75_refs.py: arXiv IDs against the cached arXiv API metadata, DOIs against
# Crossref (title printed for a human check), other URLs by fetching them. Results cached in scripts/demo75_cache/.
import json, os, re, subprocess, time, urllib.request, urllib.parse, sys
HERE = os.path.dirname(os.path.abspath(__file__)); C = f'{HERE}/demo75_cache'
ns = {}; exec(open(f'{HERE}/gen75_refs.py').read(), ns)
urls = {k: v for k, v in ns.items() if isinstance(v, str) and k.isupper() and v.startswith('http')}
meta = json.load(open(f'{C}/arxiv_meta.json'))
cp = f'{C}/linkcheck.json'; cache = json.load(open(cp)) if os.path.exists(cp) else {}
bad = []
for k, u in sorted(urls.items()):
    if u in cache and cache[u].get('ok'):
        r = cache[u]
    elif 'arxiv.org/abs/' in u:
        i = u.split('/abs/')[1]; r = {'ok': i in meta, 'title': meta.get(i, {}).get('title', '')}
    elif 'doi.org/' in u:
        d = u.split('doi.org/')[1]
        try:
            j = json.load(urllib.request.urlopen(urllib.request.Request('https://api.crossref.org/works/' + urllib.parse.quote(d), headers={'User-Agent': 'bitfilter-refcheck/1.0'}), timeout=30))
            r = {'ok': True, 'title': (j['message'].get('title') or [''])[0]}
        except Exception as e:
            r = {'ok': False, 'title': str(e)}
        time.sleep(0.3)
    else:
        code = subprocess.run(['curl', '-s', '-L', '-o', '/dev/null', '-w', '%{http_code}', '-A', 'Mozilla/5.0', '--max-time', '30', u], capture_output=True, text=True).stdout
        r = {'ok': code == '200', 'title': code}
    cache[u] = r
    print(('OK ' if r['ok'] else 'BAD'), k, u, '|', r['title'][:80])
    if not r['ok']: bad.append((k, u))
json.dump(cache, open(cp, 'w'), indent=0)
print('total', len(urls), 'bad', bad)
