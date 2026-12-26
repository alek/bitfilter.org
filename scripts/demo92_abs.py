# Fetches abstracts for the papers cited in article 7.07 (arXiv API by id, Crossref by DOI), so that claims in the
# article are taken from the papers' own summaries. Cached in scripts/demo92_cache/abstracts.json.
# Usage: python3 scripts/demo92_abs.py ID_OR_DOI ...
import sys, json, os, re, time, urllib.request, urllib.parse, html as H
HERE = os.path.dirname(os.path.abspath(__file__)); F = f'{HERE}/demo92_cache/abstracts.json'
C = json.load(open(F)) if os.path.exists(F) else {}
UA = {'User-Agent': 'bitfilter-research/1.0 (https://bitfilter.org)'}
for k in sys.argv[1:]:
    if k not in C:
        try:
            if k.startswith('10.'):
                m = json.load(urllib.request.urlopen(urllib.request.Request('https://api.crossref.org/works/' + urllib.parse.quote(k), headers=UA), timeout=60))['message']
                C[k] = {'title': (m.get('title') or [''])[0], 'venue': (m.get('container-title') or [''])[0],
                        'authors': [f"{a.get('given', '')} {a.get('family', '')}".strip() for a in m.get('author', [])],
                        'abstract': re.sub(r'<[^>]+>', ' ', m.get('abstract', '') or '')}
                time.sleep(0.5)
            else:
                x = urllib.request.urlopen(urllib.request.Request(f'http://export.arxiv.org/api/query?id_list={k}', headers=UA), timeout=60).read().decode()
                e = re.search(r'<entry>(.*?)</entry>', x, re.S).group(1)
                g = lambda t: re.sub(r'\s+', ' ', H.unescape(re.search(f'<{t}>(.*?)</{t}>', e, re.S).group(1))).strip()
                C[k] = {'title': g('title'), 'published': g('published'), 'authors': re.findall(r'<name>(.*?)</name>', e), 'abstract': g('summary')}
                time.sleep(3)
        except Exception as ex:
            C[k] = {'error': str(ex)}
        json.dump(C, open(F, 'w'), indent=1)
    v = C[k]
    print('==', k, '|', v.get('title'), '|', v.get('venue', v.get('published', '')), '|', ', '.join(v.get('authors', [])[:6]))
    print(v.get('abstract', v.get('error', ''))[:1800])
