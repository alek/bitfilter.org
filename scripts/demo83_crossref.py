# Checks the DOIs used in article 6.10 against Crossref; caches results in demo83_cache/crossref.json.
import sys, os, json, time, urllib.request, urllib.parse
C = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'demo83_cache'); p = f'{C}/crossref.json'
out = json.load(open(p)) if os.path.exists(p) else {}
for d in sys.argv[1:]:
    if d not in out:
        try:
            r = json.load(urllib.request.urlopen(urllib.request.Request('https://api.crossref.org/works/' + urllib.parse.quote(d, safe=''), headers={'User-Agent': 'bitfilter-research-demo/1.0'}), timeout=60))
            m = r['message']; out[d] = (m.get('title') or [''])[0] + ' | ' + (m.get('container-title') or [''])[0] + ' | ' + str(m.get('issued', {}).get('date-parts', [['']])[0][0])
        except Exception as e: out[d] = f'ERROR {e}'
        time.sleep(1)
    print(d, '|', out[d])
json.dump(out, open(p, 'w'), indent=1)
