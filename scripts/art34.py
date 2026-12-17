# Figures for article 2.10: python3 scripts/art34.py issues/2/articles/10/images
# Greyscale, no text. Data from scripts/demo34_out.json and scripts/bench34_out.json.
import os, sys, math, json
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(f'{HERE}/demo34_out.json')); BN = json.load(open(f'{HERE}/bench34_out.json'))
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
def new(): im = Image.new('L', (W, H), BG); return im, ImageDraw.Draw(im)
def dashed(d, p0, p1, c=AX, step=14, w=2):
    (a0, b0), (a1, b1) = p0, p1; L = math.hypot(a1 - a0, b1 - b0); n = max(1, int(L // step))
    for i in range(n):
        t0, t1 = i / n, (i + .5) / n
        d.line([(a0 + (a1 - a0) * t0, b0 + (b1 - b0) * t0), (a0 + (a1 - a0) * t1, b0 + (b1 - b0) * t1)], fill=c, width=w)
def frame(d, x0=60, x1=690, y0=430, y1=40):
    d.line([(x0, y0), (x1, y0)], fill=AX, width=4); d.line([(x0, y0), (x0, y1)], fill=AX, width=4)
def hgrid(d, ys, x0=60, x1=690):
    for y in ys: d.line([(x0 - 10, y), (x0, y)], fill=AX, width=3); dashed(d, (x0 + 5, y), (x1, y), 40, 12, 1)
def dot(d, p, r, c): d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=c)
def poly(d, pts, c, w=5):
    d.line(pts, fill=c, width=w, joint='curve')
    for p in pts: dot(d, p, w + 2, c)

# Cover: two memory grids; one-sided transfers arc from the left grid into the right one.
im, d = new()
for gx in (60, 470):
    for i in range(6):
        for j in range(8):
            c = HI if (gx == 60 and (i * 8 + j) % 7 == 2) or (gx == 470 and (i * 8 + j) % 7 == 5) else DIM
            d.rectangle([gx + i * 32, 80 + j * 40, gx + i * 32 + 24, 80 + j * 40 + 30], fill=c)
for k, (a, b) in enumerate([(2, 5), (9, 12), (16, 19), (23, 26), (30, 33), (37, 40), (44, 47)]):
    i, j = a // 8, a % 8; p0 = (60 + i * 32 + 12, 80 + j * 40 + 15)
    i, j = b // 8, b % 8; p1 = (470 + i * 32 + 12, 80 + j * 40 + 15)
    pts = []
    for t in range(41):
        u = t / 40; x = p0[0] + (p1[0] - p0[0]) * u; y = p0[1] + (p1[1] - p0[1]) * u - math.sin(math.pi * u) * (60 + 10 * k)
        pts.append((x, y))
    for t in range(0, 40, 2): d.line([pts[t], pts[t + 1]], fill=MID, width=3)
im.save(f'{OUT}/cover.png')

# Latency ladder: pointer-chase ns against working set, log-log. 16 KiB .. 1 GiB; 0.5 .. 200 ns.
im, d = new(); frame(d)
fx = lambda b: 60 + (math.log2(b) - 14) / 16 * 620
fy = lambda ns: 430 - (math.log10(ns) - math.log10(0.5)) / (math.log10(200) - math.log10(0.5)) * 380
hgrid(d, [fy(v) for v in (1, 10, 100)])
pts = [(fx(b), fy(ns)) for b, ns in BN['chase']]
poly(d, pts, HI)
dashed(d, (60, fy(BN['syscall_ns'])), (690, fy(BN['syscall_ns'])), MID, 16, 3)
im.save(f'{OUT}/ladder.png')

# Incast: switch queue over the first 3 ms. Mid: PFC only (sawtooth at the pause threshold); bright: ECN rate control.
im, d = new(); frame(d)
pf, ec = D['incast']['pfc_only']['series'], D['incast']['ecn']['series']
top = 450; fy = lambda q: 430 - q / top * 380
hgrid(d, [fy(q) for q in (100, 200, 300, 400)])
dashed(d, (60, fy(400)), (690, fy(400)), HI, 8, 2)
for s, c in ((pf, MID), (ec, HI)):
    pts = [(62 + i / len(s) * 626, fy(q)) for i, q in enumerate(s)]
    d.line(pts, fill=c, width=3)
im.save(f'{OUT}/incast.png')

# Prefix cache hit rate against cache size (16 K .. 16 M tokens, log x). Exact-match cache: flat at zero.
im, d = new(); frame(d)
cv = D['prefix']['curve']
fx = lambda t: 90 + (math.log10(t) - math.log10(16e3)) / 3 * 580
fy = lambda h: 430 - h * 380
hgrid(d, [fy(h) for h in (0.25, 0.5, 0.75, 1.0)])
poly(d, [(fx(t), fy(h)) for t, h in cv], HI)
poly(d, [(fx(t), fy(D['prefix']['exact'])) for t, h in cv], MID, 3)
im.save(f'{OUT}/prefix.png')

# Fetch versus recompute, Llama 3.1 70B, 8,192 tokens: one bar per storage tier (log ms),
# dashed bright line = recomputing the prefill on 8 GPUs.
im, d = new(); frame(d)
row = D['fetch']['cases']['Llama 3.1 70B']['rows'][1]
tiers = [t for t, _ in D['fetch']['tiers']]
fy = lambda ms: 430 - (math.log10(ms) + 1) / 5 * 380        # 0.1 ms .. 10 s
hgrid(d, [fy(v) for v in (1, 10, 100, 1000)])
for i, t in enumerate(tiers):
    x = 95 + i * 85; v = row['fetch_ms'][t]
    d.rectangle([x, fy(v), x + 46, 430], fill=MID if v < row['recompute_ms'] else DIM)
dashed(d, (60, fy(row['recompute_ms'])), (690, fy(row['recompute_ms'])), HI, 14, 4)
im.save(f'{OUT}/fetch.png')

# Sparse recompute: error of the question's output against the fraction of chunk tokens recomputed.
# Left half: random network; right half: topic-structured chunks. Bright: chosen by KV deviation; mid: random choice.
im, d = new()
fr = D['blend']['fracs']
for k, key in enumerate(('random', 'structured')):
    x0 = 60 + k * 340; x1 = x0 + 290
    d.line([(x0, 430), (x1, 430)], fill=AX, width=4); d.line([(x0, 430), (x0, 40)], fill=AX, width=4)
    e = D['blend'][key]; top = e['random'][0] * 1.1
    fy = lambda v: 430 - v / top * 380
    for c, s in ((MID, e['random']), (HI, e['deviation'])):
        poly(d, [(x0 + f * 290, fy(v)) for f, v in zip(fr, s)], c, 4)
im.save(f'{OUT}/blend.png')

# KV bytes per token (log): 70B without GQA, 405B, 70B, 8B, DeepSeek-V3 with MLA.
im, d = new(); frame(d)
vals = [D['kv_mha_70b'], D['kv']['Llama 3.1 405B']['bytes'], D['kv']['Llama 3.1 70B']['bytes'], D['kv']['Llama 3.1 8B']['bytes'], D['kv']['DeepSeek-V3 (MLA)']['bytes']]
fy = lambda b: 430 - (math.log10(b) - 4) / 2.6 * 380
hgrid(d, [fy(v) for v in (1e4 * 3, 1e5, 1e5 * 3, 1e6)])
for i, v in enumerate(vals):
    x = 110 + i * 118; d.rectangle([x, fy(v), x + 64, 430], fill=HI if i == 4 else (DIM if i == 0 else MID))
im.save(f'{OUT}/kvbytes.png')
print('ok', sorted(os.listdir(OUT)))
