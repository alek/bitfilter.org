# Looks up DOIs (Crossref) and arXiv identifiers (arXiv API) for article 7.09 and caches title, year and first
# author in scripts/demo94_cache/meta.json, so references can be matched to the works they are meant to be.
# Usage: python3 scripts/demo94_crossref.py DOI_OR_ARXIV ...   (or no arguments: every key in gen94_refs.py)
import json, os, re, sys, time, urllib.request, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__)); C = f'{HERE}/demo94_cache'; os.makedirs(C, exist_ok=True)
F = f'{C}/meta.json'; meta = json.load(open(F)) if os.path.exists(F) else {}
UA = {'User-Agent': 'bitfilter-linkcheck/1.0 (+https://bitfilter.org)'}

def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r: return r.read().decode('utf-8', 'replace')

def doi(d):
    j = json.loads(get('https://api.crossref.org/works/' + urllib.parse.quote(d)))['message']
    au = j.get('author') or j.get('editor') or [{}]
    yr = (j.get('issued') or {}).get('date-parts', [[None]])[0][0]
    return {'title': ' '.join(j.get('title') or ['']), 'year': yr, 'first': au[0].get('family', au[0].get('name', '')),
            'venue': ' '.join(j.get('container-title') or [])}

def arxiv(a):
    s = get('https://export.arxiv.org/api/query?id_list=' + a)
    t = re.findall(r'<title>(.*?)</title>', s, re.S)
    n = re.findall(r'<name>(.*?)</name>', s)
    p = re.findall(r'<published>(\d{4})', s)
    if len(t) < 2: return {'title': None}
    return {'title': ' '.join(t[1].split()), 'year': int(p[0]) if p else None, 'first': n[0].split()[-1] if n else ''}

def keys_from_refs():
    s = open(f'{HERE}/gen94_refs.py').read()
    ds = re.findall(r"'(10\.\d{4,9}/[^']+)'", s)
    ax = re.findall(r"arxiv\.org/abs/(\d{4}\.\d{4,5})", s)
    return ds + ax

ks = sys.argv[1:] or keys_from_refs()
for k in ks:
    if k in meta and meta[k].get('title'): continue
    try:
        meta[k] = arxiv(k) if re.fullmatch(r'\d{4}\.\d{4,5}', k) else doi(k)
    except Exception as e:
        meta[k] = {'title': None, 'error': str(e)[:120]}
    time.sleep(0.4 if re.fullmatch(r'\d{4}\.\d{4,5}', k) else 0.15)
    json.dump(meta, open(F, 'w'), indent=1, ensure_ascii=False)
for k in ks:
    m = meta[k]; print(k, '|', m.get('year'), m.get('first'), '|', (m.get('title') or 'MISSING ' + m.get('error', ''))[:110])
