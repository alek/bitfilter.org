# Checks DOIs used in article 6.05 against Crossref; prints DOI and title. Cached in demo78_cache/.
import sys, os, json, urllib.request, urllib.parse, time
C = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'demo78_cache'); p = f'{C}/crossref.json'
out = json.load(open(p)) if os.path.exists(p) else {}
for d in sys.argv[1:]:
    if d not in out:
        try:
            r = urllib.request.urlopen(urllib.request.Request('https://api.crossref.org/works/' + urllib.parse.quote(d, safe=''), headers={'User-Agent': 'bitfilter-research-demo/1.0'}), timeout=60)
            m = json.load(r)['message']; out[d] = (m.get('title') or ['?'])[0] + ' | ' + str((m.get('issued', {}).get('date-parts') or [[None]])[0][0])
        except Exception as e: out[d] = 'ERROR ' + str(e)
        time.sleep(0.5)
    print(d, '|', out[d])
json.dump(out, open(p, 'w'), indent=1)
