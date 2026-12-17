# Link check for article 4.12: DOIs via Crossref, arXiv IDs via the arXiv export API, URLs via HTTP status. Prints titles for manual matching.
# Usage: python3 scripts/demo60_verify.py [KEY ...]   (no email is sent; generic User-Agent)
import re, sys, json, time, urllib.request, urllib.parse, xml.etree.ElementTree as ET, os
HERE = os.path.dirname(os.path.abspath(__file__))
ns = {}
exec(open(f'{HERE}/gen60_refs.py').read(), ns)
refs = {k: v for k, v in ns.items() if k.isupper() and isinstance(v, str) and k not in ('TITLE', 'SUBTITLE', 'DESC')}
only = set(sys.argv[1:])
if only: refs = {k: v for k, v in refs.items() if k in only}
UA = {'User-Agent': 'bitfilter-linkcheck/1.0 (+https://bitfilter.org)'}
CACHE = f'{HERE}/demo60_verify_cache.json'
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
def get(url, tries=4):
    for t in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=40) as r: return r.status, r.read()
        except urllib.error.HTTPError as e:
            if e.code in (429, 503) and t < tries - 1: time.sleep(6 * (t + 1)); continue
            return e.code, b''
        except Exception as e:
            if t < tries - 1: time.sleep(3); continue
            return 0, str(e).encode()
arx = [v for v in refs.values() if not v.startswith(('10.', 'http', '/'))]
arx = [a for a in arx if f'arxiv:{a}' not in cache]
for i in range(0, len(arx), 20):
    chunk = arx[i:i + 20]
    st, body = get('https://export.arxiv.org/api/query?id_list=' + ','.join(chunk) + '&max_results=50')
    if st == 200:
        root = ET.fromstring(body); A = '{http://www.w3.org/2005/Atom}'
        for e in root.findall(A + 'entry'):
            idv = e.find(A + 'id').text.split('/abs/')[-1]; idv = re.sub(r'v\d+$', '', idv)
            t = ' '.join((e.find(A + 'title').text or '').split())
            au = [x.find(A + 'name').text for x in e.findall(A + 'author')][:4]
            pub = e.find(A + 'published').text[:10]
            cache[f'arxiv:{idv}'] = {'ok': True, 'title': t, 'authors': au, 'date': pub}
    else:
        print('arxiv batch status', st)
    json.dump(cache, open(CACHE, 'w'), indent=1); time.sleep(4)
for k, v in refs.items():
    if v.startswith('10.'):
        ck = f'doi:{v}'
        if ck not in cache or not cache[ck].get('ok'):
            st, body = get('https://api.crossref.org/works/' + urllib.parse.quote(v))
            if st == 200:
                m = json.loads(body)['message']
                cache[ck] = {'ok': True, 'title': ' '.join(m.get('title', [''])[:1]), 'container': ' '.join(m.get('container-title', [''])[:1]),
                             'authors': [f"{a.get('given', '')} {a.get('family', '')}".strip() for a in m.get('author', [])][:4],
                             'year': (m.get('issued', {}).get('date-parts', [[None]])[0] or [None])[0]}
            else: cache[ck] = {'ok': False, 'status': st}
            json.dump(cache, open(CACHE, 'w'), indent=1); time.sleep(1.1)
        r = cache[ck]
    elif v.startswith('http'):
        ck = f'url:{v}'
        if ck not in cache or not cache[ck].get('ok'):
            st, body = get(v, tries=2)
            tt = re.search(rb'<title[^>]*>(.*?)</title>', body or b'', re.S)
            cache[ck] = {'ok': st == 200, 'status': st, 'title': (tt.group(1).decode('utf8', 'replace').strip()[:120] if tt else '')}
            json.dump(cache, open(CACHE, 'w'), indent=1)
        r = cache[ck]
    elif v.startswith('/'):
        p = f'{HERE}/../{v.strip("/")}/index.html'; r = {'ok': os.path.exists(p)}
    else:
        r = cache.get(f'arxiv:{v}', {'ok': False, 'status': 'missing'})
    print(('OK ' if r.get('ok') else 'BAD'), k, v, '|', r.get('title', ''), '|', r.get('authors', ''), r.get('year', r.get('date', '')), r.get('container', ''), r.get('status', ''))
