# Demonstrations for article 6.03 (formal methods for AI-generated code, systems and hardware).
# Run: scripts/demo75_cache/venv/bin/python scripts/demo75.py   (needs z3-solver; the venv is gitignored)
# Every check here is small: the whole script runs in well under a minute on a laptop.
# 1. One two-process mutual-exclusion protocol (Peterson's) and a plausible one-line reordering of it, checked four ways:
#    explicit-state search (TLC-style), SAT/SMT bounded model checking, k-induction, and IC3/PDR-style invariant
#    inference (z3's Spacer engine for constrained Horn clauses).
# 2. State explosion: reachable states of the N-process filter lock for N = 2..5.
# 3. Vacuity: an over-constrained environment assumption makes the buggy protocol "verify"; a cover check exposes it.
# 4. A weak specification: "the output is sorted" admits an implementation that returns zeros.
# 5. Floating point: z3's IEEE-754 theory finds float32 inputs that break associativity and x * (1/x) = 1.
# 6. A braking controller proved safe for its modeled sampling period, and the counterexample when the real
#    period is twice as long: a proof about the model, not the machine.
import json, os, time, itertools
from collections import deque
import z3

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = {'z3_version': z3.get_version_string()}

# ---------------------------------------------------------------- 1. Peterson's protocol, four ways
# pc: 0 idle, 1 first write, 2 second write, 3 critical. Correct order: flag[i] := 1, then turn := j.
# The "reordered" variant sets turn before flag, a change that looks harmless and is not.
def steps(state, reordered):
    pc, flag, turn = list(state[0]), list(state[1]), state[2]
    for i in (0, 1):
        j = 1 - i; p, f, t = pc[:], flag[:], turn
        if pc[i] == 0:
            if reordered: t = j
            else: f[i] = 1
            p[i] = 1
        elif pc[i] == 1:
            if reordered: f[i] = 1
            else: t = j
            p[i] = 2
        elif pc[i] == 2:
            if flag[j] == 0 or turn == i: p[i] = 3
            else: continue                      # waiting: no step for this process
        elif pc[i] == 3:
            f[i] = 0; p[i] = 0
        yield i, (tuple(p), tuple(f), t)

INIT = ((0, 0), (0, 0), 0)
def bfs(reordered):
    t0 = time.time(); seen = {INIT: None}; q = deque([INIT]); bad = None
    while q:
        s = q.popleft()
        if s[0] == (3, 3): bad = s; break
        for i, n in steps(s, reordered):
            if n not in seen: seen[n] = (s, i); q.append(n)
    trace = []
    if bad:
        s = bad
        while seen[s]: prev, i = seen[s]; trace.append(f'P{i}'); s = prev
        trace.reverse()
    return {'states': len(seen), 'violation': bad is not None, 'trace': trace, 'sec': round(time.time() - t0, 4)}

OUT['explicit'] = {'correct': bfs(False), 'reordered': bfs(True)}

# Symbolic encoding for z3: state variables per step.
def vars_at(k):
    return (z3.Int(f'pc0_{k}'), z3.Int(f'pc1_{k}'), z3.Int(f'f0_{k}'), z3.Int(f'f1_{k}'), z3.Int(f't_{k}'))
def init(s):
    return z3.And(s[0] == 0, s[1] == 0, s[2] == 0, s[3] == 0, s[4] == 0)
def dom(s):
    return z3.And(*[z3.And(x >= 0, x <= 3) for x in s[:2]], *[z3.Or(x == 0, x == 1) for x in s[2:]])
def trans(s, n, reordered):
    pc, f, t = [s[0], s[1]], [s[2], s[3]], s[4]
    pcn, fn, tn = [n[0], n[1]], [n[2], n[3]], n[4]
    moves = []
    for i in (0, 1):
        j = 1 - i
        keep_j = z3.And(pcn[j] == pc[j], fn[j] == f[j])
        a = z3.And(pc[i] == 0, pcn[i] == 1, keep_j,
                   *( [tn == j, fn[i] == f[i]] if reordered else [fn[i] == 1, tn == t] ))
        b = z3.And(pc[i] == 1, pcn[i] == 2, keep_j,
                   *( [fn[i] == 1, tn == t] if reordered else [tn == j, fn[i] == f[i]] ))
        c = z3.And(pc[i] == 2, z3.Or(f[j] == 0, t == i), pcn[i] == 3, keep_j, fn[i] == f[i], tn == t)
        d = z3.And(pc[i] == 3, pcn[i] == 0, fn[i] == 0, keep_j, tn == t)
        moves += [a, b, c, d]
    return z3.Or(*moves)
