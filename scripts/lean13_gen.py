# Sample K whole proofs per miniF2F test problem (non-chain-of-thought prompt), P problems per batch. Resumable.
# Usage: gen.py MODEL OUT K P MAXTOK
import json, sys, time, os
from mlx_lm import load, batch_generate
from mlx_lm.sample_utils import make_sampler
MODEL, OUT, K, P, MAXTOK = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
m, tok = load(MODEL)
L = [d for d in json.load(open('data/minif2f_fixed.json')) if d['split'] == 'test']
done = {json.loads(x)['name'] for x in open(OUT)} if os.path.exists(OUT) else set()
todo = [d for d in L if d['name'] not in done]
samp = make_sampler(temp=1.0, top_p=0.95)
def enc(d):
    msgs = [{'role': 'user', 'content': f"Complete the following Lean 4 code:\n\n```lean4\n{d['header'] + d['stmt']}```"}]
    p = tok.apply_chat_template(msgs, add_generation_prompt=True, tokenize=True)
    return p if isinstance(p, list) else p['input_ids']
for i in range(0, len(todo), P):
    grp = todo[i:i + P]; t = time.time()
    r = batch_generate(m, tok, [enc(d) for d in grp for _ in range(K)], max_tokens=MAXTOK, sampler=samp)
    dt = time.time() - t
    with open(OUT, 'a') as f:
        for j, d in enumerate(grp):
            outs = r.texts[j * K:(j + 1) * K]
            f.write(json.dumps({'name': d['name'], 'outs': outs, 'tokens': [len(tok.encode(o)) for o in outs], 'batch_secs': dt}) + '\n')
    print(i + len(grp), len(todo), f'{dt:.0f}s', flush=True)
