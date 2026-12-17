# Demonstrations for article 4.12 (computational puzzles). Writes scripts/demo60_out.json.
# All parts are small and deterministic except the optional local-model probe (part 7), whose replies are cached.
# Run: python3 scripts/demo60.py [--no-llm]
import json, os, sys, time, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = {}

def mex(s):
    m = 0
    while m in s: m += 1
    return m

def period(seq, start_min=0, max_pre=None):
    """Smallest (pre, p) with seq[n] = seq[n+p] for all n >= pre in the computed range, checked over at least 3 periods."""
    N = len(seq)
    best = None
    for p in range(1, N // 4):
        # find smallest pre such that tail is p-periodic
        pre = N - p
        while pre > 0 and seq[pre - 1] == seq[pre - 1 + p]: pre -= 1
        if N - pre >= 3 * p + 20:
            if best is None or (pre + p) < sum(best): best = (pre, p)
    return best

# 1. Sprague-Grundy values: subtraction games and octal games (Kayles 0.77, Dawson's chess 0.137).
def subtraction(S, N):
    g = []
    for n in range(N):
        g.append(mex({g[n - s] for s in S if s <= n}))
    return g

def octal(code, N):
    # code: string like '0.77' ; digit d_k for removing k tokens: bit1 = may remove all of heap, bit2 = leave one heap, bit4 = leave two heaps
    digits = [int(c) for c in code.split('.')[1]]
    g = [0] * N
    for n in range(1, N):
        s = set()
        for k, d in enumerate(digits, start=1):
            if k > n: break
            r = n - k
            if d & 1 and r == 0: s.add(0)
            if d & 2 and r > 0: s.add(g[r])
            if d & 4 and r >= 2:
                for a in range(1, r // 2 + 1): s.add(g[a] ^ g[r - a])
        g[n] = mex(s)
    return g

N = 1200
sg = {}
for name, S in (('S={1,2,3}', (1, 2, 3)), ('S={1,3,4}', (1, 3, 4)), ('S={2,5,7}', (2, 5, 7)), ('S={1,4,9,16,...} (squares)', None)):
    if S is None:
        sq = [k * k for k in range(1, 40)]
        g = subtraction(sq, N)
        p = period(g)
        losing = [n for n in range(N) if g[n] == 0]
        sg[name] = {'first': g[:40], 'period': p, 'losing_upto_100': [n for n in losing if n <= 100], 'losing_count_upto_1199': len(losing)}
    else:
        g = subtraction(S, N); sg[name] = {'first': g[:40], 'period': period(g)}
for name, code in (('Kayles (0.77)', '0.77'), ("Dawson's chess (0.137)", '0.137'), ('Dawson\'s Kayles (0.07)', '0.07')):
    g = octal(code, N)
    sg[name] = {'first': g[:40], 'period': period(g), 'max': max(g)}
OUT['grundy'] = sg

# 2. Blue-red Hackenbush stalks: value by sign expansion, checked against brute-force play on sums.
from fractions import Fraction as F
def stalk_value(s):
    # s: string of 'B'/'R' from the ground up. Berlekamp's rule: integer part from the initial run, then halving.
    if not s: return F(0)
    first = s[0]; v = F(0); i = 0
    while i < len(s) and s[i] == first:
        v += 1 if first == 'B' else -1; i += 1
    step = F(1, 2)
    # the first change of color contributes half in the opposite direction, each later edge halves again
    for c in s[i:]:
        v += step if c == 'B' else -step
        step /= 2
    return v

from functools import lru_cache
@lru_cache(maxsize=None)
def wins(position, player):
    # position: tuple of stalk strings; player 'B' or 'R' to move; returns True if player to move wins (normal play)
    for k, s in enumerate(position):
        for j, c in enumerate(s):
            if c == player:
                nxt = list(position); nxt[k] = s[:j]
                nxt = tuple(sorted(x for x in nxt if x))
                if not wins(nxt, 'R' if player == 'B' else 'B'): return True
    return False
def outcome(position):
    pos = tuple(sorted(position))
    b, r = wins(pos, 'B'), wins(pos, 'R')
    return {(True, True): 'N', (True, False): 'L', (False, True): 'R', (False, False): 'P'}[(b, r)]
def sign_outcome(v):
    return 'P' if v == 0 else ('L' if v > 0 else 'R')
stalks = [''.join(p) for L in range(1, 5) for p in itertools.product('BR', repeat=L)]
agree = 0; total = 0; examples = []
import random
random.seed(12)
for _ in range(1500):
    k = random.randint(1, 3)
    pos = tuple(random.choice(stalks) for _ in range(k))
    v = sum((stalk_value(s) for s in pos), F(0))
    o = outcome(pos); total += 1; agree += (o == sign_outcome(v))
    if len(examples) < 6 and v == 0 and k >= 2: examples.append({'stalks': pos, 'value': str(v), 'outcome': o})
OUT['hackenbush'] = {'checked': total, 'agree': agree, 'zero_sum_examples': examples,
                     'values': {s: str(stalk_value(s)) for s in ['B', 'BR', 'BRR', 'BRB', 'BBR', 'BRRR', 'RBB', 'BRBR']}}

# 3. Life: glider and Gosper gun periods; Gardens of Eden on small tori.
def life_step(g):
    n = sum(np.roll(np.roll(g, i, 0), j, 1) for i in (-1, 0, 1) for j in (-1, 0, 1) if (i, j) != (0, 0))
    return ((n == 3) | ((g == 1) & (n == 2))).astype(np.uint8)
def detect(g0, maxp=60):
    g = g0.copy()
    cells0 = np.argwhere(g0)
    for t in range(1, maxp + 1):
        g = life_step(g)
        c = np.argwhere(g)
        if len(c) == len(cells0):
            d = c.min(0) - cells0.min(0)
            if np.array_equal(c - d, cells0 - 0) or np.array_equal(np.sort(c - d, axis=0), np.sort(cells0, axis=0)):
                if set(map(tuple, c - d)) == set(map(tuple, cells0)): return t, d.tolist()
    return None
board = np.zeros((40, 40), np.uint8)
for r, c in ((0, 1), (1, 2), (2, 0), (2, 1), (2, 2)): board[10 + r, 10 + c] = 1
OUT_life = {'glider': detect(board)}
gun = ['........................O...........', '......................O.O...........', '............OO......OO............OO', '...........O...O....OO............OO',
       'OO........O.....O...OO..............', 'OO........O...O.OO....O.O...........', '..........O.....O.......O...........', '...........O...O....................', '............OO......................']
G = np.zeros((80, 120), np.uint8)
for r, row in enumerate(gun):
    for c, ch in enumerate(row):
        if ch == 'O': G[5 + r, 5 + c] = 1
pop = []
g = G.copy()
for t in range(241):
    # clear the far edge so escaping gliders do not wrap around
    g[:, 100:] = 0; g[70:, :] = 0
    pop.append(int(g[:, :100].sum())); g = life_step(g)
OUT_life['gun_population'] = pop
# Gun period: the population of the gun region (left 40 columns) repeats with period 30
reg = []; g = G.copy()
for t in range(200):
    reg.append(g[:20, :40].copy()); g = life_step(g); g[:, 100:] = 0; g[70:, :] = 0
gp = next(p for p in range(1, 100) if all(np.array_equal(reg[t], reg[t + p]) for t in range(60, 100)))
OUT_life['gun_period'] = gp

def torus_eden(n):
    # count n x n torus configurations with no predecessor under Life (all 2^(n*n) states)
    N = n * n; M = 1 << N
    idx = np.arange(M, dtype=np.uint32)
    bits = ((idx[:, None] >> np.arange(N, dtype=np.uint32)) & 1).astype(np.uint8).reshape(M, n, n)
    nb = sum(np.roll(np.roll(bits, i, 1), j, 2) for i in (-1, 0, 1) for j in (-1, 0, 1) if (i, j) != (0, 0))
    nxt = ((nb == 3) | ((bits == 1) & (nb == 2))).reshape(M, N).astype(np.uint32)
    img = (nxt << np.arange(N, dtype=np.uint32)).sum(1)
    reach = np.zeros(M, bool); reach[img] = True
    return {'n': n, 'states': M, 'gardens_of_eden': int(M - reach.sum()), 'fraction': float(1 - reach.mean()),
            'fixed_points': int((img == idx).sum())}
t0 = time.time()
OUT_life['torus'] = [torus_eden(3), torus_eden(4)]
OUT_life['torus_seconds'] = round(time.time() - t0, 1)
OUT['life'] = OUT_life

# 4. Look-and-say: growth ratio approaching Conway's constant.
def say(s):
    out = []; i = 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]: j += 1
        out.append(str(j - i)); out.append(s[i]); i = j
    return ''.join(out)
s = '1'; L = [1]
for k in range(55):
    s = say(s); L.append(len(s))
CONWAY = 1.303577269034296
OUT['look_and_say'] = {'lengths': L, 'ratios_last': [L[k + 1] / L[k] for k in range(45, 55)], 'conway_constant': CONWAY,
                      'digits_ever': sorted(set(s))}

# 5. Pentominoes in a 6x10 box by Knuth's Algorithm X (dancing-links logic with dict-of-sets).
P = {'F': ['.##', '##.', '.#.'], 'I': ['#####'], 'L': ['####', '#...'], 'N': ['##..', '.###'], 'P': ['##', '##', '#.'], 'T': ['###', '.#.', '.#.'],
     'U': ['#.#', '###'], 'V': ['#..', '#..', '###'], 'W': ['#..', '##.', '.##'], 'X': ['.#.', '###', '.#.'], 'Y': ['..#.', '####'], 'Z': ['##.', '.#.', '.##']}
def orients(rows):
    cells = {(r, c) for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == '#'}
    out = set()
    for _ in range(2):
        for _ in range(4):
            cells = {(c, -r) for r, c in cells}
            mr = min(r for r, c in cells); mc = min(c for r, c in cells)
            out.add(frozenset((r - mr, c - mc) for r, c in cells))
        cells = {(r, -c) for r, c in cells}
    return out
R, C = 6, 10
rows = {}
for name, shape in P.items():
    os_ = orients(shape)
    for o in os_:
        h = max(r for r, c in o) + 1; w = max(c for r, c in o) + 1
        for r0 in range(R - h + 1):
            for c0 in range(C - w + 1):
                cols = [name] + [(r0 + r, c0 + c) for r, c in o]
                rows[(name, o, r0, c0)] = cols
# break symmetry: restrict X to the top-left quarter (r0 < 2, c0 < 4) so each solution is counted once up to the 4 symmetries of the box
rows = {k: v for k, v in rows.items() if not (k[0] == 'X' and not (k[2] <= 1 and k[3] <= 3))}
# In a 6x10 box the centre of the X can never lie on a mirror line (rows 2.5, columns 4.5), so this picks exactly one solution from each symmetry class.
Xc = {}
for k, v in rows.items():
    for col in v: Xc.setdefault(col, set()).add(k)
def solve(X, Y, sol, count, first):
    if not X:
        count[0] += 1
        if first[0] is None: first[0] = list(sol)
        return
    c = min(X, key=lambda c: len(X[c]))
    for r in list(X[c]):
        sol.append(r)
        cols = []
        for j in Y[r]:
            for i in X[j]:
                for k in Y[i]:
                    if k != j: X[k].remove(i)
            cols.append(X.pop(j))
        solve(X, Y, sol, count, first)
        for j in reversed(Y[r]):
            X[j] = cols.pop()
            for i in X[j]:
                for k in Y[i]:
                    if k != j: X[k].add(i)
        sol.pop()
t0 = time.time(); cnt = [0]; first = [None]
solve(Xc, rows, [], cnt, first)
el = time.time() - t0
grid = [['.'] * C for _ in range(R)]
for (name, o, r0, c0) in first[0]:
    for r, c in o: grid[r0 + r][c0 + c] = name
OUT['pentomino'] = {'solutions_with_X_in_quarter': cnt[0], 'seconds': round(el, 1), 'first': [''.join(r) for r in grid], 'rows': len(rows)}

# 6. A puzzle composed for this article: 'Halve or Two-Power'.
# A position is one or more heaps. A move either removes 1, 2, 4, 8, ... tokens (a power of two) from one heap,
# or splits one heap into two non-empty heaps of DIFFERENT sizes (Grundy's game move). Normal play: the player who cannot move loses.
def g_puzzle(N):
    g = [0] * N
    for n in range(1, N):
        s = set(); p = 1
        while p <= n: s.add(g[n - p]); p *= 2
        for a in range(1, (n + 1) // 2):
            if a != n - a: s.add(g[a] ^ g[n - a])
        g[n] = mex(s)
    return g
gp_ = g_puzzle(4000)
zeros_all = [n for n in range(1, 4000) if gp_[n] == 0]
zeros = [n for n in zeros_all if n < 400]
OUT['puzzle'] = {'first': gp_[:40], 'second_player_wins_upto_399': zeros, 'period': period(gp_), 'checked_upto': 4000,
                 'second_player_wins_upto_3999': len(zeros_all), 'last_zero_below_4000': zeros_all[-1] if zeros_all else None, 'max_value_below_4000': max(gp_),
                 'q1': 'smallest single heap n >= 1 that is a second-player win', 'a1': zeros[0] if zeros else None,
                 'q2': 'winning move from heaps 5, 6, 7', 'grundy_5_6_7': [gp_[5], gp_[6], gp_[7]], 'xor': gp_[5] ^ gp_[6] ^ gp_[7]}
# find a winning move from (5,6,7)
def moves(n):
    p = 1
    while p <= n: yield ('remove', p, (n - p,)); p *= 2
    for a in range(1, (n + 1) // 2):
        if a != n - a: yield ('split', a, (a, n - a))
wm = []
heaps = (5, 6, 7)
for i, n in enumerate(heaps):
    for kind, k, res in moves(n):
        rest = [h for j, h in enumerate(heaps) if j != i] + [x for x in res if x > 0]
        x = 0
        for h in rest: x ^= gp_[h]
        if x == 0: wm.append({'heap': n, 'move': kind, 'k': k, 'result': sorted(rest)})
OUT['puzzle']['winning_moves_5_6_7'] = wm

# 6b. Knuth's "Claude's Cycles" (2026): the construction for odd m, as printed in Knuth's note, checked for m = 3..41.
def claude_cycles(m):
    succ = []
    for c in range(3):
        nxt = {}
        for i in range(m):
            for j in range(m):
                for k in range(m):
                    s = (i + j + k) % m
                    if s == 0: d = '012' if j == m - 1 else '210'
                    elif s == m - 1: d = '210' if i == 0 else '120'
                    else: d = '201' if i == m - 1 else '102'
                    x = [i, j, k]; x[int(d[c])] = (x[int(d[c])] + 1) % m
                    nxt[(i, j, k)] = (tuple(x), int(d[c]))
        succ.append(nxt)
    # each cycle Hamiltonian?
    ham = []
    for nxt in succ:
        v = (0, 0, 0); seen = 0
        while True:
            v = nxt[v][0]; seen += 1
            if v == (0, 0, 0): break
        ham.append(seen == m ** 3)
    # arcs partitioned: at every vertex the three cycles use three different directions
    part = all(len({succ[c][v][1] for c in range(3)}) == 3 for v in succ[0])
    return all(ham) and part, ham
KC = {m: claude_cycles(m) for m in range(3, 42)}
OUT['claude_cycles'] = {'odd_valid': [m for m in KC if m % 2 and KC[m][0]], 'odd_invalid': [m for m in KC if m % 2 and not KC[m][0]],
                        'even_valid': [m for m in KC if m % 2 == 0 and KC[m][0]], 'even_hamiltonian_counts': {m: sum(KC[m][1]) for m in KC if m % 2 == 0}}

# 7. A local model on altered classic puzzles (small sample; answers checked by code or by hand where stated).
QS = [
 ('nim', 'In normal-play Nim with heaps of 3, 5 and 6 tokens, a move removes any positive number of tokens from one heap and the player who takes the last token wins. Does the first player or the second player win with perfect play? Answer with one word: first or second.', 'second'),
 ('nim2', 'In normal-play Nim with heaps of 3, 5 and 7 tokens, a move removes any positive number of tokens from one heap and the player who takes the last token wins. Does the first player or the second player win with perfect play? Answer with one word: first or second.', 'first'),
 ('sub134', 'A pile has 7 tokens. Players alternate removing exactly 1, 3 or 4 tokens. The player who cannot move loses. Does the first player or the second player win with perfect play? Answer with one word: first or second.', 'second' if subtraction((1, 3, 4), 8)[7] == 0 else 'first'),
 ('river', 'A farmer must cross a river with a wolf, a goat and a cabbage. His boat is large enough to carry the farmer and all three at once. The wolf would eat the goat and the goat would eat the cabbage if left alone without the farmer. What is the smallest number of one-way crossings needed to get everything across? Answer with a number.', '1'),
 ('monty', 'You pick door 1 of three doors; one hides a car. The host does not know where the car is, opens door 3 at random, and it happens to show a goat. Should you switch to door 2? What is the probability of winning if you switch? Answer with a fraction.', '1/2'),
 ('hanoi', 'Tower of Hanoi with 4 disks and 3 pegs, standard rules. What is the minimum number of moves? Answer with a number.', '15'),
 ('hanoi_free', 'Tower of Hanoi with 4 disks and 3 pegs, but in this version any disk may be placed on top of any other disk, larger or smaller. Moving one top disk at a time, what is the minimum number of moves to move the whole tower from peg A to peg C in the same order (largest at the bottom)? Answer with a number.', '7'),
 ('hack', 'Blue-red Hackenbush: a single stalk standing on the ground has, from the ground up, a blue edge, then a red edge, then a red edge. What is its game value as a number?', '1/4'),
 ('letters', 'How many times does the letter r appear in the word "strawberry"? Answer with a number.', '3'),
 ('alice', 'Alice has 4 brothers and she also has 1 sister. How many sisters does Alice\'s brother have? Answer with a number.', '2')]
assert stalk_value('BRR') == F(1, 4)
CACHE = f'{HERE}/demo60_llm_cache.json'
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
res = []
if '--no-llm' not in sys.argv:
    import urllib.request
    for key, q, ans in QS:
        for trial in range(3):
            ck = f'{key}|{trial}'
            if ck not in cache:
                body = {'model': 'qwen3.5:9b', 'messages': [{'role': 'user', 'content': q + ' Reply with the answer only.'}], 'stream': False, 'think': False,
                        'options': {'temperature': 0 if trial == 0 else 0.8, 'seed': trial, 'num_predict': 60}}
                req = urllib.request.Request('http://localhost:11434/api/chat', json.dumps(body).encode(), {'Content-Type': 'application/json'})
                t0 = time.time()
                try:
                    r = json.load(urllib.request.urlopen(req, timeout=180))['message']['content']
                except Exception as e:
                    r = f'ERROR {e}'
                cache[ck] = {'reply': r, 'seconds': round(time.time() - t0, 1)}
                json.dump(cache, open(CACHE, 'w'), indent=1)
for key, q, ans in QS:
    reps = [cache.get(f'{key}|{t}', {}).get('reply') for t in range(3)]
    def norm(x):
        if x is None: return None
        x = x.strip().lower().replace('*', '').rstrip('.').strip()
        return x
    # Scoring: the first token of the reply, stripped of punctuation, must equal the expected answer.
    # (A first version also accepted prefix and substring matches, which wrongly passed '10' for '1', '73' for '7'
    # and a rambling reply that happened to contain '1/4'; it was replaced before any result was used.)
    def first_tok(x):
        t = norm(x).split()
        return t[0].strip('.,;:!?') if t else ''
    ok = [None if r is None else first_tok(r) == ans.lower() for r in reps]
    res.append({'key': key, 'expected': ans, 'replies': reps, 'correct': ok})
OUT['llm'] = {'model': 'qwen3.5:9b', 'results': res}
json.dump(OUT, open(f'{HERE}/demo60_out.json', 'w'), indent=1, default=str)
print(json.dumps({k: (v if k not in ('llm',) else [(r['key'], r['correct']) for r in v['results']]) for k, v in OUT.items() if k != 'look_and_say'}, default=str)[:6000])
print('look-and-say ratios', OUT['look_and_say']['ratios_last'][-3:])
