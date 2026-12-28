# Checks every external URL of article 7.09: DOIs and arXiv identifiers against scripts/demo94_cache/meta.json
# (filled by demo94_crossref.py), every other http(s) URL by fetching it (urllib, then curl for redirects the
# library refuses). Reads the generated page, so it also catches URLs written inline in the text.
# Usage: python3 scripts/demo94_linkcheck.py
import json, os, re, subprocess, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); C = f'{HERE}/demo94_cache'
html = open(f'{HERE}/../issues/7/articles/09/index.html').read()
urls = sorted(set(re.findall(r'href="(https?://[^"]+)"', html)))
meta = json.load(open(f'{C}/meta.json'))
F = f'{C}/links.json'; done = json.load(open(F)) if os.path.exists(F) else {}
UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15'
bad = []
for u in urls:
    m = re.match(r'https://doi\.org/(.+)', u)
    if m:
        ok = bool(meta.get(m.group(1), {}).get('title')); done[u] = 'crossref' if ok else 'MISSING'
        if not ok: bad.append(u)
        continue
    m = re.match(r'https://arxiv\.org/abs/(\d{4}\.\d{4,5})', u)
    if m:
        ok = bool(meta.get(m.group(1), {}).get('title')); done[u] = 'arxiv' if ok else 'MISSING'
        if not ok: bad.append(u)
        continue
    if str(done.get(u, '')).startswith('2'): continue
    code = None
    try:
        req = urllib.request.Request(u, headers={'User-Agent': UA})
        with urllib.request.urlopen(req, timeout=30) as r: code = r.status
    except Exception as e:
        code = getattr(e, 'code', None)
    if not code or code >= 400:
        try:
            code = int(subprocess.run(['curl', '-sL', '-o', '/dev/null', '-m', '30', '-A', UA, '-w', '%{http_code}', u],
                                      capture_output=True, text=True).stdout or 0)
        except Exception: code = 0
    done[u] = str(code)
    if code < 200 or code >= 400: bad.append(u)
    time.sleep(0.3)
json.dump(done, open(F, 'w'), indent=1)
print(len(urls), 'unique external links;', len([u for u in urls if 'doi.org' in u]), 'DOIs;', len([u for u in urls if 'arxiv.org/abs' in u]), 'arXiv')
for u in bad: print('FAIL', done[u], u)
