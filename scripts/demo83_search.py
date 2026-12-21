# Searches the arXiv API for article 6.10 (site operators versus AI bots); caches results in demo83_cache/.
import sys, os, re, json, time, html, urllib.request, urllib.parse
def fetch(req, timeout=60):
    for k in range(6):
        try: return urllib.request.urlopen(req, timeout=timeout)
        except Exception as e:
            if k == 5: raise
            time.sleep(20 * (k + 1))
C = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'demo83_cache')
p = f'{C}/search.json'; out = json.load(open(p)) if os.path.exists(p) else {}
for q in sys.argv[1:]:
    if q not in out:
        url = 'https://export.arxiv.org/api/query?' + urllib.parse.urlencode({'search_query': q, 'max_results': 25, 'sortBy': 'relevance'})
        x = fetch(urllib.request.Request(url, headers={'User-Agent': 'bitfilter-research-demo/1.0'}), timeout=60).read().decode()
        rows = []
        for e in re.findall(r'<entry>(.*?)</entry>', x, re.S):
            i = re.search(r'<id>http://arxiv.org/abs/([^<]+?)(v\d+)?</id>', e).group(1)
            t = re.sub(r'\s+', ' ', html.unescape(re.search(r'<title>(.*?)</title>', e, re.S).group(1))).strip()
            d = re.search(r'<published>(\d{4}-\d\d)', e).group(1)
            rows.append([i, d, t])
        out[q] = rows; json.dump(out, open(p, 'w'), indent=1); time.sleep(3)
    print('##', q)
    for i, d, t in out[q]: print(i, d, t[:120])
