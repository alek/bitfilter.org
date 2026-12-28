# Checks every reference in scripts/gen93_refs.py: arXiv IDs against the arXiv API, DOIs against Crossref (titles
# printed for a human check), other URLs by fetching them. Results cached in scripts/demo93_cache/linkcheck.json.
import json, os, subprocess, time, urllib.request, urllib.parse, re
HERE = os.path.dirname(os.path.abspath(__file__)); C = f'{HERE}/demo93_cache'; os.makedirs(C, exist_ok=True)
ns = {}; exec(open(f'{HERE}/gen93_refs.py').read(), ns)
urls = {k: v for k, v in ns.items() if isinstance(v, str) and k.isupper() and v.startswith('http')}
cp = f'{C}/linkcheck.json'; cache = json.load(open(cp)) if os.path.exists(cp) else {}
UA = {'User-Agent': 'bitfilter-refcheck/1.0'}
ax = sorted({u.split('/abs/')[1] for u in urls.values() if 'arxiv.org/abs/' in u and not cache.get(u, {}).get('ok')})
for i in range(0, len(ax), 40):
    q = 'http://export.arxiv.org/api/query?' + urllib.parse.urlencode({'id_list': ','.join(ax[i:i + 40]), 'max_results': 50})
    xml = urllib.request.urlopen(urllib.request.Request(q, headers=UA), timeout=60).read().decode()
    for e in xml.split('<entry>')[1:]:
        idm = re.search(r'<id>http://arxiv.org/abs/([^<v]+)', e); tm = re.search(r'<title>(.*?)</title>', e, re.S)
        if idm and tm: cache[f'https://arxiv.org/abs/{idm.group(1)}'] = {'ok': True, 'title': ' '.join(tm.group(1).split())}
    time.sleep(3)
bad = []
for k, u in sorted(urls.items()):
    r = cache.get(u)
    if not (r and r.get('ok')):
        if 'arxiv.org/abs/' in u: r = {'ok': False, 'title': 'not returned by arXiv API'}
        elif 'doi.org/' in u:
            d = u.split('doi.org/')[1]
            try:
                j = json.load(urllib.request.urlopen(urllib.request.Request('https://api.crossref.org/works/' + urllib.parse.quote(d), headers=UA), timeout=30))
                r = {'ok': True, 'title': (j['message'].get('title') or [''])[0]}
            except Exception as e: r = {'ok': False, 'title': str(e)}
            time.sleep(0.3)
        else:
            code = subprocess.run(['curl', '-s', '-L', '-o', '/dev/null', '-w', '%{http_code}', '-A', 'Mozilla/5.0', '--max-time', '30', u], capture_output=True, text=True).stdout
            r = {'ok': code == '200', 'title': code}
        cache[u] = r
    print(('OK ' if r['ok'] else 'BAD'), k, '|', r['title'][:95])
    if not r['ok']: bad.append((k, u))
json.dump(cache, open(cp, 'w'), indent=0)
print('total', len(urls), 'bad', bad)
