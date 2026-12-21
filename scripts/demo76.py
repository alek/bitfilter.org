# Demonstrations for article 6.04 (minor theory after Deleuze, Baudrillard, Land and Fisher, read through the Becoming
# Press catalog): python3 scripts/demo76.py
# 1. The catalog: titles, authors, years and categories as listed publicly (rile*books publisher page, the press's
#    Metalabel page and an Internet Archive copy of shop.becoming.press, February 3, 2026; the shop itself answered
#    HTTP 429 to automated requests on December 21, 2026). Publisher descriptions are cached in scripts/demo76_cache/
#    (gitignored) and are not republished; only counts of the thinkers they name are written out.
# 2. Which thinkers the publisher descriptions name, per book (string matching on the cached text).
# 3. A lineage graph: the Wikipedia link graph among ~50 thinker and concept articles, with PageRank.
# 4. Attention: monthly English Wikipedia page views (Wikimedia REST API) for the field's key concepts, 2016-2026.
# Runs in about two minutes; all network results are cached.
import json, os, re, time, html, hashlib, urllib.request, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__)); C = f'{HERE}/demo76_cache'; os.makedirs(C, exist_ok=True)
UA = {'User-Agent': 'bitfilter-demo/1.0 (https://bitfilter.org; research script)'}

def get(url, cache_name, sleep=0.2):
    p = f'{C}/{cache_name}'
    if os.path.exists(p): return open(p, 'rb').read()
    b = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()
    open(p, 'wb').write(b); time.sleep(sleep); return b

# 1. Catalog (books only; magazines and merchandise left out). Year = first Becoming edition as listed.
CATALOG = [
 ('Affects & Dreams: a Manual for Becoming', 'niko mas', 2023, 'press manifesto'),
 ('Where Does a Body Begin? Biology’s Function in Contemporary Capitalism', 'Meltdown Your Books (M.Y.B.)', 2023, 'body & capital'),
 ('Technically Man Dwells upon this Earth', 'Ulysse Carrière', 2023, 'AI & art'),
 ('Christian Eschatology of Artificial Intelligence: Pastoral Technologies of Cybernetic Flesh', 'Giorgi Vachnadze', 2024, 'AI & power'),
 ('Dialogues on CoreCore & the Contemporary Online Avant-Garde', '0nty and OnMyComputer (eds.)', 2024, 'online avant-garde'),
 ('Semiotics of the End: Essays on Capitalism and the Apocalypse', 'Alessandro Sbordoni', 2024, 'simulation & the end'),
 ('Unconscious/Television', 'Lucas Ferraço Nassif', 2025, 'desire & media'),
 ('In the Delirium of the Simulation: Baudrillard Revisited', 'Achim Szepanski', 2025, 'simulation & the end'),
 ('Exocapitalism: Economies with Absolutely No Limits', 'Marek Poliks and Roberto Alonso Trillo', 2025, 'capital as agent'),
 ('Multiplication of Organs Manifesto: Body, Technology, Identity, Desire', 'Christian Nirvana Damato', 2025, 'desire & media'),
 ('SIAHKAL 2.0: An A.I. Resurrected Discourse on Marxism & Islam', 'Parham Ghalamdar', 2025, 'AI & power'),
 ('Empires Over Skin: How We Fashioned Our World', 'Meltdown Your Books (M.Y.B.)', 2025, 'body & capital'),
 ('Retrograde Prometheus: Subjectivity & Computation', 'Christian Nirvana Damato', 2026, 'desire & media'),
 ('Of Enemies & Venison: First Materials for an Aztec Cosmotechnic', 'Lou Manuel Arsenault', 2026, 'cosmotechnics & space'),
 ('The Future Is Not Lost: On Music, Technology and the Creation of New Worlds', 'Matt Bluemink', 2026, 'simulation & the end'),
 ('The Mouth That Eats Itself: Geography & the Problem of Space', 'Carl Olsson', 2026, 'cosmotechnics & space'),
 ('Traumachine: Artificial Intelligence & Techno-Fascism', 'Frédéric Neyrat (trans. 0nty)', 2026, 'AI & power'),
 ('Will We Be Beautiful?', 'Meltdown Your Books (M.Y.B.)', 2026, 'body & capital'),
]

