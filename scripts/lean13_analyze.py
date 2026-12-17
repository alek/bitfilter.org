import json, collections
V = json.load(open('dsp_k4_ver.json')); R = [json.loads(x) for x in open('dsp_k4.jsonl')]
T = json.load(open('/Users/alek/apps/bitfilter-zine/scripts/lean_tactics.json'))
K = 4
ok = collections.defaultdict(int)
for k, v in V.items():
    if v == 'ok': ok[k.split('#')[0]] += 1
names = [r['name'] for r in R]
pass1 = sum(ok[n] for n in names) / K
solved = {n for n in names if ok[n]}
tac = {n[2:] for n in T['union_names']}
cat = lambda n: 'MATH' if n.startswith('mathd') else 'AMC and AIME' if n.startswith(('amc', 'aime')) else 'IMO' if n.startswith('imo') else 'Other'
st = collections.Counter(v.split(':')[0] for v in V.values())
toks = [t for r in R for t in r['tokens']]
secs = sum({r['batch_secs'] for r in R})
M = {'k': K, 'pass1': pass1, 'passk': len(solved), 'model_only': len(solved - tac), 'tactic_only': len(tac - solved), 'union_all': len(solved | tac),
     'rejected': sum(v for k, v in st.items() if k in ('banned', 'no_code', 'no_proof')), 'status': dict(st),
     'banned': dict(collections.Counter(v for v in V.values() if v.startswith('banned'))),
     'tok_mean': sum(toks) / len(toks), 'truncated': sum(t >= 768 for t in toks), 'gen_hours': secs / 3600,
     'bycat': {c: sum(1 for n in solved if cat(n) == c) for c in ('MATH', 'AMC and AIME', 'IMO', 'Other')},
     'solved': sorted(solved), 'model_only_names': sorted(solved - tac)}
json.dump(M, open('model_result.json', 'w'), indent=1)
print({k: v for k, v in M.items() if k not in ('solved',)})
