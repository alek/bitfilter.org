# Demonstrations for article 3.11 (event and being, from Heidegger to the present).
# python3 scripts/demo47.py -> scripts/demo47_out.json. Seconds; OpenAlex counts are fetched once
# (about 14 requests) and cached in scripts/event_openalex.json.
import json, os, time, urllib.request, itertools
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = {}

# ---------------------------------------------------------------- 1. publication counts (OpenAlex)
CACHE = f'{HERE}/event_openalex.json'
def oa(filt):
    u = 'https://api.openalex.org/works?group_by=publication_year&filter=' + filt
    for _ in range(4):
        try:
            d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'bitfilter-demo47'}), timeout=30))
            return {int(g['key']): g['count'] for g in d['group_by']}
        except Exception: time.sleep(3)
    raise SystemExit('OpenAlex unavailable: ' + u)
TERMS = {  # title_and_abstract phrase searches
    'Heidegger + Ereignis': 'heidegger,title_and_abstract.search:ereignis',
    'Badiou + event': 'badiou,title_and_abstract.search:event',
    'Deleuze + event': 'deleuze,title_and_abstract.search:event',
    'saturated phenomenon': '%22saturated%20phenomenon%22|%22saturated%20phenomena%22',
    'onto-theology': '%22onto-theology%22|%22ontotheology%22',
    'weak theology': '%22weak%20theology%22|%22theology%20of%20the%20event%22',
    'process theology': '%22process%20theology%22|%22process%20theism%22',
    'open theism': '%22open%20theism%22|%22openness%20of%20god%22',
    'divine simplicity': '%22divine%20simplicity%22',
    'classical theism': '%22classical%20theism%22',
    'ontology of events': '%22ontology%20of%20events%22|%22metaphysics%20of%20events%22|%22event%20ontology%22',
    'process philosophy': '%22process%20philosophy%22|%22process%20ontology%22',
}
if os.path.exists(CACHE):
    C = json.load(open(CACHE))
    for lab, q in TERMS.items():
        if lab not in C["terms"]: C["terms"][lab] = oa(f"title_and_abstract.search:{q},publication_year:1990-2025"); time.sleep(0.6)
    json.dump(C, open(CACHE, "w"), indent=1)
else:
    C = {'retrieved': time.strftime('%Y-%m-%d'), 'terms': {}}
    for lab, q in TERMS.items():
        C['terms'][lab] = oa(f'title_and_abstract.search:{q},publication_year:1990-2025'); time.sleep(0.6)
    json.dump(C, open(CACHE, 'w'), indent=1)
def window(d, a, b): return sum(v for k, v in d.items() if a <= int(k) <= b)
C['summary'] = {lab: {'1990-1999': window(d, 1990, 1999), '2000-2009': window(d, 2000, 2009), '2010-2019': window(d, 2010, 2019),
                      '2020-2025': window(d, 2020, 2025)} for lab, d in C['terms'].items()}
OUT['counts'] = C

# ---------------------------------------------------------------- 2. Badiou's typology of multiples in a toy situation
# Hereditarily finite sets as frozensets. A situation S is a set; its 'state' is the set of its subsets.
# For x in S: normal if x is also a subset of S (presented and represented); singular if x is presented
# but not a subset of S. A subset of S that is not an element is excrescent (represented, not presented).
# Evental site (Being and Event, Meditation 16): x in S none of whose elements belong to S.
E = frozenset()
def fs(*a): return frozenset(a)
a, b, c = fs(E), fs(fs(E)), fs(E, fs(E))          # 1 = {0}, {1}, 2 = {0, 1}
p = fs(fs(fs(fs(E))))                             # a multiple whose element {{{0}}} is not in the situation
S = fs(E, a, c, p)
def name(x, depth=0):
    if x == E: return '∅'
    return '{' + ', '.join(sorted(name(y) for y in x)) + '}'
rows = []
for x in sorted(S, key=lambda z: (len(name(z)), name(z))):
    presented = True; represented = x <= S
    kind = 'normal' if represented else 'singular'
    site = (len(x) > 0 and all(y not in S for y in x))
    rows.append({'multiple': name(x), 'kind': kind, 'evental_site': site})
subsets = [fs(*s) for r in range(len(S) + 1) for s in itertools.combinations(S, r)]
excrescent = [name(s) for s in subsets if s not in S]
OUT['typology'] = {'situation': name(S), 'rows': rows, 'n_subsets': len(subsets), 'n_excrescent': len(excrescent),
                   'excess': f'{len(S)} elements, {len(subsets)} subsets'}

