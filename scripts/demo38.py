# Demonstrations for article 2.10-companion 2.06 (KV-cache security, privacy and large caches).
# python3 scripts/demo38.py -> scripts/demo38_out.json. Pure numpy and hashlib; runs in seconds.
# Everything here is simulation or a tiny random model on this laptop. Nothing contacts any service.
import json, math, os, time, hashlib
import numpy as np, warnings
warnings.filterwarnings('ignore')   # numpy+Accelerate on Apple silicon emits spurious matmul warnings
OUT = {}; T0 = time.time()

# ------------------------------------------------------------ 1. how many timings to tell a hit from a miss
# Assumed time to first token: miss ~ lognormal around m_miss; hit ~ lognormal around m_hit;
# both with multiplicative jitter (sigma). An observer averages n timings and thresholds the mean.
# 'gap' is the hit/miss ratio of medians. Accuracy is estimated over 4,000 trials per point.
rng = np.random.default_rng(1)
def accuracy(ratio, sigma, n, jitter=0.0, trials=4000, salted=False):
    m_miss = 200.0; m_hit = m_miss * ratio
    hit = rng.lognormal(math.log(m_hit if not salted else m_miss), sigma, (trials, n))
    miss = rng.lognormal(math.log(m_miss), sigma, (trials, n))
    if jitter: hit = hit + rng.uniform(0, jitter, hit.shape); miss = miss + rng.uniform(0, jitter, miss.shape)
    a, b = np.log(hit).mean(1), np.log(miss).mean(1)
    thr = (np.median(a) + np.median(b)) / 2
    return float(((a < thr).mean() + (b >= thr).mean()) / 2)
NS = [1, 2, 4, 8, 16, 32, 64]
timing = {}
for label, ratio in (('long prefix, ratio 0.22', 0.22), ('medium, ratio 0.8', 0.8), ('short prefix, ratio 0.97', 0.97)):
    timing[label] = [accuracy(ratio, 0.25, n) for n in NS]
timing['salted (no shared entry)'] = [accuracy(0.22, 0.25, n, salted=True) for n in NS]
# random delay added to every response, relative to the hit-miss gap of a medium prefix (ratio 0.8 -> gap 40 ms)
jit = []
for J in (0, 40, 120, 400, 1200):
    jit.append([J, accuracy(0.8, 0.25, 16, jitter=J)])
OUT['timing'] = dict(ns=NS, curves=timing, jitter=jit, sigma=0.25)

# ------------------------------------------------------------ 2. what isolation costs: hit rates by sharing scope
B = 16
def keys(seq, salt=b''):
    out, h = [], hashlib.sha256(salt).digest()
    for i in range(0, len(seq) - len(seq) % B, B):
        h = hashlib.sha256(h + np.asarray(seq[i:i + B], dtype=np.int32).tobytes()).digest(); out.append(h)
    return out
# Workload as in 2.02's demo, with tenants: 12 applications, each with its own system prompt and
# its own users; each conversation belongs to one user. Turns resend history.
r = np.random.default_rng(11)
sysp = [list(r.integers(0, 50000, int(r.integers(800, 3000)))) for _ in range(12)]
public_doc = list(r.integers(0, 50000, 1500))   # a public document many users paste
convs, reqs = [], []
for _ in range(3000):
    if convs and r.random() < 0.7:
        c = convs[int(r.integers(len(convs)))]; c['hist'] += list(r.integers(0, 50000, int(r.integers(20, 300))))
    else:
        app = int(r.integers(12)); user = int(r.integers(400))
        first = (public_doc if r.random() < 0.15 else []) + list(r.integers(0, 50000, int(r.integers(30, 300))))
        c = dict(app=app, user=(app, user), hist=first); convs.append(c)
    reqs.append((c['app'], c['user'], sysp[c['app']], list(c['hist'])))
    c['hist'] += list(r.integers(0, 50000, int(r.integers(50, 400))))
