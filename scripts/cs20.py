# Experiments for article 1.04 (unsolved problems in computer science): python3 scripts/cs20.py
# A. Random 3-SAT phase transition: for n variables and clause ratio alpha = m/n, the share of satisfiable instances
#    and the work (DPLL branching decisions) a simple complete solver needs. Hardness peaks near alpha ~ 4.27.
# B. Busy Beaver: enumerate every 2-state and 3-state, 2-symbol Turing machine (with a halt transition), run each from a
#    blank tape for up to a step cap, and record the longest-running halting machine and how many never halt within the cap.
# Writes scripts/cs_data.json. Each part has a time budget.
import json, os, random, time, itertools
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'cs_data.json')
T0 = time.time(); data = {}
save = lambda: json.dump(data, open(OUT, 'w'), indent=1)

# ---------- A. 3-SAT ----------
def dpll(clauses, n):
    # iterative-recursive DPLL with unit propagation and a most-occurrences branching rule; returns (sat, decisions)
    decisions = 0
    def simplify(cls, lit):
        out = []
        for c in cls:
            if lit in c: continue
            if -lit in c:
                c = [x for x in c if x != -lit]
                if not c: return None
            out.append(c)
        return out
    def solve(cls):
        nonlocal decisions
        while True:
            unit = next((c[0] for c in cls if len(c) == 1), None)
            if unit is None: break
            cls = simplify(cls, unit)
            if cls is None: return False
        if not cls: return True
        cnt = {}
        for c in cls:
            w = 1 if len(c) == 3 else 3
            for x in c: cnt[x] = cnt.get(x, 0) + w
        lit = max(cnt, key=lambda x: cnt[x] + cnt.get(-x, 0) * 0.9)
        for l in (lit, -lit):
            decisions += 1
            s = simplify(cls, l)
            if s is not None and solve(s): return True
        return False
    return solve([list(c) for c in clauses]), decisions

if 'sat' not in data:
    rng = random.Random(20); rows = []; t = time.time()
    for n in (25, 50, 75, 100):
        for a10 in range(30, 61, 2):
            if time.time() - t > 15 * 60: break
            a = a10 / 10; m = round(a * n); sats = 0; work = []
            reps = 60 if n < 75 else 30
            for _ in range(reps):
                cls = [[v * rng.choice((1, -1)) for v in rng.sample(range(1, n + 1), 3)] for _ in range(m)]
                s, dcount = dpll(cls, n); sats += s; work.append(dcount)
            work.sort()
            rows.append({'n': n, 'alpha': a, 'p_sat': sats / reps, 'median_decisions': work[len(work) // 2], 'mean_decisions': sum(work) / len(work)})
        print('sat n', n, f'{time.time() - t:.0f}s', flush=True)
    data['sat'] = rows; save()

# ---------- B. Busy Beaver ----------
def run(tm, cap):
    tape = {}; pos = 0; st = 0; steps = 0
    while steps < cap:
        sym = tape.get(pos, 0); w, mv, nx = tm[st * 2 + sym]
        steps += 1
        if nx == -1: return steps
        tape[pos] = w; pos += mv; st = nx
    return None
def busy(k, cap):
    acts = [(w, mv, nx) for w in (0, 1) for mv in (-1, 1) for nx in list(range(k)) + [-1]]
    best = 0; best_tm = None; halting = 0; looping = 0; total = 0; hist = {}
    # normalise: the first transition (state 0, symbol 0) writes 1 and moves right to state 1 (or halts); others are enumerated
    firsts = [(1, 1, 1 if k > 1 else -1), (1, 1, -1)]
    for first in firsts:
        for rest in itertools.product(acts, repeat=2 * k - 1):
            tm = (first,) + rest; total += 1
            r = run(tm, cap)
            if r is None: looping += 1
            else:
                halting += 1; hist[r] = hist.get(r, 0) + 1
                if r > best: best, best_tm = r, tm
    return {'states': k, 'machines': total, 'halting': halting, 'not_halted_by_cap': looping, 'cap': cap, 'max_steps': best, 'champion': best_tm, 'steps_hist': {str(k_): v for k_, v in sorted(hist.items())}}
if 'bb' not in data:
    t = time.time(); data['bb'] = []
    for k, cap in ((2, 100), (3, 200)):
        r = busy(k, cap); data['bb'].append(r); save()
        print('bb', k, {x: r[x] for x in ('machines', 'halting', 'not_halted_by_cap', 'max_steps')}, f'{time.time() - t:.0f}s', flush=True)
data['elapsed'] = time.time() - T0; save(); print('done', f'{time.time() - T0:.0f}s')
