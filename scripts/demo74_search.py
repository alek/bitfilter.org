# arXiv API searches for 2025-2026 papers on budget training (article 6.02); results cached in scripts/demo74_cache/.
import os, sys, time, urllib.request, urllib.parse, xml.etree.ElementTree as ET, json, re
HERE = os.path.dirname(os.path.abspath(__file__)); C = f'{HERE}/demo74_cache'
ns = {'a': 'http://www.w3.org/2005/Atom'}
Q = json.loads(sys.argv[1])
for name, q in Q.items():
    p = f'{C}/s_{name}.xml'
    if not os.path.exists(p):
        url = 'https://export.arxiv.org/api/query?' + urllib.parse.urlencode({'search_query': q + ' AND submittedDate:[202507010000 TO 202612312359]', 'max_results': 40, 'sortBy': 'relevance'})
        open(p, 'wb').write(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'bitfilter-refcheck/1.0'}), timeout=60).read())
        time.sleep(3.5)
    print('==', name)
    for e in ET.parse(p).getroot().findall('a:entry', ns):
        i = re.sub(r'v\d+$', '', e.find('a:id', ns).text.split('/abs/')[1])
        print(i, e.find('a:published', ns).text[:7], ' '.join(e.find('a:title', ns).text.split())[:110])
