# Demonstration for article 6.12: what the Hacker News "Best book you read in 2026?" thread (item 51008021)
# recommends, measured. Reads the thread and nine earlier book threads from the HN Algolia API (cached in the
# git-ignored scripts/demo85_cache/), finds the books in demo85_books.py in every comment, looks up first-publication
# years on Open Library, and writes derived numbers only (no comment text) to scripts/demo85_out.json.
# Usage: python3 scripts/demo85.py   (about two minutes cold, seconds warm)
import json, os, re, html, time, urllib.request, urllib.parse, unicodedata, collections, statistics
HERE = os.path.dirname(os.path.abspath(__file__)); CACHE = f'{HERE}/demo85_cache'; os.makedirs(CACHE, exist_ok=True)
exec(open(f'{HERE}/demo85_books.py').read())
UA = {'User-Agent': 'bitfilter-demo85/1.0 (research script; https://bitfilter.org)'}

def get(url, path):
    if not os.path.exists(path):
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r: open(path, 'wb').write(r.read())
        time.sleep(0.4)
    return json.load(open(path))

def fold(s):
    s = unicodedata.normalize('NFKD', s); s = ''.join(c for c in s if not unicodedata.combining(c))
    return s.lower().replace('_', ' ').replace('’', "'").replace('“', '"').replace('”', '"')

def clean(s): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', html.unescape(s or ''))).strip()

def comments(item):
    out = []
    def walk(x, d, top):
        for c in x.get('children', []) or []:
            if c.get('text'):
                t = top if d else c['id']
                out.append({'id': c['id'], 'author': c.get('author'), 'depth': d, 'top': t, 'time': c.get('created_at_i'), 'text': clean(c['text'])})
            walk(c, d + 1, top if d else c['id'])
    walk(item, 0, None)
    return out

PATS = []
for (title, author, g, lang, kind, cat, pat) in B:
    p = pat or r'\b' + re.escape(fold(title)) + r'\b'
    PATS.append(re.compile(p))

def find_books(cs):
    hits = collections.defaultdict(list)
    for c in cs:
        t = fold(c['text'])
        for i, p in enumerate(PATS):
            if p.search(t): hits[i].append(c)
    return hits

thread = get('https://hn.algolia.com/api/v1/items/51008021', f'{CACHE}/thread.json')
C = comments(thread)
words = sum(len(c['text'].split()) for c in C)
top = [c for c in C if c['depth'] == 0]
H = find_books(C)
rows = []
for i, (title, author, g, lang, kind, cat, pat) in enumerate(B):
    cs = H.get(i, [])
    users = {c['author'] for c in cs}
    top_users = {c['author'] for c in cs if c['depth'] == 0}
    rows.append({'i': i, 'title': title, 'author': author, 'gender': g, 'lang': lang, 'kind': kind, 'cat': cat,
                 'comments': len(cs), 'users': len(users), 'top_users': len(top_users),
                 'ids': [c['id'] for c in cs][:12]})
named = [r for r in rows if r['comments']]
missing = [r['title'] for r in rows if not r['comments']]

# Open Library: first publication year and work key, by title and author surname.
def ol(title, author):
    key = re.sub(r'[^a-z0-9]+', '_', fold(title))[:60]
    path = f'{CACHE}/ol_{key}.json'
    t = re.sub(r'\s*\(.*?\)|\s*/.*$', '', title)
    a = '' if author.startswith('(') or author.endswith('?') else author.split(',')[0].split(' and ')[0].split()[-1]
    q = {'title': t, 'limit': 5, 'fields': 'key,title,author_name,first_publish_year,edition_count'}
    if a: q['author'] = a
    try: d = get('https://openlibrary.org/search.json?' + urllib.parse.urlencode(q), path)
    except Exception as e: return None
    docs = [x for x in d.get('docs', []) if x.get('first_publish_year')]
    if not docs: return None
    best = max(docs, key=lambda x: x.get('edition_count', 0))
    return {'key': best['key'], 'year': best['first_publish_year'], 'ol_title': best.get('title'), 'ol_author': (best.get('author_name') or [''])[0], 'editions': best.get('edition_count', 0)}

for r in named:
    r['ol'] = ol(r['title'], r['author'])

# Distinct (user, book) recommendations: the unit for shares, so one enthusiastic subthread does not dominate.
pairs = collections.Counter()
for r in named:
    for c in H[r['i']]: pairs[(c['author'], r['i'])] += 1
P = list(pairs)
def share(field):
    cnt = collections.Counter(rows[i][field] for _, i in P)
    tot = sum(cnt.values()); return {k: [v, v / tot] for k, v in cnt.most_common()}