def bad(s): return z3.And(s[0] == 3, s[1] == 3)

def bmc(reordered, kmax=12):
    t0 = time.time()
    for k in range(kmax + 1):
        S = [vars_at(i) for i in range(k + 1)]
        so = z3.Solver()
        so.add(init(S[0]), *[dom(x) for x in S], *[trans(S[i], S[i + 1], reordered) for i in range(k)], bad(S[k]))
        if so.check() == z3.sat:
            return {'depth': k, 'found': True, 'sec': round(time.time() - t0, 3)}
    return {'depth': kmax, 'found': False, 'sec': round(time.time() - t0, 3)}

OUT['bmc'] = {'correct': bmc(False), 'reordered': bmc(True)}

def kinduction(reordered, kmax=12):
    t0 = time.time(); cti1 = None
    for k in range(1, kmax + 1):
        S = [vars_at(i) for i in range(k + 1)]
        so = z3.Solver()
        so.add(*[dom(x) for x in S], *[trans(S[i], S[i + 1], reordered) for i in range(k)],
               *[z3.Not(bad(S[i])) for i in range(k)], bad(S[k]))
        so.add(z3.Distinct(*[z3.Sum(x[0] * 1000 + x[1] * 100 + x[2] * 10 + x[3] * 2 + x[4]) for x in S]))  # simple paths
        if so.check() == z3.unsat:
            return {'k': k, 'proved': True, 'cti_at_k1': cti1, 'sec': round(time.time() - t0, 3)}
        if k == 1:
            m = so.model(); cti1 = [{n: m.eval(v).as_long() for n, v in zip(('pc0', 'pc1', 'f0', 'f1', 'turn'), x)} for x in S]
    return {'k': kmax, 'proved': False, 'cti_at_k1': cti1, 'sec': round(time.time() - t0, 3)}

OUT['kinduction'] = {'correct': kinduction(False, kmax=30)}

# The four-clause invariant Spacer reports (below), transcribed by hand, is 1-inductive and implies mutual exclusion.
def strengthened(s):
    pc0, pc1, f0, f1, t = s
    return z3.And(z3.Or(pc0 == 0, f0 == 1), z3.Or(pc1 == 0, f1 == 1),
                  z3.Not(z3.And(pc1 == 3, t == 0, pc0 >= 2)), z3.Not(z3.And(pc1 >= 2, t == 1, pc0 == 3)))
def one_inductive(J):
    a, b = vars_at('x'), vars_at('y')
    s1 = z3.Solver(); s1.add(init(a), z3.Not(J(a)))
    s2 = z3.Solver(); s2.add(dom(a), dom(b), J(a), trans(a, b, False), z3.Not(J(b)))
    s3 = z3.Solver(); s3.add(dom(a), J(a), bad(a))
    return {'initiation': s1.check() == z3.unsat, 'consecution': s2.check() == z3.unsat, 'implies_safety': s3.check() == z3.unsat}
OUT['strengthened'] = {'mutex_alone': one_inductive(lambda s: z3.Not(bad(s))), 'spacer_invariant': one_inductive(strengthened)}

def spacer(reordered):
    t0 = time.time()
    fp = z3.Fixedpoint(); fp.set(engine='spacer')
    I = z3.IntSort()
    Inv = z3.Function('Inv', I, I, I, I, I, z3.BoolSort()); Err = z3.Function('Err', z3.BoolSort())
    fp.register_relation(Inv, Err)
    s = vars_at('a'); n = vars_at('b')
    fp.declare_var(*s, *n)
    fp.rule(Inv(*s), init(s))
    fp.rule(Inv(*n), [Inv(*s), dom(s), dom(n), trans(s, n, reordered)])
    fp.rule(Err(), [Inv(*s), bad(s)])
    r = fp.query(Err())
    res = {'result': 'unsafe' if r == z3.sat else 'safe', 'sec': round(time.time() - t0, 3)}
    if r == z3.unsat:
        inv = fp.get_answer()
        res['invariant'] = str(z3.simplify(inv)).replace('\n', ' ')[:600]
        res['invariant_size'] = len(str(inv))
    return res

