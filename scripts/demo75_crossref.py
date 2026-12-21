# Crossref title searches for classic and recent non-arXiv references of article 6.03 (cached in scripts/demo75_cache/).
import json, sys, os, urllib.request, urllib.parse, time, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); C = f'{HERE}/demo75_cache'
for q in sys.argv[1:]:
    p = f'{C}/cr_{hashlib.md5(q.encode()).hexdigest()[:10]}.json'
    if not os.path.exists(p):
        u = 'https://api.crossref.org/works?' + urllib.parse.urlencode({'query.bibliographic': q, 'rows': 3, 'select': 'DOI,title,container-title,issued'})
        open(p, 'wb').write(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'bitfilter-refcheck/1.0'}), timeout=60).read()); time.sleep(1)
    print('==', q)
    for it in json.load(open(p))['message']['items']:
        print('  ', it['DOI'], '|', (it.get('title') or [''])[0][:90], '|', (it.get('container-title') or [''])[0][:40], it.get('issued', {}).get('date-parts', [[None]])[0][0])