total = sum(len(s) + len(h) for _, _, s, h in reqs)
def run(scope, cap=4_000_000 // B):
    from collections import OrderedDict
    cache, hit = OrderedDict(), 0
    for app, user, s, hst in reqs:
        if scope == 'global': salt = b''
        elif scope == 'per application (organization)': salt = b'app%d' % app
        elif scope == 'per user': salt = b'user%d-%d' % user
        seq = s + hst
        if scope == 'system prompt shared, rest per user':
            # the system prompt's blocks are keyed globally; everything after it is salted per user
            ks = keys(s) ; ns = len(ks)
            tail = keys(seq, b'user%d-%d' % user)[ns:]
            ks = ks + tail
        else:
            ks = keys(seq, salt)
        n = 0
        for k in ks:
            if k in cache: n += 1; cache.move_to_end(k)
            else: break
        hit += n * B
        for k in ks[n:]:
            cache[k] = 1
            if len(cache) > cap: cache.popitem(last=False)
    return hit / total
scopes = ['global', 'per application (organization)', 'system prompt shared, rest per user', 'per user']
OUT['isolation'] = dict(total_tokens=total, requests=len(reqs), hit={s: run(s) for s in scopes})
same = keys(sysp[0]); salted = keys(sysp[0], b'tenant-a'); salted2 = keys(sysp[0], b'tenant-b')
OUT['isolation']['salt_example'] = dict(blocks=len(same), equal_unsalted=sum(x == y for x, y in zip(same, keys(sysp[0]))),
                                         equal_ab=sum(x == y for x, y in zip(salted, salted2)),
                                         first_keys=[same[0].hex()[:16], salted[0].hex()[:16], salted2[0].hex()[:16]])

# ------------------------------------------------------------ 3. a stored KV row is as sensitive as its token
# A random 4-layer model with a 4,096-token vocabulary. Layer-0 keys and values are linear maps of
# the normalized token embedding, so anyone with the weights can match a stored row against all
# 4,096 candidates. Accuracy of that match, for full rows, one head's slice of a row (a fragment),
# after 4-bit quantization, after noise, and after a secret invertible transform (KV-Cloak's idea).
V, d, H = 4096, 64, 4
g = np.random.default_rng(3)
E = g.normal(0, 1, (V, d)); Wk = g.normal(0, 1 / math.sqrt(d), (d, d)); Wv = g.normal(0, 1 / math.sqrt(d), (d, d))
def ln(x): return (x - x.mean(-1, keepdims=True)) / (x.std(-1, keepdims=True) + 1e-5)
KV0 = np.concatenate([ln(E) @ Wk, ln(E) @ Wv], 1)          # candidate table, V x 2d
toks = g.integers(0, V, 2000); rows = KV0[toks]
def match(R, table):
    rn = R / np.linalg.norm(R, axis=1, keepdims=True); tn = table / np.linalg.norm(table, axis=1, keepdims=True)
    return float((np.argmax(rn @ tn.T, 1) == toks).mean())
def q4(x):
    lo, hi = x.min(1, keepdims=True), x.max(1, keepdims=True); s = (hi - lo) / 15
    return np.round((x - lo) / s) * s + lo
hd = d // H
sl = list(range(0, hd))                                     # head 0 of the keys only: 16 of 128 numbers
M = g.normal(0, 1, (2 * d, 2 * d))                           # secret mixing matrix (invertible w.p. 1)
inv = {
 'full row (128 numbers)': match(rows, KV0),
 'one head of the keys (16 numbers)': match(rows[:, sl], KV0[:, sl]),
 '4-bit quantized row': match(q4(rows), KV0),
 'row + noise at 50% of its scale': match(rows + g.normal(0, 0.5 * rows.std(), rows.shape), KV0),
 'row + noise at 150% of its scale': match(rows + g.normal(0, 1.5 * rows.std(), rows.shape), KV0),
 'row + noise at 300% of its scale': match(rows + g.normal(0, 3.0 * rows.std(), rows.shape), KV0),
 'row under a secret invertible transform': match(rows @ M, KV0),
 'chance': 1 / V}
OUT['plaintext'] = inv

# ------------------------------------------------------------ 4. same text, different context
# Position-independent reuse keys a chunk by its text. The chunk's KV at deeper layers depends on
# what came before it. Compute a 32-token chunk after two different 96-token prefixes and compare.
Lyr = 4
Wq = g.normal(0, 1.6 / math.sqrt(d), (Lyr, d, d)); Wkk = 0.9 * Wq + math.sqrt(1 - .81) * g.normal(0, 1.6 / math.sqrt(d), (Lyr, d, d))
Wvv = g.normal(0, 1 / math.sqrt(d), (Lyr, d, d)); Wo = g.normal(0, 1 / math.sqrt(d), (Lyr, d, d))
W1 = g.normal(0, 1 / math.sqrt(d), (Lyr, d, 4 * d)); W2 = g.normal(0, 1 / math.sqrt(4 * d), (Lyr, 4 * d, d))
def fwd(x):
    n = len(x); mask = np.tril(np.ones((n, n), bool)); ks = []
    for l in range(Lyr):
        a = ln(x); q, k, v = a @ Wq[l], a @ Wkk[l], a @ Wvv[l]; ks.append(np.concatenate([k, v], 1))
        o = np.zeros_like(x)
        for h in range(H):
            s = q[:, h*hd:(h+1)*hd] @ k[:, h*hd:(h+1)*hd].T / math.sqrt(hd); s = np.where(mask, s, -1e9)
            s = np.exp(s - s.max(1, keepdims=True)); s /= s.sum(1, keepdims=True); o[:, h*hd:(h+1)*hd] = s @ v[:, h*hd:(h+1)*hd]
        x = x + o @ Wo[l]; x = x + np.maximum(ln(x) @ W1[l], 0) @ W2[l]
    return ks
chunk = g.integers(0, V, 32); pa = g.integers(0, V, 96); pb = g.integers(0, V, 96)
ka = fwd(E[np.concatenate([pa, chunk])]); kb = fwd(E[np.concatenate([pb, chunk])])
kalone = fwd(E[chunk])
ctx = []
for l in range(Lyr):
    A, Bm, C = ka[l][96:], kb[l][96:], kalone[l]
    ctx.append(dict(layer=l, a_vs_b=float(np.linalg.norm(A - Bm) / np.linalg.norm(A)), a_vs_alone=float(np.linalg.norm(A - C) / np.linalg.norm(A))))
key_text = hashlib.sha256(np.asarray(chunk, dtype=np.int32).tobytes()).hexdigest()[:16]
OUT['context'] = dict(layers=ctx, text_key=key_text)

OUT['seconds'] = round(time.time() - T0, 1)
json.dump(OUT, open(os.path.join(os.path.dirname(__file__), 'demo38_out.json'), 'w'), indent=1)
print(json.dumps({k: v for k, v in OUT.items()}, indent=1)[:4000])
