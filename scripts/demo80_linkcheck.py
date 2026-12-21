# Link check for article 6.07: every external URL fetched once (curl, following redirects, cached by URL), arXiv IDs
# checked against the arXiv API cache, internal links and images resolved on disk.
# Usage: python3 -I scripts/demo80_linkcheck.py
import re, os, json, subprocess, html, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ART = f'{ROOT}/issues/6/articles/07'
C = f'{ROOT}/scripts/demo80_cache/links.json'
s = open(f'{ART}/index.html').read()
hrefs = sorted(set(html.unescape(h) for h in re.findall(r'href="([^"#]+)', s)))
srcs = sorted(set(re.findall(r'src="(images/[^"]+)"', s)))
cache = json.load(open(C)) if os.path.exists(C) else {}
bad = []
ext = [u for u in hrefs if u.startswith('http')]
ax = sorted(set(re.sub(r'v\d+$', '', u.split('/abs/')[1]) for u in ext if 'arxiv.org/abs/' in u))
subprocess.run(['python3', '-I', f'{ROOT}/scripts/demo80_arxiv.py'] + ax, capture_output=True)
A = json.load(open(f'{ROOT}/scripts/demo80_cache/arxiv.json'))
for i in ax:
    if i not in A: bad.append(('arxiv missing', i))
for u in ext:
    if 'arxiv.org/abs/' in u: continue
    if u not in cache or cache[u] != 200:
        r = subprocess.run(['curl', '-sL', '-o', '/dev/null', '--max-time', '30', '-A', 'Mozilla/5.0 (bitfilter link check)', '-w', '%{http_code}', u], capture_output=True, text=True)
        cache[u] = int(r.stdout or 0); time.sleep(0.3)
    if cache[u] != 200: bad.append((cache[u], u))
json.dump(cache, open(C, 'w'), indent=0)
for u in hrefs:
    if u.startswith('/'):
        p = f'{ROOT}{u}' + ('index.html' if u.endswith('/') else '')
        if not os.path.exists(p): bad.append(('internal', u))
for p in srcs:
    if not os.path.exists(f'{ART}/{p}'): bad.append(('image', p))
print('external', len(ext), 'arxiv', len(ax), 'internal', sum(1 for u in hrefs if u.startswith('/')), 'images', len(srcs))
print('bad', bad)
