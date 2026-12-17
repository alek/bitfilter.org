import json, re, collections, os
T = json.load(open('tacs.json'))
L = [d for d in json.load(open('data/minif2f_fixed.json')) if d['split'] == 'test']
names = ['P_' + d['name'] for d in L]
def errs(i):
    src = open(f'l13/Tac{i}.lean').read().split('\n'); out = open(f'l13/tac{i}.out').read()
    owner = []; cur = None
    for ln in src:
        m = re.match(r'namespace (P_\S+)', ln)
        if m: cur = m.group(1)
        owner.append(cur)
    bad = set()
    for m in re.finditer(r'^\S+?:(\d+):(\d+): (?:error|warning: declaration uses .sorry)', out, re.M): bad.add(owner[int(m.group(1)) - 1])
    return bad
res = {}
for i, t in enumerate(T):
    if not os.path.exists(f'l13/tac{i}.time') or os.path.getsize(f'l13/tac{i}.time') == 0: continue
    bad = errs(i); ok = [n for n in names if n not in bad]
    wall = re.search(r'real\s+([\d.]+)', open(f'l13/tac{i}.time').read()).group(1)
    res[t] = {'solved': ok, 'n': len(ok), 'wall_s': float(wall)}
    print(f'{t:12s} {len(ok):4d}/244  {float(wall):7.0f}s')
anyok = set().union(*[set(r['solved']) for r in res.values()])
print('union', len(anyok))
# by source
src = collections.Counter(n.split('_')[1] for n in names); got = collections.Counter(n.split('_')[1] for n in anyok)
for k in src: print(k, got[k], '/', src[k])
json.dump({'tactics': res, 'union': sorted(anyok), 'by_source': {k: [got[k], src[k]] for k in src}}, open('tac_results.json', 'w'), indent=1)
