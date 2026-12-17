# Demonstrations for article 2.11 (the reception of Wittgenstein since 2000).
# python3 scripts/demo35.py -> scripts/demo35_out.json. Seconds; the OpenAlex counts are fetched once
# (about 20 requests) and cached in scripts/witt_openalex.json.
import json, os, time, urllib.request, urllib.parse, warnings
import numpy as np
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = {}

# ---------------------------------------------------------------- 1. publication counts (OpenAlex)
CACHE = f'{HERE}/witt_openalex.json'
def oa(filt):
    u = 'https://api.openalex.org/works?group_by=publication_year&filter=' + filt
    for _ in range(4):
        try:
            d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'bitfilter-demo35'}), timeout=30))
            return {int(g['key']): g['count'] for g in d['group_by']}
        except Exception: time.sleep(3)
    raise SystemExit('OpenAlex unavailable: ' + u)
if os.path.exists(CACHE): C = json.load(open(CACHE))
else:
    C = {'retrieved': time.strftime('%Y-%m-%d'), 'title': {}, 'ai': {}}
    for name in ('wittgenstein', 'heidegger', 'frege', 'quine', 'husserl', 'derrida'):
        C['title'][name] = oa(f'title.search:{name},publication_year:2000-2025'); time.sleep(0.5)
    for lab, q in (('language model', '%22language%20model%22'), ('artificial intelligence', '%22artificial%20intelligence%22'),
                   ('rule-following', '%22rule-following%22|%22rule%20following%22'), ('hinge', 'hinge'),
                   ('resolute', '%22resolute%20reading%22'), ('ordinary language', '%22ordinary%20language%22')):
        C['ai'][lab] = oa(f'title_and_abstract.search:wittgenstein,title_and_abstract.search:{q},publication_year:2000-2025'); time.sleep(0.5)
    json.dump(C, open(CACHE, 'w'), indent=1)
OUT['counts'] = C

# ---------------------------------------------------------------- 2. plus, quus and a learner
# Kripke's quus: x quus y = x + y if x, y < 57, else 5. Training data: every sum with both
# arguments below 57, on which plus and quus agree. Which rule does each learner extend?
from sklearn.neural_network import MLPRegressor
from sklearn.tree import DecisionTreeRegressor
from sklearn.neighbors import KNeighborsRegressor
from sklearn.linear_model import LinearRegression
X = np.array([(x, y) for x in range(57) for y in range(57)], float); Y = X.sum(1)
tests = [(68, 57), (100, 100), (500, 3)]
def quus(x, y): return x + y if x < 57 and y < 57 else 5
learners = {
    'linear regression': LinearRegression(),
    'neural net (2 x 64, ReLU)': MLPRegressor((64, 64), max_iter=3000, random_state=0),
    'neural net (2 x 64, tanh)': MLPRegressor((64, 64), activation='tanh', max_iter=3000, random_state=0),
    'decision tree': DecisionTreeRegressor(random_state=0),
    '5 nearest neighbors': KNeighborsRegressor(5),
}
q = {}
for n, m in learners.items():
    m.fit(X / 56.0, Y)
    tr = float(np.abs(m.predict(X / 56.0) - Y).max())
    q[n] = dict(train_max_err=tr, preds=[float(m.predict(np.array([t]) / 56.0)[0]) for t in tests])
OUT['quus'] = dict(tests=tests, plus=[a + b for a, b in tests], quus=[quus(a, b) for a, b in tests], learners=q)

# ---------------------------------------------------------------- 3. family resemblance
# PI 66-67: "games" share no single feature, only overlapping similarities. A hand-made feature table.
F = ['competition', 'winning and losing', 'skill', 'luck', 'teams', 'ball', 'board or cards', 'amusement', 'rules written down', 'physical exertion', 'played alone', 'pretending']
G = {
 'chess':            [1, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 0],
 'poker':            [1, 1, 1, 1, 0, 0, 1, 1, 1, 0, 0, 0],
 'patience':         [0, 1, 1, 1, 0, 0, 1, 1, 1, 0, 1, 0],
 'football':         [1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 0, 0],
 'throwing a ball against a wall': [0, 0, 1, 0, 0, 1, 0, 1, 0, 1, 1, 0],
 'ring-a-ring-a-roses': [0, 0, 0, 0, 1, 0, 0, 1, 0, 1, 0, 1],
 'tennis':           [1, 1, 1, 0, 0, 1, 0, 1, 1, 1, 0, 0],
 'house (make-believe)': [0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1],
 'roulette':         [1, 1, 0, 1, 0, 1, 0, 1, 1, 0, 0, 0],
 'tabletop role-playing': [0, 0, 1, 1, 1, 0, 0, 1, 1, 0, 0, 1],
 'Olympic marathon': [1, 1, 1, 0, 0, 0, 0, 0, 1, 1, 0, 0],
 'video game, single player': [0, 1, 1, 1, 0, 0, 0, 1, 1, 0, 1, 1],
}
M = np.array(list(G.values())); names = list(G)
common = [F[j] for j in range(len(F)) if M[:, j].all()]
J = (M @ M.T) / np.maximum(1, (M[:, None, :] | M[None, :, :]).sum(2))
# components of the graph "share at least half their features" (Jaccard >= 0.4)
adj = (J >= 0.4) & ~np.eye(len(M), dtype=bool)
seen, comps = set(), []
for i in range(len(M)):
    if i in seen: continue
    st, c = [i], []
    while st:
        k = st.pop()
        if k in seen: continue
        seen.add(k); c.append(names[k]); st += [j for j in np.where(adj[k])[0] if j not in seen]
    comps.append(c)
far = np.unravel_index(np.argmin(J + np.eye(len(M)) * 9), J.shape)
OUT['family'] = dict(features=F, games=names, common=common, components=comps, n_edges=int(adj.sum() // 2),
                     least_alike=[names[far[0]], names[far[1]], float(J[far])],
                     feature_share={F[j]: int(M[:, j].sum()) for j in range(len(F))}, jaccard=J.round(2).tolist())

json.dump(OUT, open(f'{HERE}/demo35_out.json', 'w'), indent=1)
print(json.dumps(OUT['quus'], indent=1)); print({k: v for k, v in OUT['family'].items() if k != 'jaccard'})
print({k: sum(v.values()) for k, v in C['title'].items()}, {k: sum(v.values()) for k, v in C['ai'].items()})
