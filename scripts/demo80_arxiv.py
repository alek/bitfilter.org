# Checks arXiv identifiers used in article 6.07 against the arXiv API and prints each title.
# Usage: python3 -I scripts/demo80_arxiv.py ID [ID ...]  (results cached in scripts/demo80_cache/arxiv.json)
import sys, os, json, re, time, urllib.request, xml.etree.ElementTree as ET
HERE = os.path.dirname(os.path.abspath(__file__)); F = f'{HERE}/demo80_cache/arxiv.json'
cache = json.load(open(F)) if os.path.exists(F) else {}
ids = [i for i in sys.argv[1:] if i not in cache]
NS = {'a': 'http://www.w3.org/2005/Atom'}
for k in range(0, len(ids), 40):
    chunk = ids[k:k + 40]
    url = 'https://export.arxiv.org/api/query?max_results=100&id_list=' + ','.join(chunk)
    req = urllib.request.Request(url, headers={'User-Agent': 'bitfilter-linkcheck/1.0'})
    root = ET.fromstring(urllib.request.urlopen(req, timeout=60).read())
    for e in root.findall('a:entry', NS):
        i = re.sub(r'v\d+$', '', e.find('a:id', NS).text.split('/abs/')[-1])
        t = re.sub(r'\s+', ' ', e.find('a:title', NS).text or '').strip()
        cache[i] = {'title': t, 'published': (e.find('a:published', NS).text or '')[:10], 'summary': re.sub(r'\s+', ' ', e.find('a:summary', NS).text or '').strip()}
    time.sleep(3)
json.dump(cache, open(F, 'w'), indent=1)
for i in sys.argv[1:]: print(i, '|', cache.get(i, {}).get('published', 'MISSING'), '|', cache.get(i, {}).get('title', 'MISSING'))
