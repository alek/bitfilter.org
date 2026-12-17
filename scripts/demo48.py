# Demonstrations for article 3.12 (TLA+, microkernel verification and AI-written proofs).
# python3 scripts/demo48.py -> scripts/demo48_out.json. About a minute without the model; the local-model part
# (section 3) caches replies in scripts/demo48_runs.json, so reruns are free.
#
# 1. A small explicit-state model checker (breadth-first, like TLC's default mode) and a payment service
#    reached over a lossy network with client retries, in three versions:
#      naive      - the service charges on every request it receives;
#      memdedup   - it remembers request ids in memory, but may crash and restart, losing that memory;
#      persisted  - it records the request id in the same transaction as the charge.
#    Safety property: no order is charged twice, and an order the client sees as done was charged.
# 2. State-space growth of the correct version with the number of concurrent orders.
# 3. A local model (qwen3.5:9b through ollama) is asked to write the invariant from an English requirement;
#    each candidate is checked against the three versions to see whether it catches the bugs.
import json, os, time, itertools, collections, urllib.request
from collections import namedtuple
S = namedtuple('S', 'status retries charges seen net')
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = {}

# ---------------------------------------------------------------- 1. the checker
def check(init, nxt, inv, limit=5_000_000):
    """Breadth-first search over reachable states. Returns (ok, n_states, depth, trace) where trace is the
    shortest path of (action, state) pairs to a violating state, or None."""
    parent = {init: None}; frontier = [init]; depth = 0
    if not inv(init): return False, 1, 0, [('Init', init)]
    while frontier:
        new = []
        for s in frontier:
            for act, t in nxt(s):
                if t in parent: continue
                parent[t] = (s, act)
                if not inv(t):
                    tr = [(act, t)]; u = s
                    while parent[u] is not None: p, a = parent[u]; tr.append((a, u)); u = p
                    tr.append(('Init', u)); return False, len(parent), depth + 1, tr[::-1]
                new.append(t)
                if len(parent) > limit: raise SystemExit('state limit')
        frontier = new; depth += 1 if new else 0
    return True, len(parent), depth, None

# State: (status, retries, charges, seen, net)
#   status[i] in 'i' (idle), 'w' (waiting), 'd' (done); retries[i] = retries left; charges[i] = times charged;
#   seen = frozenset of order ids the service remembers; net = sorted tuple of messages in flight
#   (('q', i) request, ('r', i) response). Messages can be delivered in any order or lost.
def model(n, retries, variant):
    init = (('i',) * n, (retries,) * n, (0,) * n, frozenset(), ())
    def put(net, m): return tuple(sorted(net + (m,)))
    def take(net, k): return net[:k] + net[k + 1:]
    def nxt(s):
        st, rt, ch, seen, net = s
        for i in range(n):
            if st[i] == 'i':
                yield f'Send({i})', (st[:i] + ('w',) + st[i + 1:], rt, ch, seen, put(net, ('q', i)))
            if st[i] == 'w' and rt[i] > 0:     # timeout and retry, possibly while the first try is still in flight
                yield f'Retry({i})', (st, rt[:i] + (rt[i] - 1,) + rt[i + 1:], ch, seen, put(net, ('q', i)))
        for k, m in enumerate(net):
            if k and net[k - 1] == m: continue  # identical messages: one branch is enough
            rest = take(net, k)
            yield f'Lose{m}', (st, rt, ch, seen, rest)
            kind, i = m
            if kind == 'q':
                if variant == 'naive' or i not in seen:
                    ch2 = ch[:i] + (ch[i] + 1,) + ch[i + 1:]; seen2 = seen | {i}
                else: ch2, seen2 = ch, seen
                yield f'Serve({i})', (st, rt, ch2, seen2, put(rest, ('r', i)))
            else:
                st2 = st[:i] + ('d',) + st[i + 1:] if st[i] == 'w' else st
                yield f'Reply({i})', (st2, rt, ch, seen, rest)
        if variant == 'memdedup' and seen:     # crash and restart: in-memory dedup table is lost, charges are not
            yield 'Crash', (st, rt, ch, frozenset(), net)
    return init, nxt

def inv(s):
    st, rt, ch, seen, net = s
    return all(c <= 1 for c in ch) and all(c >= 1 for c, x in zip(ch, st) if x == 'd')

def show(tr):
    out = []
    for act, (st, rt, ch, seen, net) in tr:
        out.append(f"{act:<12} status={''.join(st)} charges={list(ch)} dedup={sorted(seen)} net={[a + str(b) for a, b in net]}")
    return out

R = {}
for variant in ('naive', 'memdedup', 'persisted'):
    t0 = time.time(); init, nxt = model(2, 1, variant); ok, n, d, tr = check(init, nxt, inv)
    R[variant] = {'ok': ok, 'states': n, 'depth': d, 'secs': round(time.time() - t0, 3), 'trace': show(tr) if tr else None}
    print(variant, ok, n, d, R[variant]['secs'])
OUT['variants'] = R

# state graph of the correct version (2 orders, 1 retry), for the cover figure: BFS depth per state and edges
init, nxt = model(2, 1, 'persisted'); idx = {init: 0}; dep = [0]; edges = []; fr = [init]
while fr:
    new = []
    for s0 in fr:
        for act, t in nxt(s0):
            if t not in idx: idx[t] = len(dep); dep.append(dep[idx[s0]] + 1); new.append(t)
            edges.append((idx[s0], idx[t]))
    fr = new
OUT['graph'] = {'depth': dep, 'edges': sorted(set(edges)), 'done': [idx[t] for t in idx if t[0] == ('d', 'd')]}

