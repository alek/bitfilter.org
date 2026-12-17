# Figures for article 12 (stack overflows): python3 scripts/art12.py issues/12/images
# Data charts read scripts/so_matrix_linux.json, scripts/so_nvd.json when present.
import json, math, os, sys
from PIL import Image, ImageDraw

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 170, 245
HERE = os.path.dirname(__file__)

# Cover: a column of stack frames; the lowest buffer spills upward through the frames above it.
im = Image.new('L', (W, H), BG); d = ImageDraw.Draw(im)
x0, x1 = 230, 490
for k, (y, hgt) in enumerate([(30, 70), (108, 90), (206, 60), (274, 120), (402, 50)]):
    d.rectangle([x0, y, x1, y + hgt], outline=HI, width=3)
fill_top = 120
for yy in range(fill_top, 394, 7):
    t = (yy - fill_top) / (394 - fill_top)
    for xx in range(x0 + 6, x1 - 4, 7):
        r = 0.6 + 2.6 * t
        d.ellipse([xx - r, yy - r, xx + r, yy + r], fill=HI)
im.save(f'{OUT}/cover.png')

# One stack frame on a 64-bit machine, low addresses at the bottom. The overflow runs upward from the buffer.
im = Image.new('L', (W, H), BG); d = ImageDraw.Draw(im)
rows = [('caller frame', 50, DIM), ('return address', 50, HI), ('saved frame pointer', 40, MID), ('canary', 30, 'canary'), ('local int', 30, DIM), ('char buf[16]', 110, 'buf')]
y = 40
for name, hgt, kind in rows:
    if kind == 'buf':
        d.rectangle([180, y, 470, y + hgt], outline=HI, width=3)
        for yy in range(y + 8, y + hgt - 4, 9):
            for xx in range(190, 465, 9): d.ellipse([xx - 2, yy - 2, xx + 2, yy + 2], fill=HI)
    elif kind == 'canary':
        for xx in range(180, 470, 12): d.rectangle([xx, y + 4, xx + 6, y + hgt - 4], fill=HI)
        d.rectangle([180, y, 470, y + hgt], outline=HI, width=2)
    else:
        d.rectangle([180, y, 470, y + hgt], fill=kind if kind != HI else None, outline=HI, width=3 if kind == HI else 1)
        if kind == HI:
            d.rectangle([186, y + 6, 464, y + hgt - 6], fill=HI)
    y += hgt + 6
# the overflow arrow, from the buffer upward
d.line([(520, 400), (520, 70)], fill=HI, width=5)
d.polygon([(504, 86), (536, 86), (520, 56)], fill=HI)
# the shadow stack: a separate copy of the return address, out of reach
d.rectangle([590, 86, 690, 140], outline=MID, width=3); d.rectangle([600, 96, 680, 130], fill=MID)
for xx in range(475, 585, 10): d.line([(xx, 113), (xx + 4, 113)], fill=MID, width=2)
im.save(f'{OUT}/frame.png')

# Mitigation matrix (Linux, gcc 15, glibc 2.41): rows are bugs, columns are builds.
J = os.path.join(HERE, 'so_matrix_linux.json')
if os.path.exists(J):
    M = json.load(open(J)); cols = list(M['configs']); cases = M['cases']
    im = Image.new('L', (W, H), BG); d = ImageDraw.Draw(im)
    cw, ch = 600 / len(cols), 420 / len(cases)
    for r, case in enumerate(cases):
        for c, cfg in enumerate(cols):
            o = M['configs'][cfg][r]; x, y = 100 + c * cw, 30 + r * ch
            cx, cy, s = x + cw / 2, y + ch / 2, min(cw, ch) * .32
            if o == 'caught': d.rectangle([cx - s, cy - s, cx + s, cy + s], fill=HI)
            elif o == 'crash':
                d.line([(cx - s, cy - s), (cx + s, cy + s)], fill=MID, width=3); d.line([(cx - s, cy + s), (cx + s, cy - s)], fill=MID, width=3)
            else: d.ellipse([cx - s * .35, cy - s * .35, cx + s * .35, cy + s * .35], outline=DIM + 40, width=2)
    for r in range(len(cases) + 1): d.line([(100, 30 + r * ch), (700, 30 + r * ch)], fill=DIM, width=1)
    im.save(f'{OUT}/matrix.png')

# Stack overflows per year in the CVE List: bars are counts (CWE-121, or "stack-based overflow" in the description), rings the share of all CVEs that year.
J = os.path.join(HERE, 'so_cvelist.json')
if os.path.exists(J):
    N = json.load(open(J)); ys = sorted(N)
    im = Image.new('L', (W, H), BG); d = ImageDraw.Draw(im)
    top = max(N[y]['stack_any'] for y in ys) * 1.1
    X = lambda i: 90 + 590 * i / (len(ys) - 1); Y = lambda v: 430 - 390 * v / top
    Ys = lambda p: 430 - 390 * p / 3.0  # share, 0 to 3%
    d.line([(60, 430), (705, 430)], fill=AX, width=2); d.line([(60, 40), (60, 430)], fill=AX, width=2)
    for v in range(250, int(top), 250):
        for xx in range(60, 705, 10): d.line([(xx, Y(v)), (xx + 3, Y(v))], fill=DIM)
    bw = 590 / len(ys) * .55
    for i, y in enumerate(ys):
        d.rectangle([X(i) - bw / 2, Y(N[y]['stack_any']), X(i) + bw / 2, 430], fill=HI)
    pts = [(X(i), Ys(100 * N[y]['stack_any'] / N[y]['all'])) for i, y in enumerate(ys)]
    dashed(d, pts, MID, 3, 3, 5) if False else d.line(pts, fill=MID, width=2)
    for x, yv in pts: d.ellipse([x - 7, yv - 7, x + 7, yv + 7], fill=BG, outline=MID, width=3)
    im.save(f'{OUT}/cves.png')
print('done')
