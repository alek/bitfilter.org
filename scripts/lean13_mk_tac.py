import json
L = [d for d in json.load(open('data/minif2f_fixed.json')) if d['split'] == 'test']
TACS = {'norm_num': 'norm_num', 'simp_all': 'simp_all', 'omega': 'omega', 'linarith': 'linarith', 'nlinarith': 'nlinarith',
        'positivity': 'positivity', 'decide': 'decide', 'aesop': 'aesop', 'grind': 'grind', 'bound': 'bound', 'exact?': 'exact?'}
hdr = 'import Mathlib\nimport Aesop\nset_option maxHeartbeats 400000\nopen BigOperators Real Nat Topology Rat\n\n'
for i, (k, t) in enumerate(TACS.items()):
    out = [hdr]
    for d in L:
        out.append(f"namespace P_{d['name']}\n{d['stmt'].rstrip()}\n  first | ({t}; done) | sorry\nend P_{d['name']}\n")
    open(f'l13/Tac{i}.lean', 'w').write('\n'.join(out))
json.dump(list(TACS), open('tacs.json', 'w'))
