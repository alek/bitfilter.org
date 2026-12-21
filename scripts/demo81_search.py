# Searches the arXiv API for article 6.08 (JEPA, judgment models, alternative architectures); caches results in demo81_cache/.
import sys, os, re, json, time, html, urllib.request, urllib.parse
C = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'demo81_cache')
p = f'{C}/search.json'; out = json.load(open(p)) if os.path.exists(p) else {}
for q in sys.argv[1:]:
    if q not in out:
        url = 'http://export.arxiv.org/api/query?' + urllib.parse.urlencode({'search_query': q.removeprefix('new:'), 'max_results': 40, 'sortBy': 'submittedDate' if q.startswith('new:') else 'relevance'})
        x = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'bitfilter-research-demo/1.0'}), timeout=60).read().decode()
        rows = []
        for e in re.findall(r'<entry>(.*?)</entry>', x, re.S):
            i = re.search(r'<id>http://arxiv.org/abs/([^<]+?)(v\d+)?</id>', e).group(1)
            t = re.sub(r'\s+', ' ', html.unescape(re.search(r'<title>(.*?)</title>', e, re.S).group(1))).strip()
            d = re.search(r'<published>(\d{4}-\d\d)', e).group(1)
            rows.append([i, d, t])
        out[q] = rows; json.dump(out, open(p, 'w'), indent=1); time.sleep(3)
    print('##', q)
    for i, d, t in out[q]: print(i, d, t[:120])