# 2. Thinkers named in the public publisher descriptions (rile*books mirrors the press's own copy).
raw = get('https://rile.space/publishers/becoming-press', 'rile.html').decode('utf-8', 'ignore')
t = re.sub(r'<script.*?</script>|<style.*?</style>', '', raw, flags=re.S)
t = html.unescape(re.sub(r'<[^>]+>', '\n', t)); t = re.sub(r'\n\s*\n+', '\n', t)
blocks = {}
for title, *_ in CATALOG:
    key = title.split(':')[0].split('?')[0].replace('’', "'")[:22].lower()
    tl = t.replace('’', "'").lower(); i = tl.find(key)
    if i < 0: blocks[title] = ''; continue
    j = tl.find('becoming press', i + 40)
    blocks[title] = t[i:j if j > 0 else i + 6000]
THINKERS = {'Deleuze': r'Deleuze', 'Guattari': r'Guattari|Anti-Oedipus|Body-without-Organs', 'Baudrillard': r'Baudrillard',
            'Fisher': r'Mark Fisher|Fisher’s|Fisher\'s|Hauntology', 'Land': r'Nick Land|Meltdown by', 'Lacan': r'Lacan',
            'Freud': r'Freud', 'Stiegler': r'Stiegler', 'Simondon': r'Simondon', 'Yuk Hui': r'Yuk Hui', 'Heidegger': r'Heidegger',
            'Descola': r'Descola', 'Viveiros de Castro': r'Viveiros|Viveiro', 'Laruelle': r'Laruelle', 'Marx': r'Marx',
            'Žižek': r'Žižek|Zizek', 'Jameson': r'Jameson', 'Berardi': r'Berardi|Bifo', 'Preciado': r'Preciado',
            'Butler': r'Butler', 'Ballard': r'Ballard', 'Bataille': r'Bataille', 'Kant': r'Kant', 'Ferenczi': r'Ferenczi',
            'Lamarre': r'Lamarre', 'Karatani': r'Karatani', 'Beller': r'Beller', 'Lovink': r'Lovink', 'Musk/Thiel': r'Musk|Thiel'}
mentions = {}
for title, b in blocks.items():
    mentions[title] = sorted(k for k, rx in THINKERS.items() if re.search(rx, b))
tally = {}
for v in mentions.values():
    for k in v: tally[k] = tally.get(k, 0) + 1

# 2b. Curated book-to-lineage links, each from a public source cited in the article (publisher copy, reviews,
# interviews, tables of contents), not from reading the books. Values are Wikipedia article titles in PAGES.
CURATED = {
 'Affects & Dreams: a Manual for Becoming': ['Gilles Deleuze', 'Félix Guattari', 'Jacques Derrida'],
 'Where Does a Body Begin? Biology’s Function in Contemporary Capitalism': ['Nick Land', 'Body without organs', 'Karl Marx'],
 'Technically Man Dwells upon this Earth': ['Martin Heidegger', 'The Question Concerning Technology'],
 'Christian Eschatology of Artificial Intelligence: Pastoral Technologies of Cybernetic Flesh': ['Michel Foucault', 'Biopower', 'Governmentality'],
 'Dialogues on CoreCore & the Contemporary Online Avant-Garde': ['Corecore', 'Dada'],
 'Semiotics of the End: Essays on Capitalism and the Apocalypse': ['Mark Fisher', 'Capitalist Realism', 'Fredric Jameson', 'Slavoj Žižek', 'Franco Berardi'],
 'Unconscious/Television': ['Félix Guattari', 'Jacques Lacan', 'Sándor Ferenczi', 'Thomas Lamarre', 'Eduardo Viveiros de Castro'],
 'In the Delirium of the Simulation: Baudrillard Revisited': ['Jean Baudrillard', 'Simulacra and Simulation', 'François Laruelle', 'Gilles Deleuze', 'Karl Marx'],
 'Exocapitalism: Economies with Absolutely No Limits': ['Anti-Oedipus', 'Nick Land', 'Accelerationism', 'Karl Marx', 'McKenzie Wark'],
 'Multiplication of Organs Manifesto: Body, Technology, Identity, Desire': ['Gilles Deleuze', 'J. G. Ballard', 'Georges Bataille', 'Paul B. Preciado', 'Slavoj Žižek', 'Franco Berardi'],
 'SIAHKAL 2.0: An A.I. Resurrected Discourse on Marxism & Islam': ['Karl Marx', 'Kojin Karatani', 'Accelerationism'],
 'Empires Over Skin: How We Fashioned Our World': ['Karl Marx', 'Nick Land'],
 'Retrograde Prometheus: Subjectivity & Computation': ['Sigmund Freud', 'Jacques Lacan', 'Anti-Oedipus', 'Ontological turn'],
 'Of Enemies & Venison: First Materials for an Aztec Cosmotechnic': ['Yuk Hui', 'Martin Heidegger', 'Philippe Descola', 'Eduardo Viveiros de Castro', 'Ontological turn', 'Georges Bataille'],
 'The Future Is Not Lost: On Music, Technology and the Creation of New Worlds': ['Mark Fisher', 'Hauntology', 'Bernard Stiegler', 'Gilbert Simondon', 'Accelerationism'],
 'The Mouth That Eats Itself: Geography & the Problem of Space': ['Immanuel Kant'],
 'Traumachine: Artificial Intelligence & Techno-Fascism': ['Sigmund Freud', 'Accelerationism', 'Frédéric Neyrat'],
 'Will We Be Beautiful?': ['Karl Marx', 'Nick Land'],
}