# ---------------------------------------------------------------- 2. state-space growth
G = []
for n_orders in (1, 2, 3, 4):
    for retries in (1, 2):
        t0 = time.time(); init, nxt = model(n_orders, retries, 'persisted'); ok, n, d, _ = check(init, nxt, inv)
        G.append({'orders': n_orders, 'retries': retries, 'ok': ok, 'states': n, 'depth': d, 'secs': round(time.time() - t0, 2)})
        print(G[-1])
        if time.time() - t0 > 120: break
OUT['growth'] = G

# ---------------------------------------------------------------- 3. a model writes the invariant
CACHE = f'{HERE}/demo48_runs.json'
RUNS = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
def chat(prompt):
    key = prompt
    if key in RUNS: return RUNS[key]
    body = json.dumps({'model': 'qwen3.5:9b', 'messages': [{'role': 'user', 'content': prompt}], 'stream': False, 'think': False,
                       'options': {'temperature': 0, 'seed': 7, 'num_predict': 300}}).encode()
    r = json.load(urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:11434/api/chat', body, {'Content-Type': 'application/json'}), timeout=600))
    RUNS[key] = r['message']['content']; json.dump(RUNS, open(CACHE, 'w'), indent=1); return RUNS[key]

STATE_DOC = ("A state s of a payment service has five fields, read as attributes: s.status, s.retries, s.charges, s.seen, s.net.\n"
             "s.status: tuple of strings, one per order: 'i' (client has not sent the order), 'w' (client is waiting for a reply), 'd' (client received a reply and considers the order done).\n"
             "s.retries: tuple of ints, retries the client has left per order.\n"
             "s.charges: tuple of ints, how many times the service has charged the customer's card for each order.\n"
             "s.seen: frozenset of order indices the service remembers having processed.\n"
             "s.net: tuple of in-flight messages, each ('q', i) for a request or ('r', i) for a reply.\n")
REQS = {
 'precise': "Requirement: a customer must never be charged more than once for the same order, and whenever the client considers an order done, the customer has been charged for it.",
 'loose': "Requirement: payments must be handled correctly.",
 'implementation': "Requirement: the service must use the seen set to deduplicate requests.",
}
def prompt(req):
    return (STATE_DOC + "\n" + req + "\n\nWrite this requirement as a single Python boolean expression over the variable s (a lambda body), "
            "using only the fields above. It must be true in every acceptable state and false in every unacceptable one. "
            "Reply with the expression only, on one line, no explanation.")
def extract(txt):
    t = txt.strip()
    if '```' in t:
        parts = t.split('```'); t = parts[1] if len(parts) > 1 else parts[0]
        t = t.split('\n', 1)[1] if t.startswith(('python', 'py')) else t
    t = t.strip().splitlines()[0].strip() if t.strip() else ''
    if t.startswith('lambda s:'): t = t[len('lambda s:'):].strip()
    return t
SAFE = {'all': all, 'any': any, 'len': len, 'sum': sum, 'range': range, 'zip': zip, 'enumerate': enumerate, 'min': min, 'max': max,
        'set': set, 'frozenset': frozenset, 'tuple': tuple, 'list': list, 'True': True, 'False': False, 'sorted': sorted}
def first_cex(expr):
    """Shortest counterexample of the candidate on the correct (persisted) version, as text for feedback."""
    f = eval('lambda s: ' + expr, {'__builtins__': {}, **SAFE}); init, nxt = model(2, 1, 'persisted')
    ok, n, d, tr = check(init, nxt, lambda s: bool(f(S(*s))))
    return None if ok else repr(S(*tr[-1][1]))
def evaluate(expr):
    """Compile the candidate and model-check it against the three versions; returns (row, error message or None)."""
    row = {}
    try: f = eval('lambda s: ' + expr, {'__builtins__': {}, **SAFE})  # names in globals, so generator expressions see them
    except Exception as e: return row, f'{type(e).__name__}: {e}'
    for variant in ('naive', 'memdedup', 'persisted'):
        init, nxt = model(2, 1, variant)
        try: ok, n, d, tr = check(init, nxt, lambda s: bool(f(S(*s)))); row[variant] = 'holds' if ok else f'violated at depth {d}'
        except Exception as e: return row, f'{type(e).__name__}: {e}'
    return row, None
L = {}
try:
    for name, req in REQS.items():
        p0 = prompt(req); txt = chat(p0); expr = extract(txt); row, err = evaluate(expr)
        rec = {'expr': expr, 'error': err, **row}
        if err:   # one repair round with the error message
            txt2 = chat(p0 + "\n\nYour previous answer was:\n" + expr + "\nIt failed with: " + err + "\nReply with a corrected expression only, on one line.")
            expr2 = extract(txt2); row2, err2 = evaluate(expr2); rec['repair'] = {'expr': expr2, 'error': err2, **row2}
        last = rec.get('repair', rec)
        if not last.get('error') and str(last.get('persisted', '')).startswith('violated'):   # semantic feedback round
            cex = first_cex(last['expr'])
            txt3 = chat(p0 + "\n\nYour previous answer was:\n" + last['expr'] + "\nIt evaluates to False in this state, which is acceptable "
                        "(no order was charged twice and no done order is uncharged):\n" + cex + "\nReply with a corrected expression only, on one line.")
            expr3 = extract(txt3); row3, err3 = evaluate(expr3); rec['semantic_repair'] = {'cex': cex, 'expr': expr3, 'error': err3, **row3}
        L[name] = rec; print(name, json.dumps(rec)[:600])
except Exception as e:
    print('model unavailable', e)
OUT['llm'] = L
# ground truth for comparison
OUT['truth'] = {v: ('holds' if R[v]['ok'] else f"violated at depth {R[v]['depth']}") for v in R}
json.dump(OUT, open(f'{HERE}/demo48_out.json', 'w'), indent=1)
