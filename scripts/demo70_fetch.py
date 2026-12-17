# Fetch the Bklyn Sounds / Dada Strain Substack archive (public post API), politely, into scripts/demo70_cache/substack.
# The cache is gitignored: it is the newsletter's copyrighted text, used only for analysis.
import json, os, re, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); C = f'{HERE}/demo70_cache/substack'; os.makedirs(C, exist_ok=True)
UA = {'User-Agent': 'bitfilter-research/1.0 (newsletter analysis)'}
def get(u):
    for k in range(4):
        try:
            return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read().decode('utf-8', 'replace')
        except Exception as e:
            print('retry', u, e); time.sleep(5 * (k + 1))
    return None
slugs = []
for y in range(2020, 2027):
    s = get(f'https://dadastrain.substack.com/sitemap/{y}') or ''
    for m in re.findall(r'href="https://dadastrain\.substack\.com/p/([^"/?#]+)"', s):
        if m not in slugs: slugs.append(m)
    time.sleep(1)
print('slugs', len(slugs))
json.dump(slugs, open(f'{C}/_slugs.json', 'w'))
for i, sl in enumerate(slugs):
    f = f'{C}/{sl}.json'
    if os.path.exists(f): continue
    r = get(f'https://dadastrain.substack.com/api/v1/posts/{sl}')
    if r: open(f, 'w').write(r)
    time.sleep(1.1)
    if i % 25 == 0: print(i, sl, flush=True)
print('done')
