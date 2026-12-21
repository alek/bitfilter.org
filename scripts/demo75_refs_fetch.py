# Fetches arXiv metadata (title, authors, date, abstract) for the papers cited in article 6.03,
# in batches, politely, and caches it as JSON (scripts/demo75_cache/arxiv_meta.json, gitignored).
import json, os, re, sys, time, urllib.request, xml.etree.ElementTree as ET
HERE = os.path.dirname(os.path.abspath(__file__)); C = f'{HERE}/demo75_cache'; os.makedirs(C, exist_ok=True)
IDS = sys.argv[1].split(',')
out_p = f'{C}/arxiv_meta.json'
out = json.load(open(out_p)) if os.path.exists(out_p) else {}
todo = [i for i in IDS if i not in out]
ns = {'a': 'http://www.w3.org/2005/Atom'}
for k in range(0, len(todo), 40):
    batch = todo[k:k + 40]
    url = 'https://export.arxiv.org/api/query?max_results=50&id_list=' + ','.join(batch)
    x = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'bitfilter-refcheck/1.0'}), timeout=60).read()
    for e in ET.fromstring(x).findall('a:entry', ns):
        i = re.sub(r'v\d+$', '', e.find('a:id', ns).text.split('/abs/')[1])
        t = e.find('a:title', ns)
        if t is None or t.text is None or t.text.strip() == 'Error': continue
        out[i] = {'title': ' '.join(t.text.split()), 'date': e.find('a:published', ns).text[:10],
                  'authors': [a.find('a:name', ns).text for a in e.findall('a:author', ns)],
                  'abstract': ' '.join(e.find('a:summary', ns).text.split())}
    time.sleep(3.5)
json.dump(out, open(out_p, 'w'), indent=0, ensure_ascii=False)
missing = [i for i in IDS if i not in out]
print('have', len(out), 'missing', missing)
