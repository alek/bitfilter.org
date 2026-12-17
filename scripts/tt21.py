# Experiments for article 1.05 (type theory and category theory). Writes scripts/tt_data.json.
# A. Curry-Howard by numbers: random implicational formulas (uniform binary trees, leaves uniform over k variables).
#    Classical truth by truth table; intuitionistic provability (= the type is inhabited) by Dyckhoff's G4ip,
#    a terminating contraction-free sequent calculus. Also counts "simple" tautologies (goal among premises).
# B. Checking needs computing: normal-form size and normalisation time of Church-numeral terms (untyped NbE),
#    showing tiny well-typed terms whose normal forms grow as towers of exponentials.
import json, os, random, sys, time
from functools import lru_cache
sys.setrecursionlimit(1000000)
HERE = os.path.dirname(os.path.abspath(__file__))
random.seed(21)

# ---------- A ----------
cat = [1]
for i in range(1, 80): cat.append(sum(cat[j] * cat[i - 1 - j] for j in range(i)))
def tree(n, k):
    """Uniform binary tree with n leaves (n-1 implications), leaves uniform over k variables."""
    if n == 1: return random.randrange(k)
    m = n - 1; r = random.randrange(cat[m]); acc = 0
    for i in range(m):
        acc += cat[i] * cat[m - 1 - i]
        if r < acc: return (tree(i + 1, k), tree(m - i, k))
def classical(f, k):
    full = (1 << (1 << k)) - 1
    var = [sum(1 << a for a in range(1 << k) if a >> v & 1) for v in range(k)]
    def ev(g): return var[g] if isinstance(g, int) else ((~ev(g[0])) | ev(g[1])) & full
    return ev(f) == full
budget = [0]
class Out(Exception): pass
@lru_cache(maxsize=None)
def prove(ctx, goal):
    budget[0] += 1
    if budget[0] > 3000000: raise Out
    ctx = set(ctx)
    # invertible: p, p->B  =>  p, B  (repeat)
    changed = True
    while changed:
        changed = False
        for f in list(ctx):
            if isinstance(f, tuple) and isinstance(f[0], int) and f[0] in ctx:
                ctx.discard(f); ctx.add(f[1]); changed = True
    if isinstance(goal, tuple):  # right implication, invertible
        return prove(frozenset(ctx | {goal[0]}), goal[1])
    if goal in ctx: return True
    for f in ctx:  # (C->D)->B
        if isinstance(f, tuple) and isinstance(f[0], tuple):
            (C, D), B = f
            rest = ctx - {f}
            if prove(frozenset(rest | {(D, B)}), (C, D)) and prove(frozenset(rest | {B}), goal): return True
    return False
def intuitionistic(f):
    budget[0] = 0; prove.cache_clear()
    try: return prove(frozenset(), f)
    except Out: return None
def simple(f):
    prem = set()
    while isinstance(f, tuple): prem.add(f[0]); f = f[1]
    return f in prem
def show(f, names='pqrstuvwxyzab'):
    if isinstance(f, int): return names[f]
    l = show(f[0], names); return (f'({l})' if isinstance(f[0], tuple) else l) + ' → ' + show(f[1], names)

# sanity checks
P, Q = 0, 1
peirce = (((P, Q), P), P)
assert classical(peirce, 2) and intuitionistic(peirce) is False
assert intuitionistic(((P, Q), ((Q, 2), (P, 2)))) and classical(((P, Q), ((Q, 2), (P, 2))), 3)
assert not classical((((P, Q), Q), Q), 2)
assert classical((((P, Q), Q), ((Q, P), P)), 2) and intuitionistic((((P, Q), Q), ((Q, P), P))) is False

A = []; examples = {}
SIZES = [3, 5, 8, 12, 16, 20, 25, 30, 40]; KS = [1, 2, 3, 4, 6, 8, 12]; N = 20000
t0 = time.time()
for k in KS:
    for n in SIZES:
        c = i = s = unk = 0; ex = []
        for _ in range(N):
            f = tree(n, k)
            cl = classical(f, k)
            if not cl: continue
            c += 1; s += simple(f)
            it = intuitionistic(f)
            if it is None: unk += 1
            elif it: i += 1
            elif len(ex) < 3 and n <= 8: ex.append(show(f))
        A.append(dict(k=k, leaves=n, samples=N, classical=c, intuitionistic=i, simple=s, unknown=unk))
        if ex: examples[f'{k},{n}'] = ex
        print(k, n, c, i, s, unk, f'{time.time() - t0:.0f}s', flush=True)

# ---------- B ----------
# Untyped lambda terms in de Bruijn form; normalisation by evaluation with closures.
class Lam:
    __slots__ = ('b',)
    def __init__(s, b): s.b = b
class App:
    __slots__ = ('f', 'a')
    def __init__(s, f, a): s.f, s.a = f, a
def ev(t, env):
    if isinstance(t, int): return env[-1 - t]
    if isinstance(t, Lam): return ('clo', t.b, env)
    f = ev(t.f, env); a = ev(t.a, env)
    return apply_(f, a)
def apply_(f, a):
    if f[0] == 'clo': return ev(f[1], f[2] + (a,))
    return ('neu', f, a)
cnt = [0]
def quote(v, lvl):
    cnt[0] += 1
    if v[0] == 'clo': return Lam(quote(apply_(v, ('var', lvl)), lvl + 1))
    if v[0] == 'var': return lvl - 1 - v[1]
    return App(quote(v[1], lvl), quote(v[2], lvl))
def size(t):
    n = 0; st = [t]
    while st:
        x = st.pop(); n += 1
        if isinstance(x, Lam): st.append(x.b)
        elif isinstance(x, App): st += [x.f, x.a]
    return n
def church(n):
    b = 0
    for _ in range(n): b = App(1, b)
    return Lam(Lam(b))
two = church(2)
def apps(*ts):
    t = ts[0]
    for u in ts[1:]: t = App(t, u)
    return t
def main_b():
    global B
    B = []
    # Tower: 2 2 ... 2 (h copies) = 2^^h as a Church numeral (application of numerals is exponentiation).
    for h in range(1, 6):
        term = apps(*([two] * h)); n_val = None
        if h >= 5:
            B.append(dict(kind='tower', height=h, term_size=size(term), nf_size=None, seconds=None)); continue
        cnt[0] = 0; t1 = time.time(); nf = quote(ev(term, ()), 0); dt = time.time() - t1
        B.append(dict(kind='tower', height=h, term_size=size(term), nf_size=size(nf), seconds=round(dt, 4)))
        print('tower', h, size(term), size(nf), dt, flush=True)
    # Exponentials 2^n via (n 2): normal form size and time, to show checking a definitional equality costs evaluation.
    for n in range(1, 17):
        term = App(church(n), two)
        t1 = time.time(); nf = quote(ev(term, ()), 0); dt = time.time() - t1
        B.append(dict(kind='exp', n=n, term_size=size(term), nf_size=size(nf), seconds=round(dt, 5)))
        print('exp', n, size(term), size(nf), round(dt, 4), flush=True)
    json.dump(dict(curry_howard=A, examples=examples, normal_forms=B), open(os.path.join(HERE, 'tt_data.json'), 'w'), indent=1)
    print('done', f'{time.time() - t0:.0f}s')

import threading
threading.stack_size(1 << 29)
th = threading.Thread(target=main_b); th.start(); th.join()
