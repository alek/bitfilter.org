# Three ~150M models trained on the same data (the Pile) with the same tokenizer:
# Pythia-160m (transformer), Mamba-130m (selective SSM), RWKV-4-169m (linear RNN).
# Tests: copying, key-value recall, loss by position on unseen text, and decode cost vs context.
# Usage: archrun.py TEXT_FILE OUT_JSON
import json, sys, time, random, warnings
import numpy as np, torch
from transformers import AutoTokenizer, AutoModelForCausalLM
warnings.filterwarnings('ignore'); torch.set_grad_enabled(False); torch.manual_seed(0)
NAMES = {'Pythia-160m': 'EleutherAI/pythia-160m', 'Mamba-130m': 'state-spaces/mamba-130m-hf', 'RWKV-4-169m': 'RWKV/rwkv-4-169m-pile'}
tok = AutoTokenizer.from_pretrained(NAMES['Pythia-160m'])
models = {k: AutoModelForCausalLM.from_pretrained(v).eval() for k, v in NAMES.items()}
out = {k: {} for k in NAMES}
rng = random.Random(0)
# Ordinary single-token words, so the tasks look like text rather than noise.
vocab = [i for i in range(1000, 30000) if tok.decode([i]).startswith(' ') and tok.decode([i])[1:].isalpha() and len(tok.decode([i])) > 3]

def logits(m, ids):
    return m(torch.tensor([ids])).logits[0]

# A. Copying: a random word sequence of length L, then the same sequence again.
for name, m in models.items():
    r = {}
    for L in (8, 16, 32, 64, 128, 256, 512):
        acc = []
        for t in range(12):
            s = rng.sample(vocab, L)
            ids = s + s
            p = logits(m, ids).argmax(-1).tolist()
            acc.append(np.mean([p[L + i - 1] == s[i] for i in range(1, L)]))
        r[L] = float(np.mean(acc))
    out[name]['copy'] = r; print(name, 'copy', r, flush=True)

# B. Key-value recall: "k1 v1, k2 v2, ..." then each key again; predict its value.
for name, m in models.items():
    r = {}
    for N in (2, 4, 8, 16, 32, 64, 128):
        acc = []
        for t in range(12):
            w = rng.sample(vocab, 2 * N); ks, vs = w[:N], w[N:]
            comma = tok(',').input_ids
            ctx = []
            for k, v in zip(ks, vs): ctx += [k, v] + comma
            q = rng.sample(range(N), min(N, 8)); ids = list(ctx); pos = []
            for j in q: ids += [ks[j]]; pos.append((len(ids) - 1, vs[j])); ids += [vs[j]] + comma
            p = logits(m, ids).argmax(-1).tolist()
            acc.append(np.mean([p[i] == v for i, v in pos]))
        r[N] = float(np.mean(acc))
    out[name]['recall'] = r; print(name, 'recall', r, flush=True)

# C. Loss by position on text the models cannot have seen (this zine, written in 2026).
text = open(sys.argv[1]).read(); ids_all = tok(text).input_ids
W = 4096; wins = [ids_all[i:i + W] for i in range(0, len(ids_all) - W, W)][:6]
print('windows', len(wins), 'tokens', len(ids_all), flush=True)
edges = [0, 64, 128, 256, 512, 1024, 1536, 2048, 3072, 4096]
for name, m in models.items():
    tot = np.zeros(W - 1)
    for w in wins:
        lg = logits(m, w).float()
        nll = torch.nn.functional.cross_entropy(lg[:-1], torch.tensor(w[1:]), reduction='none').numpy()
        tot += nll
    tot /= len(wins)
    out[name]['loss'] = {f'{a}-{b}': float(tot[a:b - 1].mean()) for a, b in zip(edges, edges[1:])}
    print(name, 'loss', out[name]['loss'], flush=True)

# D. Cost: time per generated token, and the size of what is carried between tokens, after a prompt of length L.
def cache_bytes(pkv):
    n = 0
    def walk(x):
        nonlocal n
        if torch.is_tensor(x): n += x.numel() * x.element_size()
        elif isinstance(x, (list, tuple)): [walk(y) for y in x]
        elif isinstance(x, dict): [walk(y) for y in x.values()]
        elif hasattr(x, '__dict__'): [walk(y) for y in vars(x).values()]
    walk(pkv); return n
for name, m in models.items():
    r = {}
    for L in (256, 1024, 2048, 4096):
        ids = torch.tensor([rng.choices(vocab, k=L)])
        t0 = time.time(); o = m(ids, use_cache=True); pre = time.time() - t0
        st = o.past_key_values if hasattr(o, 'past_key_values') and o.past_key_values is not None else (o.cache_params if hasattr(o, 'cache_params') else o.state)
        nxt = o.logits[:, -1:].argmax(-1); times = []
        for i in range(24):
            kw = {'use_cache': True}
            if name.startswith('Pythia'): kw['past_key_values'] = st
            elif name.startswith('Mamba'): kw.update(cache_params=st, cache_position=torch.tensor([L + i]))
            else: kw['state'] = st
            t0 = time.time(); o = m(nxt, **kw); times.append(time.time() - t0)
            st = o.past_key_values if name.startswith('Pythia') else (o.cache_params if name.startswith('Mamba') else o.state)
            nxt = o.logits[:, -1:].argmax(-1)
        r[L] = {'prefill_s': pre, 'decode_ms': 1000 * float(np.median(times[4:])), 'cache_mb': cache_bytes(st) / 2**20}
        print(name, L, r[L], flush=True)
    out[name]['cost'] = r
json.dump(out, open(sys.argv[2], 'w'), indent=1)