for r in named: r['year'] = YEARS.get(r['title'])
by_user_years = [rows[i]['year'] for _, i in P if rows[i].get('year') is not None]
decade = collections.Counter((y // 10) * 10 for y in by_user_years if y >= 1900)
pre1900 = sum(1 for y in by_user_years if y < 1900)

# Keywords about how people read.
def frac(pat):
    rx = re.compile(pat); n = sum(1 for c in C if rx.search(fold(c['text']))); return n
habits = {k: frac(p) for k, p in {
    'audiobook': r'audio ?books?|audible|narrat', 'ereader': r'kindle|e-?ink|kobo|xteink|e-?reader',
    'reread': r're-?read', 'ai': r'\b(ai|llms?|claude|chatgpt|gpt|agi)\b', 'hn_recommended': r'(on|from|by) hn\b|hacker ?news|hn recommend|hn poster',
    'translation': r'translat', 'tv_or_film': r'\b(tv|show|movie|film|series on|adaptation)\b'}.items()}

# Earlier threads: the same catalog applied to each, to see which 2026 favorites are perennial.
PREV = {2010: 1973516, 2011: 3395061, 2012: 4966230, 2019: 21900498, 2021: 29668228, 2022: 33849267, 2023: 38556188, 2024: 42268570, 2025: 46391572}
PREV_LABEL = {2019: 'decade, 2010–2019'}
prev = {}
for y, iid in PREV.items():
    it = get(f'https://hn.algolia.com/api/v1/items/{iid}', f'{CACHE}/prev_{iid}.json')
    cs = comments(it); h = find_books(cs)
    prev[y] = {'id': iid, 'title': it.get('title'), 'comments': len(cs), 'authors': len({c['author'] for c in cs}),
               'counts': {rows[i]['title']: len({c['author'] for c in v}) for i, v in h.items()}}

ranked = sorted(named, key=lambda r: (-r['users'], -r['comments'], r['title']))
top20 = ranked[:20]
persist = []
for r in ranked[:40]:
    persist.append({'title': r['title'], 'users_2026': r['users'], 'by_year': {y: prev[y]['counts'].get(r['title'], 0) for y in PREV}})
# Perennials: books named by at least one user in at least five of the nine earlier threads.
per = collections.Counter()
for y in PREV:
    for t, n in prev[y]['counts'].items():
        if n: per[t] += 1
perennials = [{'title': t, 'threads': n, 'in_2026': next((r['users'] for r in rows if r['title'] == t), 0)} for t, n in per.most_common() if n >= 5]

# Concentration: share of all (user, book) pairs taken by the top 10 books; books named by exactly one user.
ucount = sorted((r['users'] for r in named), reverse=True)
single = sum(1 for u in ucount if u == 1)

out = {
 'thread': {'id': 51008021, 'title': thread.get('title'), 'posted': thread.get('created_at'), 'points': thread.get('points'),
            'comments': len(C), 'top_level': len(top), 'authors': len({c['author'] for c in C}), 'words': words,
            'max_depth': max(c['depth'] for c in C) + 1, 'fetched': time.strftime('%Y-%m-%d')},
 'books': {'catalog': len(B), 'named': len(named), 'pairs': len(P), 'single_user_books': single,
           'top10_pair_share': sum(ucount[:10]) / sum(ucount), 'missing_from_text': missing},
 'ranked': [{k: r[k] for k in ('title', 'author', 'kind', 'cat', 'gender', 'lang', 'comments', 'users', 'top_users', 'ids')} | {'year': r.get('year'), 'ol': (r.get('ol') or {}).get('key')} for r in ranked],
 'shares': {'kind': share('kind'), 'cat': share('cat'), 'gender': share('gender'), 'lang': share('lang')},
 'years': {'median_first_published': statistics.median(by_user_years), 'pre1900': pre1900, 'by_decade': dict(sorted(decade.items())),
           'share_2020s': sum(1 for y in by_user_years if y >= 2020) / len(by_user_years), 'share_2025_26': sum(1 for y in by_user_years if y >= 2025) / len(by_user_years),
           'n_with_year': len(by_user_years)},
 'habits': habits,
 'prev': {y: {k: v for k, v in p.items() if k != 'counts'} | {'top': sorted(p['counts'].items(), key=lambda kv: -kv[1])[:12]} for y, p in prev.items()},
 'persist': persist, 'perennials': perennials,
}
json.dump(out, open(f'{HERE}/demo85_out.json', 'w'), indent=1, ensure_ascii=False)
print('comments', len(C), 'authors', out['thread']['authors'], 'named books', len(named), 'pairs', len(P))
for r in ranked[:30]: print(f"{r['users']:3d} {r['comments']:3d}  {r['title']} ({r.get('year')})")
print('shares', json.dumps(out['shares'], indent=0)[:1500])
print('years', out['years']); print('habits', habits); print('missing', missing)
print('perennials', perennials[:25])