# 3. Lineage graph over Wikipedia articles (links in article bodies, namespace 0).
PAGES = ['Gilles Deleuze', 'Félix Guattari', 'Anti-Oedipus', 'A Thousand Plateaus', 'Schizoanalysis', 'Body without organs',
         'Jean Baudrillard', 'Simulacra and Simulation', 'Hyperreality', 'Jean-François Lyotard', 'Libidinal Economy',
         'Nick Land', 'Cybernetic Culture Research Unit', 'Accelerationism', 'Hyperstition', 'Mark Fisher', 'Capitalist Realism',
         'Hauntology', 'Franco Berardi', 'Bernard Stiegler', 'Gilbert Simondon', 'Yuk Hui', 'Martin Heidegger',
         'The Question Concerning Technology', 'Jacques Lacan', 'Sigmund Freud', 'Sándor Ferenczi', 'Paul B. Preciado',
         'Michel Foucault', 'Biopower', 'Governmentality', 'François Laruelle', 'Non-philosophy', 'Karl Marx',
         'Slavoj Žižek', 'Fredric Jameson', 'Eduardo Viveiros de Castro', 'Philippe Descola', 'Ontological turn',
         'Jacques Derrida', 'Specters of Marx', 'Georges Bataille', 'J. G. Ballard', 'Kojin Karatani', 'Corecore',
         'Dada', 'Situationist International', 'Xenofeminism', 'Technofeudalism', 'Immanuel Kant', 'Roger Caillois',
         'Thomas Lamarre', 'Frédéric Neyrat', 'Benjamin Noys', 'Steven Shaviro', 'McKenzie Wark']
def links_of(title):
    out, cont = [], None
    while True:
        q = {'action': 'query', 'format': 'json', 'prop': 'links', 'titles': title, 'plnamespace': 0, 'pllimit': 'max', 'redirects': 1}
        if cont: q['plcontinue'] = cont
        name = 'wl_' + re.sub(r'\W+', '_', title) + (f'_{len(out)}' if cont else '') + '.json'
        j = json.loads(get('https://en.wikipedia.org/w/api.php?' + urllib.parse.urlencode(q), name))
        pg = next(iter(j['query']['pages'].values()))
        resolved = pg.get('title', title)
        out += [l['title'] for l in pg.get('links', [])]
        cont = j.get('continue', {}).get('plcontinue')
        if not cont: return resolved, out
resolved, L = {}, {}
for p in PAGES:
    r, ls = links_of(p); resolved[p] = r; L[p] = set(ls)