OUT['spacer'] = {'correct': spacer(False), 'reordered': spacer(True)}

# ---------------------------------------------------------------- 2. State explosion (filter lock, N processes)
def filter_lock_states(N, cap=3_000_000):
    # Each process: level l (0..N-1 or N for critical), sub-step 0 (set level/victim) or 1 (waiting).
    t0 = time.time()
    init_s = (tuple([0] * N), tuple([0] * N), tuple([-1] * (N - 1)))   # level, phase, victim per level 1..N-1
    seen = {init_s}; q = deque([init_s]); viol = False
    while q:
        lv, ph, vic = q.popleft()
        if sum(1 for x in lv if x == N) > 1: viol = True
        for i in range(N):
            L = list(lv); P = list(ph); V = list(vic)
            if lv[i] == N:                  # leave critical section
                L[i] = 0; P[i] = 0
            elif ph[i] == 0:                # announce next level and become victim there
                nl = lv[i] + 1
                if nl == N: L[i] = N
                else: L[i] = nl; V[nl - 1] = i; P[i] = 1
            else:                           # wait at level lv[i]
                l = lv[i]
                if V[l - 1] == i and any(lv[k] >= l for k in range(N) if k != i): continue
                P[i] = 0
                if l == N - 1: L[i] = N
            ns = (tuple(L), tuple(P), tuple(V))
            if ns not in seen:
                seen.add(ns); q.append(ns)
                if len(seen) > cap: return {'N': N, 'states': len(seen), 'capped': True, 'sec': round(time.time() - t0, 2)}
    return {'N': N, 'states': len(seen), 'violation': viol, 'sec': round(time.time() - t0, 2)}

OUT['explosion'] = [filter_lock_states(N) for N in (2, 3, 4, 5)]

# ---------------------------------------------------------------- 3. Vacuity
def bmc_with(reordered, assume, cover=None, k=12):
    S = [vars_at(i) for i in range(k + 1)]
    base = [init(S[0]), *[dom(x) for x in S], *[trans(S[i], S[i + 1], reordered) for i in range(k)], *[assume(x) for x in S]]
    so = z3.Solver(); so.add(*base, z3.Or(*[bad(x) for x in S])); viol = so.check() == z3.sat
    out = {'violation_found': viol}
    if cover:
        so = z3.Solver(); so.add(*base, z3.Or(*[cover(x) for x in S])); out['cover_reachable'] = so.check() == z3.sat
    return out

# An "environment assumption" that process 1 never sets its flag: plausible-looking, and it silently removes process 1.
OUT['vacuity'] = {
    'no_assumption': bmc_with(True, lambda s: z3.BoolVal(True), cover=lambda s: s[1] == 3),
    'overconstrained': bmc_with(True, lambda s: s[3] == 0, cover=lambda s: s[1] == 3),
}

# ---------------------------------------------------------------- 4. A weak specification
def weak_spec_demo(n=4):
    xs = [z3.Int(f'x{i}') for i in range(n)]
    zeros = [z3.IntVal(0)] * n                     # the "implementation": return n zeros
    sorted_ = lambda ys: z3.And(*[ys[i] <= ys[i + 1] for i in range(n - 1)])
    def perm(a, b):
        return z3.And(*[z3.Sum([z3.If(a[i] == v, 1, 0) for i in range(n)]) == z3.Sum([z3.If(b[i] == v, 1, 0) for i in range(n)]) for v in a + b])
    s1 = z3.Solver(); s1.add(z3.Not(sorted_(zeros)))
    weak = s1.check() == z3.unsat                    # proves: for all inputs, output is sorted
    s2 = z3.Solver(); s2.add(z3.Not(z3.And(sorted_(zeros), perm(xs, zeros))))
    r = s2.check(); cex = [s2.model().eval(x).as_long() for x in xs] if r == z3.sat else None
    return {'weak_spec_proved': weak, 'strong_spec_counterexample': cex}

