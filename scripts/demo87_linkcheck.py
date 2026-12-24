# Checks every reference of article 7.02: URLs fetched with curl, DOIs resolved against Crossref, arXiv IDs against the
# arXiv API. Before the article is generated it checks gen87_refs.py; afterwards, every link in the page.
import re, os, sys, json, subprocess, urllib.request, concurrent.futures as cf
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); C = os.path.join(ROOT, 'scripts', 'demo87_cache')
src = sys.argv[1] if len(sys.argv) > 1 else 'refs'
if src == 'refs':
    ns = {}; exec(open(os.path.join(ROOT, 'scripts', 'gen87_refs.py')).read(), ns)
    urls = sorted({v for k, v in ns.items() if isinstance(v, str) and v.startswith('http')})
else:
    t = open(os.path.join(ROOT, 'issues/7/articles/02/index.html')).read()
    urls = sorted({u.replace('&amp;', '&') for u in re.findall(r'href="(https?://[^"#]+)', t)})
cache = json.load(open(f'{C}/linkcheck.json')) if os.path.exists(f'{C}/linkcheck.json') else {}
def code(u):
    if cache.get(u) == '200': return u, '200'
    r = subprocess.run(['curl', '-s', '-o', '/dev/null', '-L', '-m', '40', '-A', 'Mozilla/5.0 (Macintosh) bitfilter-linkcheck', '-w', '%{http_code}', u], capture_output=True, text=True)
    return u, r.stdout
dois = [u[16:] for u in urls if u.startswith('https://doi.org/')]
axs = [u[22:] for u in urls if u.startswith('https://arxiv.org/abs/')]
web = [u for u in urls if not u.startswith('https://doi.org/') and not u.startswith('https://arxiv.org/abs/')]
with cf.ThreadPoolExecutor(8) as ex: res = dict(ex.map(code, web))
cache.update(res); json.dump(cache, open(f'{C}/linkcheck.json', 'w'), indent=1)
cr = {}
for d in dois:
    try:
        j = json.load(urllib.request.urlopen(urllib.request.Request(f'https://api.crossref.org/works/{d}', headers={'User-Agent': 'bitfilter-linkcheck'}), timeout=30))
        cr[d] = (j['message'].get('title') or [''])[0] + ' | ' + str(j['message'].get('container-title', [''])[:1]) + ' ' + str(j['message'].get('issued', {}).get('date-parts', [[None]])[0][0])
    except Exception as e: cr[d] = 'ERROR ' + str(e)
ax = {}
if axs:
    t = urllib.request.urlopen('https://export.arxiv.org/api/query?id_list=' + ','.join(axs) + '&max_results=200', timeout=60).read().decode()
    for e in re.findall(r'<entry>(.*?)</entry>', t, re.S):
        i = re.search(r'<id>http://arxiv.org/abs/([^<v]+)', e).group(1); ax[i] = ' '.join(re.search(r'<title>(.*?)</title>', e, re.S).group(1).split())
json.dump({'crossref': cr, 'arxiv': ax}, open(f'{C}/ids.json', 'w'), indent=1)
bad = {u: c for u, c in res.items() if c != '200'}
print(len(web), 'web,', len(bad), 'not 200;', len(dois), 'DOIs;', len(axs), 'arXiv')
for u, c in sorted(bad.items()): print(c, u)
for d, v in cr.items(): print('DOI', d, v[:120])
for i in axs:
    if i not in ax: print('arXiv MISSING', i)
