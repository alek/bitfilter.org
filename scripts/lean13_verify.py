# Check sampled proofs: the model's proof body is grafted onto OUR statement (so it cannot change the theorem),
# banned constructs are rejected before Lean sees them, and each attempt is its own namespace.
# Usage: verify.py IN.jsonl OUT.json
import json, re, sys, os, subprocess, concurrent.futures as cf
IN, OUT = sys.argv[1], sys.argv[2]
ST = {d['name']: d['stmt'].rstrip() for d in json.load(open('data/minif2f_fixed.json'))}
BAN = ['sorry', 'admit', 'native_decide', '+native', 'axiom', 'implemented_by', 'extern', 'unsafe', '#exit', 'run_tac', 'elab', 'macro', 'ofReduceBool', 'set_option', 'open private', 'local notation', 'attribute [']
hdr = 'import Mathlib\nimport Aesop\nset_option maxHeartbeats 400000\nopen BigOperators Real Nat Topology Rat\n\n'
att, res = [], {}
for ln in open(IN):
    r = json.loads(ln)
    for k, o in enumerate(r['outs']):
        key = f"{r['name']}#{k}"
        blocks = re.findall(r'```lean4?\n(.*?)```', o, re.S)
        if not blocks: res[key] = 'no_code'; continue
        b = blocks[-1]; i = b.find(':= by')
        if i < 0: res[key] = 'no_proof'; continue
        body = b[i + 5:].rstrip()
        if not body.strip(): res[key] = 'no_proof'; continue
        bad = [w for w in BAN if w in body]
        if bad: res[key] = 'banned:' + bad[0]; continue
        att.append((key, r['name'], body))
os.makedirs('l13/V', exist_ok=True)
files = []
for c in range(0, len(att), 25):
    chunk = att[c:c + 25]; fn = f'V/v{c // 25:03d}.lean'
    parts = [hdr]
    for j, (key, name, body) in enumerate(chunk):
        parts.append(f"namespace A{j}\n{ST[name]}{body}\nend A{j}\n")
    open('l13/' + fn, 'w').write('\n'.join(parts)); files.append((fn, chunk))
CACHE = 'l13/V/cache.json'
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
def check(fn, chunk, limit):
    try:
        p = subprocess.run(['lake', 'env', 'lean', fn], cwd='l13', capture_output=True, text=True, timeout=limit)
    except subprocess.TimeoutExpired:
        subprocess.run(['pkill', '-f', 'lean ' + fn])
        return None
    out = p.stdout + p.stderr
    src = open('l13/' + fn).read().split('\n'); owner = []; cur = None
    for s in src:
        m = re.match(r'namespace A(\d+)$', s)
        if m: cur = int(m.group(1))
        owner.append(cur)
    bad = set()
    for m in re.finditer(r'^\S+?:(\d+):\d+: (?:error|warning: declaration uses .sorry)', out, re.M):
        bad.add(owner[int(m.group(1)) - 1])
    capped = 'maximum number of errors' in out
    return [(key, 'capped' if capped and j not in bad else ('fail' if j in bad else 'ok')) for j, (key, _, _) in enumerate(chunk)]
def run(fc):
    fn, chunk = fc
    if fn in cache: return cache[fn]
    r = check(fn, chunk, 900)
    if r is None:   # too slow as a group: check attempts one by one, 300 s each, timeout counts as failure
        r = []
        for j, att1 in enumerate(chunk):
            f1 = fn.replace('.lean', f'_{j}.lean')
            open('l13/' + f1, 'w').write(hdr + f"namespace A0\n{ST[att1[1]]}{att1[2]}\nend A0\n")
            one = check(f1, [att1], 300)
            r.append((att1[0], 'timeout' if one is None else one[0][1]))
    cache[fn] = r; json.dump(cache, open(CACHE, 'w'))
    print(fn, sum(v == 'ok' for _, v in r), flush=True)
    return r
with cf.ThreadPoolExecutor(4) as ex:
    for lst in ex.map(run, files):
        for key, v in lst: res[key] = v
json.dump(res, open(OUT, 'w'), indent=0)
import collections; print(collections.Counter(v.split(':')[0] for v in res.values()))
