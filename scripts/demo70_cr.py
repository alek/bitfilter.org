# Crossref lookups for 5.10 references: python3 demo70_cr.py "query" ... (prints top hits) or DOIs (prints title).
import sys, json, urllib.request, urllib.parse
UA = {'User-Agent': 'bitfilter-research/1.0'}
for q in sys.argv[1:]:
    if q.startswith('10.'):
        u = 'https://api.crossref.org/works/' + urllib.parse.quote(q)
        try:
            m = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30))['message']
            print('OK ', q, '|', (m.get('title') or [''])[0][:90], '|', m.get('container-title', [''])[:1], m.get('issued', {}).get('date-parts', [[None]])[0][0])
        except Exception as e: print('BAD', q, e)
    else:
        u = 'https://api.crossref.org/works?rows=3&query.bibliographic=' + urllib.parse.quote(q)
        for m in json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30))['message']['items']:
            print('?? ', q[:40], '=>', m['DOI'], '|', (m.get('title') or [''])[0][:80], '|', m.get('issued', {}).get('date-parts', [[None]])[0][0])
