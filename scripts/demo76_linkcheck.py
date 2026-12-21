# Checks every reference in scripts/gen76_refs.py: DOIs against Crossref (title printed for a human check), other
# URLs by fetching them (curl, browser user agent). Results cached in scripts/demo76_cache/linkcheck.json.
import json, os, subprocess, time, urllib.request, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__)); C = f'{HERE}/demo76_cache'
ns = {}; exec(open(f'{HERE}/gen76_refs.py').read(), ns)
urls = {k: v for k, v in ns.items() if isinstance(v, str) and k.isupper() and v.startswith('http')}
cp = f'{C}/linkcheck.json'; cache = json.load(open(cp)) if os.path.exists(cp) else {}
UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
bad = []
for k, u in sorted(urls.items()):
    if u in cache and cache[u].get('ok'):
        r = cache[u]
    elif 'doi.org/' in u:
        d = u.split('doi.org/')[1]
        try:
            j = json.load(urllib.request.urlopen(urllib.request.Request('https://api.crossref.org/works/' + urllib.parse.quote(d), headers={'User-Agent': 'bitfilter-refcheck/1.0 (https://bitfilter.org)'}), timeout=30))
            r = {'ok': True, 'title': (j['message'].get('title') or [''])[0]}
        except Exception as e:
            r = {'ok': False, 'title': str(e)}
        time.sleep(0.3)
    else:
        out = subprocess.run(['curl', '-s', '-L', '-o', f'{C}/lc_body', '-w', '%{http_code}', '-A', UA, '--max-time', '40', u], capture_output=True, text=True).stdout
        body = open(f'{C}/lc_body', 'rb').read(4000).decode('utf-8', 'ignore') if os.path.exists(f'{C}/lc_body') else ''
        bot = 'not a bot' in body or 'Just a moment' in body
        r = {'ok': out == '200' and not bot, 'title': out + (' bot-wall' if bot else '')}
    cache[u] = r
    print(('OK ' if r['ok'] else 'BAD'), k, u, '|', r['title'][:80])
    if not r['ok']: bad.append((k, u, r['title']))
json.dump(cache, open(cp, 'w'), indent=0)
print('total', len(urls), 'bad', len(bad))
for b in bad: print('  ', b)
