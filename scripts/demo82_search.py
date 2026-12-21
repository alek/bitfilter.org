# Searches the arXiv API for article 6.09 (pitfalls of agentic systems); caches results in demo82_cache/search.json.
# Retries with backoff on HTTP 429, since the API rate-limits when several clients query at once.
import sys, os, re, json, time, html, urllib.request, urllib.parse, urllib.error
C = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'demo82_cache')
p = f'{C}/search.json'; out = json.load(open(p)) if os.path.exists(p) else {}
def get(url):
    for k in range(6):
        try: return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'bitfilter-research-demo/1.0'}), timeout=60).read().decode()
        except urllib.error.HTTPError as e:
            if e.code != 429 and e.code < 500: raise
            time.sleep(15 * (k + 1))
    raise RuntimeError('arXiv API unavailable')
for q in sys.argv[1:]:
    if q not in out:
        x = get('https://export.arxiv.org/api/query?' + urllib.parse.urlencode({'search_query': q, 'max_results': 25, 'sortBy': 'relevance'}))
        rows = []
        for e in re.findall(r'<entry>(.*?)</entry>', x, re.S):
            i = re.search(r'<id>https?://arxiv.org/abs/([^<]+?)(v\d+)?</id>', e).group(1)
            t = re.sub(r'\s+', ' ', html.unescape(re.search(r'<title>(.*?)</title>', e, re.S).group(1))).strip()
            d = re.search(r'<published>(\d{4}-\d\d)', e).group(1)
            rows.append([i, d, t])
        out[q] = rows; json.dump(out, open(p, 'w'), indent=1); time.sleep(4)
    print('##', q)
    for i, d, t in out[q][:12]: print(i, d, t[:110])
