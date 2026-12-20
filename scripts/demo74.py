# Demonstrations for article 6.02 (training small language models on a budget). Writes scripts/demo74_out.json.
#   python3 scripts/demo74.py calc       memory and cost calculators (instant)
#   python3 scripts/demo74.py records    parses the speedrun leaderboards cached in scripts/demo74_cache/ (instant)
#   python3 scripts/demo74.py exp        a tiny real experiment on this laptop (Apple M4, PyTorch MPS), about 35 minutes:
#                                        byte-level GPT pretrained on Python's standard library with AdamW or Muon,
#                                        then adapted to English prose by full fine-tuning or LoRA, measuring forgetting.
# Every price, utilization and power figure in `calc` is an explicit, editable assumption, not a quotation.
import json, math, os, re, sys, time, glob, random, sysconfig, html
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
C = f'{HERE}/demo74_cache'; os.makedirs(C, exist_ok=True)
OUT = f'{HERE}/demo74_out.json'
out = json.load(open(OUT)) if os.path.exists(OUT) else {}

# ---------------------------------------------------------------------------------------------------------------
# 1. Calculators
# Bytes per parameter of persistent training state (weights + gradients + optimizer), mixed precision.
METHODS = {
    # name: (bytes per *base* parameter, fraction of params trainable, bytes per trainable param, note)
    'Full FT, AdamW (bf16 + fp32 master)': (2, 1.0, 2 + 4 + 8, 'weights 2 + grads 2 + master 4 + Adam m,v 8 = 16'),
    'Full FT, 8-bit AdamW': (2, 1.0, 2 + 4 + 2, 'Adam states in 8 bits: 2 + 2 + 4 + 2 = 10'),
    'Full FT, Muon (one momentum)': (2, 1.0, 2 + 4 + 4, 'one fp32 momentum instead of two: 12'),
    'Full FT, AdamW, ZeRO-3 over 8 GPUs': (2 / 8, 1.0, (2 + 4 + 8) / 8, '16 bytes divided across 8 devices'),
    'GaLore (rank 1/4 of width), 8-bit': (2, 1.0, 2 + 0.25 * 2, 'weights + grads + low-rank 8-bit states, no master'),
    'LoRA, bf16 base (r=16, ~0.5% trainable)': (2, 0.005, 16, 'frozen bf16 base; adapters trained with AdamW'),
    'QLoRA, 4-bit NF4 base (r=16)': (0.55, 0.005, 16, '4-bit base with block constants ~0.55 B/param'),
}
SIZES = [0.135, 0.5, 1.5, 3, 7, 14]  # billions of parameters

SHAPES = {0.135: (576, 30), 0.5: (896, 24), 1.5: (1536, 28), 3: (2048, 36), 7: (3584, 28), 14: (5120, 48)}  # (width, layers), typical open models
VOCAB = 151_936

def act_gb(n_b, tokens=4096, ckpt=True):
    # Rough activation memory for one micro-batch of `tokens` tokens. Per layer per token ~34*d bytes without
    # recomputation (Korthikanti et al., 2205.05198, ignoring attention scores thanks to fused attention); with full
    # activation checkpointing only each layer's bf16 input (2*d bytes) is kept, plus one layer being recomputed.
    # Logits: tokens x vocab in bf16 (chunked cross-entropy kernels remove most of this).
    d, L = SHAPES[n_b]
    per = 2 * d * L + 34 * d if ckpt else 34 * d * L
    return tokens * (per + 2 * VOCAB) / 1e9

def memory_table():
    rows = []
    for name, (base_b, frac, tr_b, note) in METHODS.items():
        r = {'method': name, 'note': note, 'gb': {}}
        for n in SIZES:
            state = n * (base_b + frac * tr_b)  # GB, since n is in billions
            r['gb'][str(n)] = round(state + act_gb(n), 1)
        rows.append(r)
    return rows

