# Finds arXiv identifiers and DOIs for the papers cited in article 7.07, by title (arXiv API, Crossref).
# Usage: python3 scripts/demo92_search.py "title one" "title two" ...   Results cached in scripts/demo92_cache/search.json.
import sys, json, os, re, time, urllib.request, urllib.parse, html as H
HERE = os.path.dirname(os.path.abspath(__file__)); F = f'{HERE}/demo92_cache/search.json'
C = json.load(open(F)) if os.path.exists(F) else {}
UA = {'User-Agent': 'bitfilter-research/1.0 (https://bitfilter.org)'}
def norm(s): return re.sub(r'[^a-z0-9]+', ' ', s.lower()).strip()
for t in sys.argv[1:]:
    if t in C: print(t, '->', C[t]); continue
    words = [w for w in norm(t).split() if len(w) > 2][:10]
    q = urllib.parse.quote(' AND '.join(f'ti:{w}' for w in words))
    ax = []
    try:
        x = urllib.request.urlopen(urllib.request.Request(f'http://export.arxiv.org/api/query?search_query={q}&max_results=5', headers=UA), timeout=60).read().decode()
        for e in re.findall(r'<entry>(.*?)</entry>', x, re.S):
            i = re.search(r'<id>http://arxiv.org/abs/(.*?)(v\d+)?</id>', e).group(1)
            ti = re.sub(r'\s+', ' ', H.unescape(re.search(r'<title>(.*?)</title>', e, re.S).group(1)))
            ax.append([i, ti])
    except Exception as e: ax = [['error', str(e)]]
    time.sleep(3)
    cr = []
    try:
        d = json.load(urllib.request.urlopen(urllib.request.Request('https://api.crossref.org/works?rows=4&query.bibliographic=' + urllib.parse.quote(t), headers=UA), timeout=60))
        for it in d['message']['items']:
            cr.append([it.get('DOI'), (it.get('title') or [''])[0], (it.get('container-title') or [''])[0], (it.get('issued', {}).get('date-parts') or [[None]])[0][0]])
    except Exception as e: cr = [['error', str(e)]]
    C[t] = {'arxiv': ax, 'crossref': cr}
    print(t); [print('   AX', a) for a in ax[:3]]; [print('   CR', c) for c in cr[:3]]
    json.dump(C, open(F, 'w'), indent=1)
