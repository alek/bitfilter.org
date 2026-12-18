# Demonstrations for article 5.12 (human and AI proofs of the top open problems). Runs in seconds.
# 1. abc triples: for coprime a + b = c with c <= N, the quality q = log c / log rad(abc). The abc conjecture
#    says q > 1 + eps happens only finitely often for each eps; the experiment counts how often q > 1 at all.
# 2. Artin's primitive-root conjecture: the share of primes p <= N for which 2 is a primitive root,
#    against Artin's constant 0.3739558...
# 3. The tracker itself: counts by who solved, by type of proof and by field, from its public data file
#    (scripts/demo72_tracker.json, copied from defensesindepth.bio/mathocalypse-tracker/data.js on December 18, 2026).
import json, math, os
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))

def spf_table(n):
    s = list(range(n + 1))
    for i in range(2, int(n ** 0.5) + 1):
        if s[i] == i:
            for j in range(i * i, n + 1, i):
                if s[j] == j: s[j] = i
    return s

N = 30_000
S = spf_table(N)
def rad(n):
    r = 1
    while n > 1:
        p = S[n]; r *= p
        while n % p == 0: n //= p
    return r
import numpy as np
R = np.array([0] + [rad(i) for i in range(1, N + 1)], dtype=np.int64)

hits = []
for c in range(3, N + 1):
    a = np.arange(1, c // 2 + 1)
    r = R[a] * R[c - a] * R[c]            # equals rad(abc) when a, b, c are pairwise coprime
    for ai in a[r < c]:                    # quality > 1 needs rad(abc) < c; rare, so test coprimality only here
        ai = int(ai)
        if math.gcd(ai, c) == 1:
            rr = int(R[ai] * R[c - ai] * R[c])
            hits.append((math.log(c) / math.log(rr), ai, c - ai, c))
hits.sort(reverse=True)
by_decade = Counter()
for q, a, b, c in hits: by_decade[len(str(c))] += 1
abc = {
    'N': N,
    'pairs_checked': sum(c // 2 for c in range(3, N + 1)),
    'hits_q_gt_1': len(hits),
    'hits_q_gt_1_2': sum(1 for h in hits if h[0] > 1.2),
    'hits_q_gt_1_4': sum(1 for h in hits if h[0] > 1.4),
    'top': [{'q': round(q, 4), 'a': a, 'b': b, 'c': c} for q, a, b, c in hits[:8]],
    'by_digits': dict(sorted(by_decade.items())),
    'scatter': [[c, round(q, 4)] for q, a, b, c in hits],
}

# Artin: 2 is a primitive root mod p iff 2^((p-1)/ell) != 1 mod p for every prime ell dividing p - 1.
M = 2_000_000
sm = spf_table(M)
primes = [p for p in range(3, M + 1) if sm[p] == p]
def is_prim_root(g, p):
    n = p - 1; m = n
    while m > 1:
        ell = sm[m]
        if pow(g, n // ell, p) == 1: return False
        while m % ell == 0: m //= ell
    return True
ARTIN = 0.3739558136
checkpoints = [10**3, 10**4, 10**5, 10**6, 2 * 10**6]
flags = [is_prim_root(2, p) for p in primes]
artin, i, cnt = [], 0, 0
for x in checkpoints:
    while i < len(primes) and primes[i] <= x: cnt += flags[i]; i += 1
    artin.append({'x': x, 'primes': i, 'two_primitive': cnt, 'share': round(cnt / i, 5)})
# base 4 is a square, so it is a primitive root of no odd prime p > 3; a quick check of the exclusion
four = sum(is_prim_root(4, p) for p in primes[:2000] if p > 3)

# Tracker counts.
T = json.load(open(f'{HERE}/demo72_tracker.json'))
solved = [p for p in T if p.get('date')]
tracker = {
    'listed': len(T), 'dated': len(solved),
    'by': dict(Counter(p['by'] for p in solved)),
    'level': dict(Counter(p['level'] for p in solved)),
    'kind': dict(Counter(p['kind'] for p in solved)),
    'field': dict(Counter(p['field'] for p in solved)),
    'month': dict(sorted(Counter(p['date'][:7] for p in solved).items())),
    'claimed_only': sorted(p['name'] for p in solved if p['level'] == 'written'),
    'top10_open': [p['name'] for p in sorted(T, key=lambda p: p['rank']) if not p.get('date')][:12],
}

out = {'abc': abc, 'artin': artin, 'artin_constant': ARTIN, 'base4_hits_first2000': four, 'tracker': tracker}
json.dump(out, open(f'{HERE}/demo72_out.json', 'w'), indent=1)
print(json.dumps({k: v for k, v in abc.items() if k != 'scatter'}, indent=1))
print(artin, 'base 4:', four)
print(json.dumps({k: v for k, v in tracker.items()}, indent=1))
