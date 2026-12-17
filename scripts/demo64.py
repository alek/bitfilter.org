# Demonstrations for article 5.04 (cyberpunk and cyberculture zines).
# python3 scripts/demo64.py --fetch   reads public pages and writes scripts/demo64_out.json
# python3 scripts/demo64.py           replays from the cached JSON
# 1. Cheap Truth (1983-86), the uncopyrighted Ansible Editions text from taff.org.uk: words per issue and
#    when the word "cyberpunk" and related terms appear.
# 2. The anarchivism.org zine wiki: active years, origin and issue counts for the cyberculture titles in its index.
# 3. Internet Archive download counts for the fan-made scans those pages link to.
# Runs in under a minute. No personal data is read or sent.
import sys, os, re, json, time, html, io, urllib.request, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = f'{HERE}/demo64_out.json'
UA = {'User-Agent': 'bitfilter-research/1.0 (article 5.04)'}
def get(u, raw=False):
    r = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()
    return r if raw else r.decode('utf-8', 'ignore')

TITLES = ['High_Frontiers', 'Reality_Hackers', 'Mondo_2000', 'BOING_bOING', 'FringeWare_Review', 'Unshaved_Truths',
          'Future_Sex', 'Black_Ice', 'Language_Technology', 'Electric_Word', 'Extropy:_Journal_of_Transhumanist_Thought',
          'Science_Fiction_Eye', 'Cybervision', 'Iron_Feather_Journal', 'Intertek', 'Edges', 'Ego2000', 'Decoder',
          '21C_Magazine', 'Artbyte', 'Verbum', 'Processed_World', 'Radical_Software', 'Factsheet_Five',
          'CoEvolution_Quarterly', 'Whole_Earth_Review', 'Whole_Earth_Software_Catalog', 'Omni_(Magazine)',
          'Wired_(Magazine)', 'H%2B_(Magazine)', 'Coilhouse', 'Neural', 'Infobahn', 'Intelligent_Agent', 'Future_Imperfect']

def text(s):
    s = re.sub(r'(?s)<(script|style).*?</\1>', '', s); s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', html.unescape(s))

def infobox(t):
    f = {}
    for k, nxt in [('Editor', 'Publisher'), ('Origin', 'Language'), ('Active', 'Topics'), ('Number of Issues', 'Follows')]:
        m = re.search(re.escape(k) + r' (.*?) ' + re.escape(nxt) + ' ', t)
        f[k] = m.group(1).strip() if m else None
    return f

def years(active):
    ys = [int(y) for y in re.findall(r'(19\d\d|20\d\d)', active or '')]
    if not ys:
        return None, None
    end = ys[-1] if len(ys) > 1 else None
    if active and re.search(r'present', active, re.I):
        end = 2026
    return ys[0], end

def fetch():
    D = {}
    # 1. Cheap Truth
    import pypdf
    pdf = pypdf.PdfReader(io.BytesIO(get('https://taff.org.uk/ebooks/CheapTruth.pdf', raw=True)))
    t = '\n'.join((p.extract_text() or '') for p in pdf.pages)
    start = t.find('\nCheap Truth 1\n', t.find('Introduction\nCheap Truth') + 10)
    parts = re.split(r'\n(Cheap Truth (?:\d+|\[unnumbered\]))\n', t[start:])
    terms = {'cyberpunk': r'cyberpunk', 'humanist': r'humanis', 'Movement': r'\bMovement\b', 'Gibson': r'Gibson',
             'computer': r'computer', 'punk': r'\bpunk'}
    rows = []
    for k in range(1, len(parts), 2):
        b = parts[k + 1]
        if len(b.split()) < 50:
            continue
        r = {'issue': parts[k].replace('Cheap Truth ', ''), 'words': len(b.split())}
        for name, rx in terms.items():
            r[name] = len(re.findall(rx, b, re.I if name not in ('Movement', 'Gibson') else 0))
        rows.append(r)
    D['cheap_truth'] = rows
    # 2. anarchivism infoboxes
    pubs = []
    for n in TITLES:
        try:
            s = get(f'https://anarchivism.org/w/{n}')
        except Exception as e:
            pubs.append({'page': n, 'error': str(e)}); continue
        tx = text(s); f = infobox(tx)
        ids = sorted(set(m.rstrip('/') for m in re.findall(r'https?://archive\.org/details/([^"\s<#?]+)', s)))
        y0, y1 = years(f['Active'])
        pubs.append({'page': n, 'title': urllib.parse.unquote(n).replace('_', ' '), **f, 'start': y0, 'end': y1, 'ia': ids})
        time.sleep(0.7)
    D['anarchivism'] = pubs
    # 3. Internet Archive downloads for the linked scans
    allids = sorted({i for p in pubs for i in p.get('ia', [])})
    dl = {}
    for j in range(0, len(allids), 40):
        chunk = allids[j:j + 40]
        q = 'identifier:(' + ' OR '.join('"%s"' % c for c in chunk) + ')'
        u = 'https://archive.org/advancedsearch.php?q=' + urllib.parse.quote(q) + '&fl[]=identifier&fl[]=downloads&fl[]=publicdate&rows=100&output=json'
        for d in json.loads(get(u))['response']['docs']:
            dl[d['identifier']] = {'downloads': d.get('downloads', 0), 'publicdate': d.get('publicdate')}
        time.sleep(1)
    D['ia'] = dl
    D['fetched'] = time.strftime('%Y-%m-%d')
    json.dump(D, open(OUT, 'w'), indent=1)
    return D

D = fetch() if '--fetch' in sys.argv else json.load(open(OUT))

# Summaries used by the article
# The ebook's front matter yields one spurious short row before issue 1; drop everything before issue 1.
ct = D['cheap_truth']
while ct and ct[0]['issue'] != '1':
    ct.pop(0)
D['cheap_truth'] = ct
tot = sum(r['words'] for r in ct)
first_cp = next((r['issue'] for r in ct if r['cyberpunk']), None)
print('Cheap Truth issues', len(ct), 'words', tot, 'first "cyberpunk" in issue', first_cp,
      'total cyberpunk', sum(r['cyberpunk'] for r in ct), 'in 15-17', sum(r['cyberpunk'] for r in ct if r['issue'] in ('15', '16', '17')))
for p in D['anarchivism']:
    ids = p.get('ia', [])
    d = sum(D['ia'].get(i, {}).get('downloads', 0) or 0 for i in ids)
    p['downloads'] = d; p['scans'] = len([i for i in ids if i in D['ia']])
    print(f"{p.get('title','?')[:34]:34} {str(p.get('start')):>5}-{str(p.get('end')):<5} issues={str(p.get('Number of Issues'))[:12]:12} scans={p['scans']:3} downloads={d}")
json.dump(D, open(OUT, 'w'), indent=1)
