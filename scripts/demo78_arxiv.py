# Checks arXiv identifiers used in article 6.05 against the arXiv API; prints id and title. Cached in demo78_cache/.
import sys, os, re, urllib.request, time, json, html
C = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'demo78_cache')
ids = sys.argv[1:]
out = {}
p = f'{C}/arxiv_titles.json'
if os.path.exists(p): out = json.load(open(p))
todo = [i for i in ids if i not in out]
for k in range(0, len(todo), 40):
    chunk = todo[k:k+40]
    url = 'http://export.arxiv.org/api/query?max_results=100&id_list=' + ','.join(chunk)
    x = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'bitfilter-research-demo/1.0'}), timeout=60).read().decode()
    for e in re.findall(r'<entry>(.*?)</entry>', x, re.S):
        i = re.search(r'<id>http://arxiv.org/abs/([^<]+?)(v\d+)?</id>', e)
        t = re.search(r'<title>(.*?)</title>', e, re.S)
        if i and t: out[i.group(1)] = re.sub(r'\s+', ' ', html.unescape(t.group(1))).strip()
    time.sleep(3)
json.dump(out, open(p, 'w'), indent=1)
for i in ids: print(i, '|', out.get(i, 'MISSING'))