OUT['weak_spec'] = weak_spec_demo()

# ---------------------------------------------------------------- 5. Floating point
def fp_demo():
    F = z3.FPSort(8, 24); rm = z3.RNE()
    a, b, c, x = z3.FP('a', F), z3.FP('b', F), z3.FP('c', F), z3.FP('x', F)
    fin = lambda v: z3.And(z3.Not(z3.fpIsNaN(v)), z3.Not(z3.fpIsInf(v)), z3.fpIsNormal(v))
    out = {}
    s = z3.Solver()
    s.add(fin(a), fin(b), fin(c), z3.fpAbs(a) < 1000, z3.fpAbs(b) < 1000, z3.fpAbs(c) < 1000,
          z3.fpAbs(a) > 0.001, z3.fpAbs(b) > 0.001, z3.fpAbs(c) > 0.001,
          z3.Not(z3.fpEQ(z3.fpAdd(rm, z3.fpAdd(rm, a, b), c), z3.fpAdd(rm, a, z3.fpAdd(rm, b, c)))))
    t0 = time.time()
    if s.check() == z3.sat:
        m = s.model(); out['assoc'] = {k: float(z3.simplify(z3.fpToReal(m.eval(v))).as_decimal(12).rstrip('?'))
                                       for k, v in (('a', a), ('b', b), ('c', c))}
    out['assoc_sec'] = round(time.time() - t0, 2)
    s = z3.Solver(); one = z3.FPVal(1.0, F)
    s.add(fin(x), x > 1, x < 2, z3.Not(z3.fpEQ(z3.fpMul(rm, x, z3.fpDiv(rm, one, x)), one)))
    t0 = time.time()
    if s.check() == z3.sat:
        out['recip'] = float(z3.simplify(z3.fpToReal(s.model().eval(x))).as_decimal(12).rstrip('?'))
    out['recip_sec'] = round(time.time() - t0, 2)
    return out

OUT['float'] = fp_demo()

# ---------------------------------------------------------------- 6. A braking controller and its sampling period
# Gap g to an obstacle, speed v >= 0. Every T seconds the controller accelerates at A if
#   g > v^2/(2B) + (A/B + 1) * (A T^2 / 2 + v T)        (the standard safe-distance guard)
# and otherwise brakes at -B. Invariant: g > v^2 / (2B), i.e. the car can always still stop.
def braking(A=2.0, B=5.0, T=0.1, real_T=0.1):
    g, v, t, gt, vt = z3.Reals('g v t gt vt')
    A_, B_, T_ = z3.RealVal(A), z3.RealVal(B), z3.RealVal(T)
    inv = lambda gg, vv: gg > vv * vv / (2 * B_)
    guard = g > v * v / (2 * B_) + (A_ / B_ + 1) * (A_ * T_ * T_ / 2 + v * T_)
    accel = z3.And(guard, vt == v + A_ * t, gt == g - (v * t + A_ * t * t / 2))
    brake = z3.And(vt == v - B_ * t, vt >= 0, gt == g - (v * t - B_ * t * t / 2))
    s = z3.Solver()
    s.add(inv(g, v), v >= 0, t >= 0, t <= z3.RealVal(real_T), z3.Or(accel, brake), z3.Not(inv(gt, vt)))
    t0 = time.time(); r = s.check(); out = {'modeled_T': T, 'real_T': real_T, 'proved': r == z3.unsat, 'sec': round(time.time() - t0, 3)}
    if r == z3.sat:
        m = s.model()
        out['cex'] = {k: round(float(m.eval(x).as_fraction()), 4) for k, x in (('g', g), ('v', v), ('t', t), ('g_after', gt), ('v_after', vt))}
    return out

OUT['braking'] = [braking(real_T=0.1), braking(real_T=0.2)]

json.dump(OUT, open(f'{HERE}/demo75_out.json', 'w'), indent=1)
print(json.dumps(OUT, indent=1))
