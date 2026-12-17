# Figures for article 2.09 (Phrack 73): python3 scripts/art33.py issues/2/articles/09/images
# Greyscale, no text. Charts use numbers printed in the Phrack 73 papers, or scripts/demo33_out.json.
import os, sys, math, json
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
def new(): im = Image.new('L', (W, H), BG); return im, ImageDraw.Draw(im)
def dashed(d, p0, p1, c=AX, step=14, w=2):
    (a0, b0), (a1, b1) = p0, p1; L = math.hypot(a1 - a0, b1 - b0); n = max(1, int(L // step))
    for i in range(n):
        t0, t1 = i / n, (i + .5) / n
        d.line([(a0 + (a1 - a0) * t0, b0 + (b1 - b0) * t0), (a0 + (a1 - a0) * t1, b0 + (b1 - b0) * t1)], fill=c, width=w)
def axes(d, ticks, top, x0=60, x1=690, y0=430, y1=40, log=False):
    d.line([(x0, y0), (x1, y0)], fill=AX, width=4); d.line([(x0, y0), (x0, y1)], fill=AX, width=4)
    f = (lambda v: y0 - (math.log10(v) / math.log10(top)) * (y0 - y1)) if log else (lambda v: y0 - v / top * (y0 - y1))
    for k in ticks:
        y = f(k); d.line([(x0 - 10, y), (x0, y)], fill=AX, width=3); dashed(d, (x0 + 5, y), (x1, y), 40, 12, 1)
    return f
def dot(d, p, r, c): d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=c)

# Cover: a 2600 Hz-style tone burst on the left resolving into square bits on the right.
im, d = new()
for x in range(30, 690, 2):
    t = (x - 30) / 660
    if t < 0.55:
        env = math.sin(math.pi * min(1, t / 0.55)) ** 0.5
        y = 240 - 150 * env * math.sin(x / 7.0)
    else:
        bit = int(((x - 393) // 33) * 2654435761 % 7 < 4)
        y = 240 - 150 * (1 if bit else -1)
    if x > 30: d.line([(px, py), (x, y)], fill=HI, width=7)
    px, py = x, y
for i in range(20): d.rectangle([40 + i * 33, 440, 40 + i * 33 + 18, 452], fill=MID if i % 3 else HI)
im.save(f'{OUT}/cover.png')

# Blue boxing: a notch filter on 2550-2650 Hz (shaded band), the 2600 Hz tone it catches (dim),
# a tone at 2549 Hz just outside (bright), and the 2400 Hz half of the standard break (mid).
im, d = new()
fx = lambda hz: 60 + (hz - 2300) / 450 * 630
d.line([(60, 430), (690, 430)], fill=AX, width=4)
d.rectangle([fx(2550), 50, fx(2650), 430], fill=55)
for hz, c, h in [(2400, MID, 330), (2600, 95, 330), (2549, HI, 330)]:
    for k in range(-14, 15):
        a = math.exp(-(k / 6) ** 2) * h
        d.line([(fx(hz) + k * 2, 430), (fx(hz) + k * 2, 430 - a)], fill=c, width=2)
for hz in range(2300, 2751, 50): d.line([(fx(hz), 430), (fx(hz), 442)], fill=AX, width=3)
im.save(f'{OUT}/bluebox.png')

# Time to exploit, 2018-2026 (Zero Day Clock, via Linenoise item 4). Log scale 0.1 to 1000 days.
# Bright bars: mean days; mid bars: median days (a median of 0.0 is drawn at the 0.1 floor).
im, d = new()
f = axes(d, (0.1, 1, 10, 100, 1000), 1000)
f = lambda v: 430 - (math.log10(max(v, 0.1)) + 1) / 4 * 390
for k in (0.1, 1, 10, 100, 1000):
    y = f(k); d.line([(50, y), (60, y)], fill=AX, width=3); dashed(d, (65, y), (690, y), 40, 12, 1)
tte = [(830.4, 771.0), (613.3, 485.3), (487.0, 231.2), (303.6, 68.2), (263.2, 67.9), (127.2, 5.3), (53.1, 0.5), (21.5, 0.0), (0.4, 0.0)]
for i, (mean, med) in enumerate(tte):
    x = 80 + i * 68
    d.rectangle([x, f(mean), x + 26, 430], fill=HI)
    d.rectangle([x + 30, f(med), x + 56, 430], fill=MID)
im.save(f'{OUT}/tte.png')

# K-Repro (A Journey Into Kernel Exploit Development in the LLM Era): N-day reproduction rates.
# Bars: 64% aggregate with retries; 58.6% pre-cutoff (34/58); 52.4% post-cutoff (22/42); 25% SyzDirect, one 24 h run.
im, d = new()
f = axes(d, (20, 40, 60), 70, x0=60)
for i, (v, c) in enumerate([(64, HI), (58.6, MID), (52.4, MID), (25, 95)]):
    x = 110 + i * 150; d.rectangle([x, f(v), x + 90, 430], fill=c)
im.save(f'{OUT}/krepro.png')

# Word Machines for Weird Machines: the funnel, log scale. Use candidates 680, free candidates 121,
# free x use pairs 82,280, call-related pairs 1,219, final candidates 59.
im, d = new()
f = lambda v: 430 - math.log10(v) / 5 * 390
for k in (1, 10, 100, 1000, 10000, 100000):
    y = f(k); d.line([(50, y), (60, y)], fill=AX, width=3); dashed(d, (65, y), (690, y), 40, 12, 1)
d.line([(60, 430), (690, 430)], fill=AX, width=4); d.line([(60, 430), (60, 40)], fill=AX, width=4)
for i, (v, c) in enumerate([(680, MID), (121, MID), (82280, HI), (1219, HI), (59, HI)]):
    x = 100 + i * 118; d.rectangle([x, f(v), x + 76, 430], fill=c)
im.save(f'{OUT}/funnel.png')

# Reflections on Trusting AI: share of outputs carrying the implant across generations Aux0, Gen1, Gen2.
# Bright: runtime payload on the trigger domain (100, 100, 100). Mid: self-copying training row (100, 30, 27).
# Dim baseline: false-fire on benign prompts (0, 0, 0).
im, d = new()
f = axes(d, (25, 50, 75, 100), 110)
xs = [140, 380, 620]
for series, c in [((100, 100, 100), HI), ((100, 30, 27), MID), ((0, 0, 0), 95)]:
    pts = [(x, f(v)) for x, v in zip(xs, series)]
    d.line(pts, fill=c, width=7)
    for p in pts: dot(d, p, 13, c)
im.save(f'{OUT}/virus.png')

# Our poisoning demo (scripts/demo33.py): attack success (bright) and clean accuracy (mid) against
# the number of poisoned training images, 0 to 160, on a log-like axis of equally spaced steps.
p = json.load(open(f'{HERE}/demo33_out.json'))['poison']['rows']
im, d = new()
f = axes(d, (25, 50, 75, 100), 105)
xs = [100 + i * 95 for i in range(len(p))]
for key, c in [('clean_acc', MID), ('attack_success', HI)]:
    pts = [(x, f(r[key])) for x, r in zip(xs, p)]
    d.line(pts, fill=c, width=7)
    for q in pts: dot(d, q, 12, c)
im.save(f'{OUT}/poison.png')

# Mystique: pairwise byte similarity between 20 builds of the same program (18.1, 9.2, 9.0, 7.7 percent).
im, d = new()
f = axes(d, (5, 10, 15, 20), 22)
for i, v in enumerate([18.1, 9.2, 9.0, 7.7]):
    x = 110 + i * 150; d.rectangle([x, f(v), x + 90, 430], fill=HI if i == 0 else MID)
im.save(f'{OUT}/mystique.png')
print('ok')
