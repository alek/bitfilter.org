# Data for article 0.16: what philosophy journals wrote about, 2016 to 2026.
# python3 scripts/phil16_data.py CACHE_DIR  ->  scripts/phil_data.json
# Downloads the title and abstract of every article in 22 journals from Crossref (free, no key), then
# counts by year the papers whose title or abstract matches each topic's pattern. Shares are taken of
# papers with an abstract in Crossref; titles alone give the same picture with smaller numbers.
import json, os, re, sys, time, urllib.parse, urllib.request, html, collections

LANG = {  # journals specializing in language and meaning
    'Linguistics and Philosophy': '0165-0157', 'Mind & Language': '0268-1064', 'Semantics and Pragmatics': '1937-8912',
    'Journal of Semantics': '0167-5133', 'Natural Language Semantics': '0925-854X'}
GEN = {  # general philosophy journals
    'Synthese': '0039-7857', 'Philosophical Studies': '0031-8116', 'Erkenntnis': '0165-0106', 'Philosophy and Phenomenological Research': '0031-8205',
    'Noûs': '0029-4624', 'Inquiry': '0020-174X', 'Australasian Journal of Philosophy': '0004-8402', 'Philosophical Quarterly': '0031-8094',
    'Mind': '0026-4423', 'Journal of Philosophy': '0022-362X', 'Ergo': '2330-4014', 'Philosophers\' Imprint': '1533-628X', 'Analysis': '0003-2638',
    'Canadian Journal of Philosophy': '0045-5091', 'European Journal of Philosophy': '0966-8373', 'Philosophy Compass': '1747-9991', 'Topoi': '0167-7411'}
W = lambda *ws: re.compile(r'\b(' + '|'.join(ws) + r')\b', re.I)
TOPICS = {
    'llm': W(r'(large )?language models?', r'LLMs?', 'ChatGPT', r'chatbots?', r'GPT-?[34]\w*', 'generative AI', 'transformer models?'),
    'ai': W('artificial intelligence', r'AI', 'machine learning', r'neural networks?', r'(large )?language models?', r'LLMs?', 'ChatGPT', r'chatbots?'),
    'slur': W(r'slurs?', r'slurring', r'pejoratives?'),
    'dogwhistle': W(r'dog-?\s?whistles?', r'dogwhistles?', r'coded (speech|language)'),
    'propaganda': W('propaganda', r'misinformation', r'disinformation', r'conspiracy theor\w+', r'post-truth'),
    'engineering': W('conceptual engineering', 'conceptual ethics', r'ameliorat\w+'),
    'injustice': W(r'(testimonial|hermeneutical|epistemic|linguistic) injustice', r'silencing', r'hate speech', r'harmful speech'),
    'assertion': W(r'assertions?', r'speech acts?', r'illocution\w*'),
    'testimony': W('testimony'),
    'reference': W(r'reference', r'referential', r'proper names?', r'names'),
    'conditional': W(r'conditionals?', r'counterfactuals?'),
    'modal': W(r'epistemic modals?', r'modals', r'modality'),
    'generics': W(r'generics', r'generic (generalizations?|statements?|sentences?)'),
    'expressivism': W(r'expressivism', r'expressivist'),
    'metasemantics': W(r'metasemantics?', r'metasemantic'),
    'grounding': W(r'(symbol|vector) grounding', r'grounding problem'),
    'implicature': W(r'implicatures?', r'presuppositions?'),
}
YEARS = list(range(2016, 2027))
CACHE = sys.argv[1] if len(sys.argv) > 1 else '/tmp/phil16'
os.makedirs(CACHE, exist_ok=True)

def fetch(issn):
    path = os.path.join(CACHE, issn + '.json')
    if os.path.exists(path): return json.load(open(path))
    items, cursor = [], '*'
    while True:
        q = {'filter': f'issn:{issn},from-pub-date:2016-01-01,until-pub-date:2026-12-31,type:journal-article',
             'select': 'DOI,title,abstract,issued,published,author,container-title', 'rows': '1000', 'cursor': cursor}
        url = f'https://api.crossref.org/works?' + urllib.parse.urlencode(q)
        for attempt in range(5):
            try:
                d = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'bitfilter-zine-research/1.0'}), timeout=120))['message']; break
            except Exception as e:
                print('retry', issn, e); time.sleep(5 * (attempt + 1))
        else: raise SystemExit('Crossref failed for ' + issn)
        items += d['items']
        if not d['items'] or len(items) >= d['total-results']: break
        cursor = d['next-cursor']
    json.dump(items, open(path, 'w'))
    return items

def year(it):
    for k in ('published', 'issued'):
        p = it.get(k, {}).get('date-parts', [[None]])[0][0]
        if p: return p

clean = lambda s: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s or ''))).strip()
NOT_PAPER = re.compile(r'^(erratum|correction|retraction|editorial|book reviews?|books received|issue information|front matter|back matter|index|preface|introduction to the special issue|announcement|notes on contributors|acknowledg)', re.I)
out = {'years': YEARS, 'sets': {}, 'journals': {}, 'llm_titles': []}
seen = set()
for name, journals in (('lang', LANG), ('gen', GEN)):
    s = {'all': collections.Counter(), 'abstract': collections.Counter(), 'title_all': collections.Counter()}
    for k in TOPICS: s[k] = collections.Counter(); s['t_' + k] = collections.Counter()
    for jname, issn in journals.items():
        items = fetch(issn); n = 0
        for it in items:
            y = year(it); doi = it['DOI'].lower()
            title = clean(' '.join(it.get('title') or []))
            if y not in YEARS or doi in seen or not title or NOT_PAPER.match(title): continue
            seen.add(doi); n += 1
            ab = clean(it.get('abstract'))
            s['all'][y] += 1
            for k, rx in TOPICS.items():
                if rx.search(title): s['t_' + k][y] += 1
            if len(ab) > 200:
                s['abstract'][y] += 1
                for k, rx in TOPICS.items():
                    if rx.search(title + ' ' + ab): s[k][y] += 1
            if TOPICS['llm'].search(title + ' ' + ab) and y >= 2023:
                out['llm_titles'].append({'y': y, 'journal': jname, 'title': title, 'doi': doi, 'authors': [a.get('family', '') for a in it.get('author', [])]})
        out['journals'][jname] = n
        print(jname, issn, n)
    out['sets'][name] = {k: {y: v[y] for y in YEARS} for k, v in s.items()}
out['fetched'] = time.strftime('%Y-%m-%d')
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'phil_data.json'), 'w'), indent=1, ensure_ascii=False)
for name in ('lang', 'gen'):
    S = out['sets'][name]
    print(name, 'all', [S['all'][y] for y in YEARS]); print(name, 'abs', [S['abstract'][y] for y in YEARS])
    for k in TOPICS: print(f'{name} {k:13}', [S[k][y] for y in YEARS])
print('llm papers since 2023:', len(out['llm_titles']))