# ---------------------------------------------------------------- 3. the event's matheme and non-well-founded sets
# Badiou writes the event at site X as e_X = {x in X, e_X}: a multiple that belongs to itself. The axiom of
# foundation forbids it; Aczel's anti-foundation axiom (AFA) admits it, with identity given by bisimulation.
# Sets are represented as accessible pointed graphs: node -> list of children (its elements).
def wellfounded(g, root):
    seen, stack = set(), set()
    def dfs(n):
        if n in stack: return False
        if n in seen: return True
        stack.add(n); ok = all(dfs(m) for m in g[n]); stack.discard(n); seen.add(n); return ok
    return dfs(root)
def bisimilar(g1, r1, g2, r2):
    # greatest bisimulation by refinement on the disjoint union
    nodes = [(1, n) for n in g1] + [(2, n) for n in g2]
    ch = {(1, n): [(1, m) for m in g1[n]] for n in g1}; ch.update({(2, n): [(2, m) for m in g2[n]] for n in g2})
    R = {(u, v) for u in nodes for v in nodes}
    changed = True; rounds = 0
    while changed:
        changed = False; rounds += 1
        for (u, v) in list(R):
            ok = all(any((x, y) in R for y in ch[v]) for x in ch[u]) and all(any((x, y) in R for x in ch[u]) for y in ch[v])
            if not ok: R.discard((u, v)); changed = True
    return ((1, r1), (2, r2)) in R, rounds
graphs = {
    'Ω = {Ω}': ({'o': ['o']}, 'o'),
    'Ω′ = {{Ω′}}': ({'p': ['q'], 'q': ['p']}, 'p'),
    'two-element set {∅, {∅}}': ({'t': ['z', 'w'], 'w': ['z'], 'z': []}, 't'),
    'event e = {x₁, x₂, e} at site {x₁, x₂}': ({'e': ['x1', 'x2', 'e'], 'x1': [], 'x2': ['x1']}, 'e'),
    'event e′ = {x₁, x₂, {x₁, x₂, e′}}': ({'f': ['y1', 'y2', 'g'], 'g': ['y1', 'y2', 'f'], 'y1': [], 'y2': ['y1']}, 'f'),
}
OUT['afa'] = {'wellfounded': {k: wellfounded(*v) for k, v in graphs.items()}}
pairs = [('Ω = {Ω}', 'Ω′ = {{Ω′}}'), ('event e = {x₁, x₂, e} at site {x₁, x₂}', 'event e′ = {x₁, x₂, {x₁, x₂, e′}}'),
         ('Ω = {Ω}', 'event e = {x₁, x₂, e} at site {x₁, x₂}')]
OUT['afa']['bisimilar'] = [{'a': x, 'b': y, 'same_set_under_AFA': bisimilar(*graphs[x], *graphs[y])[0]} for x, y in pairs]

# ---------------------------------------------------------------- 4. three criteria of event identity on one scenario
# Davidson's sphere: in one minute a metal sphere rotates 35 degrees and warms by one degree. Which events are there?
# Quine (and the later Davidson): events are spatiotemporal contents -> same region, same event.
# Kim: an event is an object having a property at a time -> rotating and warming differ.
# Early Davidson: same causes and same effects -> the rotation and the warming have different effects.
scenario = [('rotation', 'sphere', (0, 60), 'rotates', {'causes': {'push'}, 'effects': {'sound'}}),
            ('warming', 'sphere', (0, 60), 'warms', {'causes': {'flame'}, 'effects': {'expansion'}})]
def count(key): return len({key(e) for e in scenario})
OUT['identity'] = {'Quine (region)': count(lambda e: (e[1], e[2])), 'Kim (object, property, time)': count(lambda e: (e[1], e[3], e[2])),
                   'Davidson 1969 (causes, effects)': count(lambda e: (frozenset(e[4]['causes']), frozenset(e[4]['effects'])))}

json.dump(OUT, open(f'{HERE}/demo47_out.json', 'w'), indent=1, ensure_ascii=False)
print(json.dumps({k: v for k, v in OUT.items() if k != 'counts'}, indent=1, ensure_ascii=False))
print(json.dumps(C['summary'], indent=1))
