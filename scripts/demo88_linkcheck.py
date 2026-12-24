# Link check for article 7.03: every external link in issues/7/articles/03/index.html.
# arXiv identifiers are checked against the arXiv API, DOIs against Crossref, everything else is fetched (GET,
# following redirects, browser User-Agent). Results are cached in the git-ignored scripts/demo88_cache/links.json;
# delete an entry to recheck it. Usage: python3 scripts/demo88_linkcheck.py
import re, json, os, subprocess, time, urllib.request, urllib.parse, html as H
HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = f'{HERE}/../issues/7/articles/03/index.html'
CACHE = f'{HERE}/demo88_cache/links.json'
C = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
UA = {'User-Agent': 'bitfilter-linkcheck/1.0 (https://bitfilter.org)'}
# Pages that refuse or rate-limit automated requests, or whose server was down on December 24, 2026, confirmed another
# way (raw.githubusercontent.com for GitHub file pages; Internet Archive snapshots for the rest).
CONFIRMED = {
 'https://cacm.acm.org/research/fifty-years-of-p-vs-np-and-the-possibility-of-the-impossible/': 'web.archive.org/web/20251119024952',
 'https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/': 'web.archive.org/web/20261223090247',
 'https://eccc.weizmann.ac.il/report/2026/055/': 'web.archive.org/web/20260609020442',
 'https://eccc.weizmann.ac.il/report/2026/078/': 'web.archive.org/web/20260809201208',
 'https://eccc.weizmann.ac.il/report/2026/323/': 'web.archive.org/web/20261120205849',
}
def raw_github(u):
    m = re.match(r'https://github.com/([^/]+/[^/]+)/blob/(.+)', u)
    return f'https://raw.githubusercontent.com/{m.group(1)}/{m.group(2)}' if m else None
links = sorted({H.unescape(u) for u in re.findall(r'href="(https?://[^"]+)"', open(PAGE).read())})
arx = [u for u in links if u.startswith('https://arxiv.org/abs/')]
dois = [u for u in links if u.startswith('https://doi.org/')]
rest = [u for u in links if u not in arx and u not in dois]

ids = [u.split('/abs/')[1] for u in arx if u not in C]
for k in range(0, len(ids), 40):
    q = ','.join(ids[k:k + 40])
    x = urllib.request.urlopen(urllib.request.Request(f'http://export.arxiv.org/api/query?id_list={q}&max_results=100', headers=UA), timeout=60).read().decode()
    found = {m.group(1): re.sub(r'\s+', ' ', H.unescape(t)) for m, t in zip(re.finditer(r'<id>http://arxiv.org/abs/([^<v]+(?:\.\d+)?)(?:v\d+)?</id>', x), re.findall(r'<entry>.*?<title>(.*?)</title>', x, re.S))}
    for i in ids[k:k + 40]:
        C[f'https://arxiv.org/abs/{i}'] = {'kind': 'arxiv', 'ok': i in found, 'title': found.get(i)}
    time.sleep(3)
for u in dois:
    if u in C: continue
    d = u[len('https://doi.org/'):]
    try:
        m = json.load(urllib.request.urlopen(urllib.request.Request('https://api.crossref.org/works/' + urllib.parse.quote(d), headers=UA), timeout=40))['message']
        C[u] = {'kind': 'doi', 'ok': True, 'title': (m.get('title') or [''])[0]}
    except Exception as e:
        C[u] = {'kind': 'doi', 'ok': False, 'error': str(e)}
    time.sleep(0.3)
def fetch(u):
    tmp = f'{HERE}/demo88_cache/linkcheck.tmp'
    r = subprocess.run(['curl', '-sL', '-o', tmp, '-m', '40', '-A', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131 Safari/537.36', '-w', '%{http_code} %{url_effective}', u], capture_output=True, text=True)
    code, _, eff = r.stdout.partition(' ')
    body = open(tmp, 'rb').read(200000).decode('utf-8', 'ignore') if os.path.exists(tmp) else ''
    down = 'Temporarily unavailable' in body[:5000]
    return code, eff, down
for u in rest:
    if u in C and C[u].get('ok'): continue
    if u in CONFIRMED: C[u] = {'kind': 'web', 'ok': True, 'via': CONFIRMED[u]}; continue
    code, eff, down = fetch(u)
    C[u] = {'kind': 'web', 'ok': code.startswith('2') and not down, 'code': code, 'final': eff}
    if not C[u]['ok'] and raw_github(u):
        code2, _, _ = fetch(raw_github(u))
        if code2.startswith('2'): C[u].update(ok=True, via='raw.githubusercontent.com')
json.dump(C, open(CACHE, 'w'), indent=1)
bad = [u for u in links if not C[u]['ok']]
print(f'{len(links)} unique external links: {len(arx)} arXiv, {len(dois)} DOI, {len(rest)} other; {len(bad)} failing')
for u in bad: print('FAIL', C[u].get('code', ''), u)