# Cost assumptions (December 2026, editable). Rental prices are assumptions in the range public on-demand and spot
# price lists showed in 2025-26; nanochat's README uses ~$3/GPU-hour for an H100.
GPU = {
    'H100 (rented)':   {'peak_tflops': 989, 'usd_h': 2.5, 'watts': 700, 'mem': 80},
    'RTX 4090 (owned)': {'peak_tflops': 165, 'usd_h': None, 'watts': 450, 'mem': 24, 'capex': 1800, 'life_h': 3 * 365 * 24 * 0.5},
    'RTX 5090 (owned)': {'peak_tflops': 210, 'usd_h': None, 'watts': 575, 'mem': 32, 'capex': 2600, 'life_h': 3 * 365 * 24 * 0.5},
}
# peak_tflops: dense bf16 tensor throughput as stated in vendor data sheets (H100 SXM 989; 4090 ~165 with fp32
# accumulate at full rate on the consumer parts is lower; we use the dense bf16 figures and let MFU absorb the rest).
MFU = 0.40; KWH = 0.15; PUE = 1.3

def usd_per_gpu_hour(g):
    G = GPU[g]
    if G['usd_h']: return G['usd_h']
    return G['capex'] / G['life_h'] + G['watts'] / 1000 * PUE * KWH  # amortized hardware + electricity

def flops_per_usd(g, mfu=MFU):
    return GPU[g]['peak_tflops'] * 1e12 * mfu * 3600 / usd_per_gpu_hour(g)

def budgets():
    res = []
    for usd in (100, 1_000, 10_000, 100_000):
        F = usd * flops_per_usd('H100 (rented)')
        row = {'usd': usd, 'flops': F, 'gpu_hours': usd / GPU['H100 (rented)']['usd_h']}
        # Chinchilla-optimal (D = 20 N): F = 6 N D = 120 N^2
        n_opt = math.sqrt(F / 120); row['chinchilla_N'] = n_opt; row['chinchilla_D'] = 20 * n_opt
        # Overtrained for inference, D = 200 N (SmolLM2-style ratios are far higher still)
        n_ot = math.sqrt(F / 1200); row['overtrain_N'] = n_ot; row['overtrain_D'] = 200 * n_ot
        # Fine-tuning a 7B model: tokens processed with full FT (6N per token) and with LoRA on a frozen base
        # (~4N per token: forward 2N + backward through activations 2N, no weight gradients)
        row['ft7b_tokens_full'] = F / (6 * 7e9); row['ft7b_tokens_lora'] = F / (4 * 7e9)
        # GRPO on a 1.5B model: rollouts dominate. Assume 70% of FLOPs in generation at 2N per token and that
        # generation runs at 1/4 of training MFU (memory-bound decoding); 16 samples of 1,000 tokens per prompt.
        gen_eff = 0.25
        per_prompt = 16 * 1000 * (2 * 1.5e9 / gen_eff + 6 * 1.5e9)
        row['grpo1p5b_prompts'] = F / per_prompt
        row['energy_kwh'] = row['gpu_hours'] * GPU['H100 (rented)']['watts'] / 1000 * PUE
        res.append(row)
    return res

def rent_vs_own():
    res = {}
    for g in GPU:
        res[g] = {'usd_per_gpu_hour': round(usd_per_gpu_hour(g), 3),
                  'pflop_per_usd': round(flops_per_usd(g) / 1e15, 1)}
    # break-even utilization for owning a 4090 vs renting H100-equivalent compute
    h = flops_per_usd('H100 (rented)')
    G = GPU['RTX 4090 (owned)']
    # hours per year needed so that amortized cost per FLOP equals rental: capex/(3y*hours) + power = price per FLOP
    p_flop = 1 / h
    power_per_h = G['watts'] / 1000 * PUE * KWH
    flops_h = G['peak_tflops'] * 1e12 * MFU * 3600
    hours_needed = G['capex'] / (p_flop * flops_h - power_per_h)
    res['break_even_hours_4090'] = round(hours_needed)
    return res

