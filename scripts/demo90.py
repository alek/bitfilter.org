# Demonstration for article 7.05 (space, time and computation), December 26, 2026.
# "Store or compute": for a handful of objects, compare two kinds of description:
#   (a) the object itself, compressed by a statistical compressor (lzma, preset 9 extreme), and
#   (b) a short program that computes it,
# recording description length in bytes and the wall-clock time each takes to reproduce the object. The point is the
# distinction between what is compressible (short literal description) and what is short only as a program and costs
# time to unfold (Levin's Kt, Bennett's logical depth). Also: (c) the store-versus-recompute curve for Rule 30
# (checkpoint every k-th row; space against mean time to reach a random row), and (d) Bergson's Time and Free Will
# (Project Gutenberg #56852, public domain) coded by lzma and by GPT-2 small (124M parameters, ideal arithmetic-coding
# length = sum of -log2 p over tokens), which moves the description into a large stored model plus compute.
# Usage: USE_TF=0 python3 scripts/demo90.py   (about five minutes on a loaded laptop). Writes scripts/demo90_out.json.
import os, sys, time, lzma, json, random, math, subprocess, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__)); CACHE = f'{HERE}/demo90_cache'; os.makedirs(CACHE, exist_ok=True)
OUT = {}

def lz(b): return len(lzma.compress(b, preset=9 | lzma.PRESET_EXTREME))
def best_of(f, n=3):
    ts = []
    for _ in range(n):
        t = time.perf_counter(); r = f(); ts.append(time.perf_counter() - t)
        if ts[-1] > 10: break  # one run is enough for slow objects
    return r, min(ts)

