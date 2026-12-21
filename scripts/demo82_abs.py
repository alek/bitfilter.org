# Fetches titles and abstracts from the arXiv API for the identifiers given (or every identifier in gen82_refs.py with
# --refs), caches them in demo82_cache/abs.json and prints them; used to verify references and quoted numbers.
import sys, os, re, json, time, html, urllib.request, urllib.parse, urllib.error
HERE = os.path.dirname(os.path.abspath(__file__)); C = os.path.join(HERE, 'demo82_cache')
p = f'{C}/abs.json'; out = json.load(open(p)) if os.path.exists(p) else {}
ids = sys.argv[1:]
show = True
if ids[:1] == ['--refs']:
    ids = sorted(set(re.findall(r"AX\('([^']+)'\)", open(f'{HERE}/gen82_refs.py').read()))); show = False
def get(url):
    for k in range(6):
        try: return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'bitfilter-research-demo/1.0'}), timeout=90).read().decode()
        except urllib.error.HTTPError as e:
            if e.code != 429 and e.code < 500: raise
            time.sleep(15 * (k + 1))
    raise RuntimeError('arXiv API unavailable')
todo = [i for i in ids if i not in out]
for b in range(0, len(todo), 40):
    chunk = todo[b:b + 40]
    x = get('https://export.arxiv.org/api/query?' + urllib.parse.urlencode({'id_list': ','.join(chunk), 'max_results': len(chunk)}))
    for e in re.findall(r'<entry>(.*?)</entry>', x, re.S):
        m = re.search(r'<id>https?://arxiv.org/abs/([^<]+?)(v\d+)?</id>', e)
        if not m: continue
        t = re.sub(r'\s+', ' ', html.unescape(re.search(r'<title>(.*?)</title>', e, re.S).group(1))).strip()
        s = re.sub(r'\s+', ' ', html.unescape(re.search(r'<summary>(.*?)</summary>', e, re.S).group(1))).strip()
        d = re.search(r'<published>(\d{4}-\d\d-\d\d)', e).group(1)
        au = [re.sub(r'\s+', ' ', x).strip() for x in re.findall(r'<name>(.*?)</name>', e, re.S)]
        out[m.group(1)] = {'title': t, 'date': d, 'abstract': s, 'authors': au}
    json.dump(out, open(p, 'w'), indent=1); time.sleep(4)
missing = [i for i in ids if i not in out]
for i in ids:
    if i in out:
        print(f"{i} [{out[i]['date']}] {out[i]['title']} | {', '.join(out[i].get('authors', [])[:3])}")
        if show: print('   ', out[i]['abstract'][:1500])
print(len(ids), 'ids,', len(missing), 'missing:', missing)