def calc():
    out['memory'] = memory_table()
    out['budgets'] = budgets()
    out['rent_vs_own'] = rent_vs_own()
    out['assumptions'] = {'mfu': MFU, 'usd_kwh': KWH, 'pue': PUE,
                          'gpus': {k: {kk: vv for kk, vv in v.items()} for k, v in GPU.items()}}
    # Sardana et al. style: total cost of training plus serving. Compare a Chinchilla-optimal 7B and an overtrained 3B
    # reaching (by assumption) the same loss, then serving T tokens at 2N FLOPs per token.
    infer = []
    for T in (1e9, 1e11, 1e12, 1e13):
        a = 6 * 7e9 * 140e9 + 2 * 7e9 * T
        b = 6 * 3e9 * 700e9 + 2 * 3e9 * T  # needs ~5x the tokens for the smaller model (assumed iso-loss)
        infer.append({'served_tokens': T, 'flops_7b_chin': a, 'flops_3b_over': b, 'ratio': b / a})
    out['train_plus_serve'] = infer
    print(json.dumps(out['memory'], indent=0)[:2000]); print(json.dumps(out['budgets'], indent=0)); print(out['rent_vs_own']); print(infer)

# ---------------------------------------------------------------------------------------------------------------
# 2. Leaderboards (cached READMEs fetched from GitHub on December 20, 2026)
def records():
    t = open(f'{C}/KellerJordan_modded-nanogpt.md').read()
    track1 = t.split('## Speedrun track 2')[0]
    rows = []
    for m in re.finditer(r'^(\d+) \| ([\d.]+) (minutes|hours)[^|]*\|.*?\| (\d\d)/(\d\d)/(\d\d) \|', track1, re.M):
        mins = float(m.group(2)) * (60 if m.group(3) == 'hours' else 1)
        rows.append({'n': int(m.group(1)), 'minutes': mins, 'date': f'20{m.group(6)}-{m.group(4)}-{m.group(5)}'})
    out['speedrun'] = rows
    n = open(f'{C}/karpathy_nanochat.md').read()
    nc = []
    for m in re.finditer(r'^\| (\d) \| ([\d.]+(?: hours)?) \| ([\d.\-]+) \| ([\d.]+) \| ([^|]+)\| ([^|]+)\|', n, re.M):
        nc.append({'n': int(m.group(1)), 'time': m.group(2), 'core': float(m.group(4)), 'desc': m.group(5).strip(), 'date': m.group(6).strip()})
    out['nanochat'] = nc
    print(len(rows), rows[0], rows[-1]); print(nc)

# ---------------------------------------------------------------------------------------------------------------
# 3. Tiny experiment
def corpora():
    py_p, en_p = f'{C}/corpus_python.bin', f'{C}/corpus_prose.bin'
    if not os.path.exists(py_p):
        lib = sysconfig.get_paths()['stdlib']
        files = sorted(f for f in glob.glob(f'{lib}/**/*.py', recursive=True) if '/test' not in f and 'site-packages' not in f)
        open(py_p, 'wb').write(b''.join(open(f, 'rb').read() for f in files))
    if not os.path.exists(en_p):
        # English prose: the text of bitfilter's own issue 0-4 articles, tags and scripts stripped.
        parts = []
        for f in sorted(glob.glob(f'{ROOT}/issues/[0-4]/articles/*/index.html')):
            s = open(f, encoding='utf-8').read()
            s = re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>', ' ', s); s = re.sub(r'<!--tex-->.*?<!--/tex-->', ' ', s)
            s = html.unescape(re.sub(r'<[^>]+>', ' ', s)); parts.append(re.sub(r'\s+', ' ', s))
        open(en_p, 'wb').write(' '.join(parts).encode('utf-8'))
    return open(py_p, 'rb').read(), open(en_p, 'rb').read()