# Each generator is a self-contained Python program that prints (writes) the object to stdout as bytes. Its length is
# counted as written, without compression. Each is run in a fresh interpreter; time is wall clock minus the time of an
# empty interpreter start, best of three.
N = 1 << 20  # about a megabyte for the byte-valued objects
GEN = {
 'pattern': "import sys;sys.stdout.buffer.write(b'01'*%d)" % (N // 2),
 'pseudorandom': "import sys,random;sys.stdout.buffer.write(random.Random(7).randbytes(%d))" % N,
 'pi': "import sys,mpmath as m;m.mp.dps=%d;sys.stdout.write(str(m.mp.pi)[2:%d])" % (N + 20, N + 2),
 'rule30': ("import sys\nT=%d;w=2*T+1;r=1<<T;m=(1<<w)-1;o=bytearray()\n"
            "for _ in range(T):o.append(48+(r>>T&1));r=((r>>1)^(r|r<<1))&m\nsys.stdout.write(o.decode())") % 100000,
 'rule110': ("import sys\nT=1000;w=2000;r=1;m=(1<<w)-1;o=bytearray()\n"
             "for _ in range(T):\n o+=format(r,'0%db'%w).encode();l=r>>1;c=r;rr=r<<1&m\n"
             " r=((c^rr)|(c&~l)) & m\nsys.stdout.write(o.decode())"),
 'mandelbrot': ("import sys,numpy as n\nS=1024;y,x=n.mgrid[-1.2:1.2:S*1j,-2.1:.7:S*1j];c=x+1j*y;z=0*c;k=n.zeros(c.shape,n.uint8)\n"
                "for i in range(255):\n z=z*z+c;e=abs(z)<=2;k+=e;z[~e]=2\nsys.stdout.buffer.write(k.tobytes())"),
}
def run(src):
    p = subprocess.run([sys.executable, '-c', src], capture_output=True, check=True)
    return p.stdout
_, t_empty = best_of(lambda: subprocess.run([sys.executable, '-c', 'pass'], check=True))
_, t_np = best_of(lambda: subprocess.run([sys.executable, '-c', 'import numpy, mpmath'], check=True))
objs = []
for name, src in GEN.items():
    data, t = best_of(lambda: run(src))
    base = t_np if ('numpy' in src or 'mpmath' in src) else t_empty
    if name.startswith('rule'):  # the programs print cells as ASCII 0/1; the literal is the packed bit string
        data = int(b'1' + data, 2).to_bytes((len(data) + 8) // 8, 'big')
    comp = lzma.compress(data, preset=9 | lzma.PRESET_EXTREME)
    _, t_dec = best_of(lambda: lzma.decompress(comp))
    objs.append({'name': name, 'raw_bytes': len(data), 'lzma_bytes': len(comp), 'lzma_decode_s': round(t_dec, 4),
                 'program_bytes': len(src.encode()), 'program_s': round(max(t - base, 1e-4), 4),
                 'ratio_lzma': round(len(data) / len(comp), 2), 'ratio_program': round(len(data) / len(src.encode()), 1)})
    print(objs[-1], flush=True)
# True randomness: no generator, only the object itself.
data = os.urandom(N); comp = lzma.compress(data, preset=9 | lzma.PRESET_EXTREME)
objs.append({'name': 'urandom', 'raw_bytes': N, 'lzma_bytes': len(comp), 'lzma_decode_s': None, 'program_bytes': None,
             'program_s': None, 'ratio_lzma': round(N / len(comp), 3), 'ratio_program': None})
# Kt-style score: description bits + log2(time in nanoseconds), for the best of the two descriptions.
for o in objs:
    c = [(8 * o['lzma_bytes'] + math.log2(max(o['lzma_decode_s'] or 1e-6, 1e-6) * 1e9), 'literal')]
    if o['program_bytes']: c.append((8 * o['program_bytes'] + math.log2(o['program_s'] * 1e9), 'program'))
    o['kt_bits'], o['kt_best'] = min(c)
    o['kt_bits'] = round(o['kt_bits'], 1)
OUT['objects'] = objs; OUT['t_empty_interpreter_s'] = round(t_empty, 4); OUT['t_numpy_import_s'] = round(t_np, 4)

# (c) Rule 30 from one cell, T rows, width 2T+1. Store every k-th row (as packed bytes, lzma-compressed together);
# to produce row t, start at checkpoint floor(t/k)*k and step forward. Mean access time over 300 random rows.
T = 4000; w = 2 * T + 1; m = (1 << w) - 1
def step(r): return ((r >> 1) ^ (r | r << 1)) & m  # left XOR (center OR right); bit i+1 is the left neighbor
rows = [1 << T]
for _ in range(T - 1): rows.append(step(rows[-1]))
nb = (w + 7) // 8
rnd = random.Random(30); probe = [rnd.randrange(T) for _ in range(300)]
curve = []
for k in [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4000]:
    ck = {i: rows[i] for i in range(0, T, k)}
    blob = b''.join(ck[i].to_bytes(nb, 'little') for i in sorted(ck))
    space = lz(blob)
    t0 = time.perf_counter()
    for t in probe:
        r = ck[(t // k) * k]
        for _ in range(t - (t // k) * k): r = step(r)
        assert r == rows[t]
    dt = (time.perf_counter() - t0) / len(probe)
    curve.append({'k': k, 'checkpoints': len(ck), 'raw_bytes': len(blob), 'lzma_bytes': space, 'mean_access_ms': round(dt * 1e3, 4)})
    print(curve[-1], flush=True)
OUT['rule30_checkpoints'] = {'T': T, 'width': w, 'curve': curve, 'one_step_us': round(1e6 * curve[1]['mean_access_ms'] / 1e3 / 0.5, 2) if curve[1]['mean_access_ms'] else None}
# Rule 30 rows for the figure (first 480 rows, central 720 cells).
OUT['rule30_rows_for_figure'] = [format(rows[i] >> (T - 360) & ((1 << 720) - 1), '0720b') for i in range(480)]

# (d) Bergson: lzma against GPT-2 small. Text body between the Gutenberg start and end markers; first 200,000 chars.
txt = open(f'{CACHE}/bergson.txt', encoding='utf-8').read()
s = txt.find('*** START'); s = txt.find('\n', s) + 1; e = txt.find('*** END')
body = txt[s:e].strip()[:200000]
bb = body.encode('utf-8')
os.environ['USE_TF'] = '0'
import torch
from transformers import GPT2LMHeadModel, GPT2TokenizerFast
torch.set_num_threads(4)
tok = GPT2TokenizerFast.from_pretrained('gpt2'); model = GPT2LMHeadModel.from_pretrained('gpt2').eval()
ids = tok(body, return_tensors='pt').input_ids[0]
CTX, STRIDE = 1024, 512
bits = 0.0; counted = 0; t0 = time.perf_counter()
with torch.no_grad():
    for start in range(0, len(ids), STRIDE):
        chunk = ids[max(0, start + STRIDE - CTX):start + STRIDE]
        if len(chunk) < 2: break
        logits = model(chunk.unsqueeze(0)).logits[0, :-1]
        lp = torch.log_softmax(logits.float(), -1).gather(1, chunk[1:].unsqueeze(1)).squeeze(1)
        new = min(start + STRIDE, len(ids)) - max(start, 1)  # tokens not scored by an earlier window
        bits += float(-lp[-new:].sum()) / math.log(2); counted += new
t_gpt = time.perf_counter() - t0
params = sum(p.numel() for p in model.parameters())
OUT['bergson'] = {'chars': len(body), 'utf8_bytes': len(bb), 'tokens': int(len(ids)), 'tokens_scored': counted,
                  'lzma_bytes': lz(bb), 'lzma_bits_per_char': round(8 * lz(bb) / len(body), 3),
                  'gpt2_bits': round(bits), 'gpt2_bytes': round(bits / 8), 'gpt2_bits_per_char': round(bits / len(body), 3),
                  'gpt2_seconds': round(t_gpt, 1), 'gpt2_params': params, 'gpt2_weight_bytes_fp32': params * 4,
                  'gpt2_flops_per_token_approx': 2 * params}
print(OUT['bergson'], flush=True)
OUT['run'] = {'date': 'December 26, 2026', 'python': sys.version.split()[0], 'torch': torch.__version__,
              'load_average': os.getloadavg()}
json.dump(OUT, open(f'{HERE}/demo90_out.json', 'w'), indent=1)
print('done')