alias = {resolved[p]: p for p in PAGES}
edges = sorted({(a, alias[b]) for a in PAGES for b in L[a] if b in alias and alias[b] != a})
# PageRank by power iteration
n = len(PAGES); idx = {p: i for i, p in enumerate(PAGES)}; out = {p: [b for a, b in edges if a == p] for p in PAGES}
pr = [1 / n] * n
for _ in range(100):
    new = [0.15 / n] * n
    for p in PAGES:
        o = out[p]
        if not o:
            for i in range(n): new[i] += 0.85 * pr[idx[p]] / n
        else:
            for b in o: new[idx[b]] += 0.85 * pr[idx[p]] / len(o)
    pr = new
assert all(x in PAGES for v in CURATED.values() for x in v)
hits = {}
for v in CURATED.values():
    for x in v: hits[x] = hits.get(x, 0) + 1
rank = sorted(((PAGES[i], round(pr[i], 4)) for i in range(n)), key=lambda x: -x[1])
indeg = {p: sum(1 for a, b in edges if b == p) for p in PAGES}

# 4. Page views, monthly, all-agents=user, July 2015 (API start) to November 2026.
VIEWS = ['Accelerationism', 'Hauntology', 'Capitalist_Realism', 'Corecore', 'Hyperstition', 'Technofeudalism',
         'Nick_Land', 'Mark_Fisher', 'Jean_Baudrillard', 'Yuk_Hui', 'Gilles_Deleuze', 'Hyperreality']
# Former titles (page moves) are added so early years are not undercounted.
FORMER = {'Mark_Fisher': ['Mark_Fisher_(philosopher)', 'Mark_Fisher_(theorist)'], 'Capitalist_Realism': ['Capitalist_realism', 'Capitalist_Realism:_Is_There_No_Alternative%3F']}
views = {}
for a in VIEWS:
    views[a] = {}
    for t_ in [a] + FORMER.get(a, []):
        u = f'https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia/all-access/user/{t_}/monthly/2015070100/2026113000'
        try:
            # file names carry a hash: macOS file names are case-insensitive, and titles differ only in case
            j = json.loads(get(u, f'pv_{re.sub(r"[^A-Za-z0-9_]", "_", t_)}_{hashlib.md5(t_.encode()).hexdigest()[:6]}.json'))
            for it in j['items']: views[a][it['timestamp'][:6]] = views[a].get(it['timestamp'][:6], 0) + it['views']
        except Exception as e:
            print('pageviews', t_, e)
def yearly(d):
    y = {}
    for k, v in d.items():
        if k == 'error': continue
        y[k[:4]] = y.get(k[:4], 0) + v
    return y
vy = {a: yearly(d) for a, d in views.items()}
peak = {a: max(((k, v) for k, v in d.items() if k != 'error'), key=lambda x: x[1], default=None) for a, d in views.items()}

OUT = {'catalog': [{'title': t, 'author': a, 'year': y, 'theme': th, 'named': mentions[t], 'curated': CURATED[t]} for t, a, y, th in CATALOG],
       'tally': dict(sorted(tally.items(), key=lambda x: -x[1])),
       'graph': {'nodes': PAGES, 'resolved': resolved, 'edges': edges, 'pagerank': rank, 'indegree': indeg},
       'curated_hits': dict(sorted(hits.items(), key=lambda x: -x[1])), 'views_yearly': vy, 'views_monthly': {a: d for a, d in views.items()}, 'views_peak': peak,
       'fetched': 'December 21, 2026'}
json.dump(OUT, open(f'{HERE}/demo76_out.json', 'w'), indent=1, ensure_ascii=False)
print('books', len(CATALOG), 'years', {y: sum(1 for c in CATALOG if c[2] == y) for y in (2023, 2024, 2025, 2026)})
print('named in descriptions', OUT['tally'])
for t_, m in mentions.items(): print(' ', t_[:50], m)
print('curated hits', OUT['curated_hits']); print('graph edges', len(edges)); print('pagerank top 15', rank[:15])
print('indegree top', sorted(indeg.items(), key=lambda x: -x[1])[:12])
for a in VIEWS: print(a, {k: v for k, v in vy[a].items() if k >= '2016'}, 'peak', peak[a])