def exp():
    import torch, torch.nn as nn, torch.nn.functional as F
    dev = 'mps' if torch.backends.mps.is_available() else 'cpu'
    py, en = corpora()
    def split(b):
        t = torch.frombuffer(bytearray(b), dtype=torch.uint8).long(); k = int(len(t) * 0.95); return t[:k], t[k:]
    py_tr, py_va = split(py); en_tr, en_va = split(en)
    out['corpus_bytes'] = {'python': len(py), 'prose': len(en)}
    T, B = 256, 32

    class Block(nn.Module):
        def __init__(s, d, h):
            super().__init__(); s.h = h; s.n1 = nn.LayerNorm(d); s.n2 = nn.LayerNorm(d)
            s.qkv = nn.Linear(d, 3 * d, bias=False); s.o = nn.Linear(d, d, bias=False)
            s.up = nn.Linear(d, 4 * d, bias=False); s.dn = nn.Linear(4 * d, d, bias=False)
        def forward(s, x):
            Bn, Tn, d = x.shape
            q, k, v = s.qkv(s.n1(x)).split(d, 2)
            q, k, v = (z.view(Bn, Tn, s.h, d // s.h).transpose(1, 2) for z in (q, k, v))
            y = F.scaled_dot_product_attention(q, k, v, is_causal=True).transpose(1, 2).reshape(Bn, Tn, d)
            x = x + s.o(y)
            return x + s.dn(F.relu(s.up(s.n2(x))).square())
    class GPT(nn.Module):
        def __init__(s, d=256, L=4, h=4):
            super().__init__(); s.emb = nn.Embedding(256, d); s.pos = nn.Embedding(T, d)
            s.blocks = nn.ModuleList(Block(d, h) for _ in range(L)); s.nf = nn.LayerNorm(d); s.head = nn.Linear(d, 256, bias=False)
        def forward(s, idx):
            x = s.emb(idx) + s.pos(torch.arange(idx.shape[1], device=idx.device))
            for b in s.blocks: x = b(x)
            return s.head(s.nf(x))

    def batch(data, g):
        ix = torch.randint(len(data) - T - 1, (B,), generator=g)
        x = torch.stack([data[i:i + T] for i in ix]); y = torch.stack([data[i + 1:i + T + 1] for i in ix])
        return x.to(dev), y.to(dev)

    @torch.no_grad()
    def evaluate(m, data, n=40):
        g = torch.Generator().manual_seed(1234); m.eval(); tot = 0
        for _ in range(n):
            x, y = batch(data, g); tot += F.cross_entropy(m(x).view(-1, 256), y.view(-1)).item()
        m.train(); return tot / n / math.log(2)  # bits per byte

    def newton_schulz(G, steps=5):
        a, b, c = 3.4445, -4.7750, 2.0315
        X = G / (G.norm() + 1e-7); tr = X.shape[0] > X.shape[1]
        if tr: X = X.T
        for _ in range(steps):
            A = X @ X.T; X = a * X + (b * A + c * A @ A) @ X
        return X.T if tr else X

    class Muon(torch.optim.Optimizer):
        def __init__(s, params, lr=0.02, momentum=0.95):
            super().__init__(params, dict(lr=lr, momentum=momentum))
        @torch.no_grad()
        def step(s):
            for gr in s.param_groups:
                for p in gr['params']:
                    if p.grad is None: continue
                    st = s.state[p]
                    if 'm' not in st: st['m'] = torch.zeros_like(p)
                    m = st['m']; m.mul_(gr['momentum']).add_(p.grad)
                    u = newton_schulz(p.grad.add(m, alpha=gr['momentum']))  # Nesterov
                    p.add_(u, alpha=-gr['lr'] * max(1, p.shape[0] / p.shape[1]) ** 0.5)

    def lr_at(step, total, warm=50, decay_frac=0.3):  # warmup-stable-decay
        if step < warm: return (step + 1) / warm
        if step < total * (1 - decay_frac): return 1.0
        return max(0.0, (total - step) / (total * decay_frac))

    def pretrain(opt_name, lr, steps, seed):
        torch.manual_seed(seed); m = GPT().to(dev); g = torch.Generator().manual_seed(seed)
        mats = [p for n, p in m.named_parameters() if p.ndim == 2 and 'blocks' in n]
        rest = [p for n, p in m.named_parameters() if not (p.ndim == 2 and 'blocks' in n)]
        if opt_name == 'adamw':
            opts = [torch.optim.AdamW(m.parameters(), lr=lr, betas=(0.9, 0.95), weight_decay=0.1)]
        else:
            opts = [Muon(mats, lr=lr), torch.optim.AdamW(rest, lr=3e-3, betas=(0.9, 0.95), weight_decay=0.0)]
        base = [[gr['lr'] for gr in o.param_groups] for o in opts]
        t0 = time.time(); curve = []
        for s in range(steps):
            f = lr_at(s, steps)
            for o, bl in zip(opts, base):
                for gr, l in zip(o.param_groups, bl): gr['lr'] = l * f
            x, y = batch(py_tr, g)
            loss = F.cross_entropy(m(x).view(-1, 256), y.view(-1))
            for o in opts: o.zero_grad(set_to_none=True)
            loss.backward(); torch.nn.utils.clip_grad_norm_(m.parameters(), 1.0)
            for o in opts: o.step()
            if (s + 1) % 100 == 0: curve.append([s + 1, round(evaluate(m, py_va, 10), 4)])
        return m, {'opt': opt_name, 'lr': lr, 'seed': seed, 'final_bpb': round(evaluate(m, py_va), 4), 'curve': curve,
                   'seconds': round(time.time() - t0, 1)}

    if os.environ.get('ADAMW_EXTRA'):
        # Supplement: the first sweep's best AdamW rate (6e-3) sat at the edge of its grid, so extend the grid upward
        # and, if a higher rate wins, rerun the two AdamW seeds at it. Merged into the results by `merge`.
        ext = []
        for lr in (0.012, 0.024):
            _, r = pretrain('adamw', lr, 400, 0); r.pop('curve'); ext.append(r); print('extra sweep', r, flush=True)
        best_ext = min(ext, key=lambda r: r['final_bpb'])
        runs = []
        if best_ext['final_bpb'] < float(os.environ['ADAMW_EXTRA']):
            for seed in (1, 2):
                _, r = pretrain('adamw', best_ext['lr'], 1000, seed); runs.append(r); print('extra run', {k: v for k, v in r.items() if k != 'curve'}, flush=True)
        json.dump({'sweep': ext, 'runs': runs}, open(f'{C}/adamw_extra.json', 'w'))
        return
    nparams = sum(p.numel() for p in GPT().parameters())
    out['exp_params'] = nparams
    STEPS = 1000
    t_all = time.time()
    # (a) a short learning-rate sweep per optimizer (400 steps, one seed), then 2 seeds at the best LR for 1,000 steps
    sweep = []
    for opt_name, lrs in (('adamw', (1e-3, 3e-3, 6e-3)), ('muon', (0.01, 0.02, 0.04))):
        for lr in lrs:
            _, r = pretrain(opt_name, lr, 400, 0); r.pop('curve'); sweep.append(r); print('sweep', r, flush=True)
    out['exp_sweep'] = sweep
    best = {o: min((r for r in sweep if r['opt'] == o), key=lambda r: r['final_bpb'])['lr'] for o in ('adamw', 'muon')}
    runs = []; base_model = None
    for opt_name in ('adamw', 'muon'):
        for seed in (1, 2):
            m, r = pretrain(opt_name, best[opt_name], STEPS, seed); runs.append(r); print('run', {k: v for k, v in r.items() if k != 'curve'}, flush=True)
            if opt_name == 'muon' and seed == 1: base_model = m
    out['exp_pretrain'] = runs
    # (b) adaptation of the Muon seed-1 model to English prose: full fine-tuning vs LoRA (r = 4, 32) on all block
    # matrices, 300 steps, AdamW, learning rates from a 3-point sweep each; we report prose loss (learning) and Python
    # loss (forgetting).
    import copy
    class LoRA(nn.Module):
        def __init__(s, base, r, alpha=None):
            super().__init__(); s.base = base; s.r = r
            s.A = nn.Parameter(torch.randn(r, base.in_features, device=base.weight.device) / math.sqrt(base.in_features))
            s.B = nn.Parameter(torch.zeros(base.out_features, r, device=base.weight.device)); s.scale = (alpha or 2 * r) / r
        def forward(s, x): return s.base(x) + (x @ s.A.T @ s.B.T) * s.scale
    def adapt(kind, lr, steps=300, seed=7):
        torch.manual_seed(seed); m = copy.deepcopy(base_model); g = torch.Generator().manual_seed(seed)
        if kind == 'full':
            params = list(m.parameters())
        else:
            r = int(kind[4:])
            for p in m.parameters(): p.requires_grad_(False)
            for b in m.blocks:
                for nm in ('qkv', 'o', 'up', 'dn'): setattr(b, nm, LoRA(getattr(b, nm), r))
            params = [p for p in m.parameters() if p.requires_grad]
        ntrain = sum(p.numel() for p in params)
        o = torch.optim.AdamW(params, lr=lr, betas=(0.9, 0.95), weight_decay=0.0)
        for s in range(steps):
            for gr in o.param_groups: gr['lr'] = lr * lr_at(s, steps, warm=20, decay_frac=0.3)
            x, y = batch(en_tr, g)
            loss = F.cross_entropy(m(x).view(-1, 256), y.view(-1)); o.zero_grad(set_to_none=True); loss.backward(); o.step()
        return {'kind': kind, 'lr': lr, 'trainable': ntrain, 'prose_bpb': round(evaluate(m, en_va), 4), 'python_bpb': round(evaluate(m, py_va), 4)}
    base_eval = {'prose_bpb': round(evaluate(base_model, en_va), 4), 'python_bpb': round(evaluate(base_model, py_va), 4)}
    ad = []
    for kind, lrs in (('full', (3e-4, 1e-3, 3e-3)), ('lora4', (1e-3, 3e-3, 1e-2)), ('lora32', (1e-3, 3e-3, 1e-2))):
        for lr in lrs:
            r = adapt(kind, lr); ad.append(r); print('adapt', r, flush=True)
    out['exp_adapt'] = {'base': base_eval, 'runs': ad}
    out['exp_seconds'] = round(time.time() - t_all)
    out['exp_device'] = dev

def merge():
    x = json.load(open(f'{C}/adamw_extra.json'))
    out['exp_sweep'] = [r for r in out['exp_sweep'] if not (r['opt'] == 'adamw' and r['lr'] in [e['lr'] for e in x['sweep']])] + x['sweep']
    if x['runs']:
        out['exp_pretrain'] = [r for r in out['exp_pretrain'] if r['opt'] != 'adamw'] + x['runs']
    out['exp_adamw_extended'] = True
    print([(r['opt'], r['lr'], r['final_bpb']) for r in out['exp_sweep']]); print([(r['opt'], r['lr'], r['final_bpb']) for r in out['exp_pretrain']])

if __name__ == '__main__':
    for what in sys.argv[1:]:
        {'calc': calc, 'records': records, 'exp': exp, 'merge': merge}[what]()
        if what == 'exp' and os.environ.get('ADAMW_EXTRA'): continue
        json.dump(out, open(OUT, 'w'), indent=1)
