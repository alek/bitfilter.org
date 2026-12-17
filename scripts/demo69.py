# Demonstrations for article 5.09 (postmetaphysical thinking). python3 scripts/demo69.py [--fetch]
# 1. OpenAlex counts of works per year for eight terms (title/abstract/fulltext search), cached in demo69_out.json.
# 2. Putnam's "how many objects?" world under three composition rules (metaontology, part 4).
# 3. The catuskoti as Belnap-Dunn four-valued logic (FDE), after Priest and Garfield (part 9).
# Runs in seconds from the cache; --fetch makes eight requests to the public OpenAlex API (no key, no email).
import json, os, sys, time, itertools, urllib.request, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = f'{HERE}/demo69_out.json'
TERMS = ['postmetaphysical', 'metaontology', 'metametaphysics', 'weak thought', 'quantifier variance', 'postsecular', 'metamodernism', 'new realism']
D = json.load(open(OUT)) if os.path.exists(OUT) else {}

if '--fetch' in sys.argv or 'openalex' not in D:
    oa = {}
    for t in TERMS:
        u = 'https://api.openalex.org/works?group_by=publication_year&search=' + urllib.parse.quote(f'"{t}"')
        r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'bitfilter-demo69'}), timeout=60))
        oa[t] = {int(g['key']): g['count'] for g in r['group_by'] if g['key'].isdigit()}
        time.sleep(1)
    D['openalex'] = {t: {str(y): c for y, c in sorted(v.items())} for t, v in oa.items()}
    D['openalex_fetched'] = time.strftime('%Y-%m-%d')

# Summaries: totals 1980-2025 and share of each term's works since 2015.
S = {}
for t, v in D['openalex'].items():
    v = {int(y): c for y, c in v.items()}
    tot = sum(c for y, c in v.items() if 1980 <= y <= 2025)
    since = sum(c for y, c in v.items() if 2015 <= y <= 2025)
    peak = max((c, y) for y, c in v.items() if 1980 <= y <= 2025) if tot else (0, None)
    S[t] = {'total_1980_2025': tot, 'share_since_2015': round(since / tot, 3) if tot else None, 'peak_year': peak[1], 'peak_count': peak[0]}
D['openalex_summary'] = S

# 2. Putnam's world of three simples x1, x2, x3 (Putnam, "Truth and Convention", 1987; Hirsch 2011).
atoms = ['x1', 'x2', 'x3']
subsets = [frozenset(c) for n in range(1, 4) for c in itertools.combinations(atoms, n)]
D['putnam'] = {
    'nihilism (only simples)': len(atoms),
    'universalism (every fusion)': len(subsets),
    'contact rule (x1-x2 touch, x3 apart)': len([s for s in subsets if len(s) == 1 or s == frozenset({'x1', 'x2'})]),
    'with the null object (Polish logician)': len(subsets) + 1}

# 3. Catuskoti in FDE. Values: T (true only), F (false only), B (both), N (neither); designated = T, B.
# A sentence is represented by (told_true, told_false). The four corners of "x exists" are:
# 1 A, 2 not-A, 3 A and not-A, 4 neither A nor not-A (read as not-A and not-not-A).
vals = {'T': (1, 0), 'F': (0, 1), 'B': (1, 1), 'N': (0, 0)}
inv = {v: k for k, v in vals.items()}
def neg(a): return (a[1], a[0])
def conj(a, b): return (a[0] & b[0], a[1] | b[1])
def des(a): return a[0] == 1
rows = []
for k, A in vals.items():
    c1 = A; c2 = neg(A); c3 = conj(A, neg(A)); c4 = conj(neg(A), neg(neg(A)))
    rows.append({'A': k, 'corners': [inv[c] for c in (c1, c2, c3, c4)], 'designated': [des(c) for c in (c1, c2, c3, c4)]})
D['catuskoti'] = rows
json.dump(D, open(OUT, 'w'), indent=1)
for t, s in S.items(): print(t, s)
print(D['putnam'])
for r in rows: print(r)
