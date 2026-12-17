# Figures for article 3.04: python3 scripts/art40.py issues/3/articles/04/images
# Greyscale, no text. Data from scripts/demo40_out.json.
import os, sys, math, json
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo40_out.json'))
W, H = 720, 480
BG, AX, DIM, MID, HI = 0, 150, 70, 175, 245
def new(): im = Image.new('L', (W, H), BG); return im, ImageDraw.Draw(im)
def dashed(d, p0, p1, c=AX, step=14, w=2):
    (a0, b0), (a1, b1) = p0, p1; L = math.hypot(a1 - a0, b1 - b0); n = max(1, int(L // step))
    for i in range(n):
        t0, t1 = i / n, (i + .5) / n
        d.line([(a0 + (a1 - a0) * t0, b0 + (b1 - b0) * t0), (a0 + (a1 - a0) * t1, b0 + (b1 - b0) * t1)], fill=c, width=w)

def zigzag(d, box, seg, c, w):
    x0, y0, x1, y1 = box; pts = []
    for k in range(seg + 1):
        pts.append((x0 + (x1 - x0) * k / seg, y0 if k % 2 == 0 else y1))
    d.line(pts, fill=c, width=w, joint='curve')

# Cover: a modular grid with a zigzag mark stretched to fill three different leftover spaces.
im, d = new()
for x in range(40, 700, 40): d.line([(x, 30), (x, 450)], fill=35, width=1)
for y in range(30, 460, 40): d.line([(40, y), (680, y)], fill=35, width=1)
d.rectangle([40, 30, 400, 270], fill=60); d.rectangle([440, 310, 680, 450], fill=60)
zigzag(d, (440, 30, 680, 270), 4, HI, 9); zigzag(d, (40, 310, 400, 450), 6, HI, 9); zigzag(d, (680 - 200, 280, 680, 300), 8, MID, 4)
im.save(f'{OUT}/cover.png')

# Responsive mark: one zigzag rule filling boxes of aspect ratio 1:4 to 4:1, with 2 to 6 segments.
im, d = new()
ars = [0.25, 0.5, 1.0, 2.0, 4.0]
for r, seg in enumerate((2, 3, 4)):
    for c, ar in enumerate(ars):
        cx, cy = 80 + c * 140, 90 + r * 150; area = 9000
        w = math.sqrt(area * ar); h = area / w; w, h = min(w, 128), min(h, 128)
        d.rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], outline=DIM, width=2)
        zigzag(d, (cx - w / 2 + 6, cy - h / 2 + 6, cx + w / 2 - 6, cy + h / 2 - 6), seg + (1 if ar > 1 else 0), HI if ar == 1 else MID, 5)
im.save(f'{OUT}/identity.png')

# Contrast: WCAG 2 ratio (x, log 1-21) against |APCA Lc| (y, 0-108) for 1,500 random color pairs.
im, d = new()
d.line([(60, 430), (690, 430)], fill=AX, width=4); d.line([(60, 430), (60, 40)], fill=AX, width=4)
fx = lambda r: 60 + math.log(r) / math.log(21) * 630; fy = lambda l: 430 - l / 108 * 390
dashed(d, (fx(4.5), 40), (fx(4.5), 430), HI, 10, 2); dashed(d, (60, fy(60)), (690, fy(60)), HI, 10, 2)
for wr, lc in D['contrast_random']['sample']:
    x, y = fx(wr), fy(lc); c = HI if (wr >= 4.5) != (lc >= 60) else MID
    d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=c)
im.save(f'{OUT}/contrast.png')

# Variable font: one simple letter (an "n" made of two stems and a shoulder) interpolated between a thin
# and a black master: seven instances along the weight axis; the dots mark their axis positions.
im, d = new()
x = 40
for k in range(7):
    t = k / 6; stem = 6 + t * 26; cw = 40 + stem * 1.3; top, base = 160, 340
    d.rectangle([x, top, x + stem, base], fill=HI)                       # left stem
    d.rectangle([x + cw - stem, top + 28, x + cw, base], fill=HI)         # right stem
    d.pieslice([x, top - 2, x + cw, top + 2 * 46], 180, 360, fill=HI)    # shoulder, outer
    d.pieslice([x + stem, top - 2 + stem * 0.75, x + cw - stem, top + 2 * 46 - stem * 0.2], 180, 360, fill=BG)
    d.rectangle([x + stem, top + 44, x + cw - stem, base], fill=BG)
    d.ellipse([x + cw / 2 - 6, 374, x + cw / 2 + 6, 386], fill=MID)
    x += cw + 20
d.line([(30, 380), (690, 380)], fill=AX, width=3)
im.save(f'{OUT}/variable.png')

# Type scale on an 8-unit baseline grid: bars show each step's size; ticks show its line height in grid units.
im, d = new()
S = D['scale']['steps']
for y in range(40, 440, 12): d.line([(60, y), (690, y)], fill=30, width=1)
for i, s in enumerate(S):
    x = 80 + i * 76; h = s['size'] * 6; lh = s['line'] * 6
    d.rectangle([x, 430 - lh, x + 46, 430], outline=DIM, width=2)
    d.rectangle([x + 8, 430 - h, x + 38, 430], fill=HI if s['step'] == 0 else MID)
im.save(f'{OUT}/scale.png')
print('ok', sorted(os.listdir(OUT)))
