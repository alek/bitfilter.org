# Figures for article 10's six-series experiment, drawn from scripts/tsrun2.json.
# python3 scripts/art10b.py issues/10/images
import json, math, os, sys
from PIL import Image, ImageDraw

OUT = sys.argv[1]
R = json.load(open(os.path.join(os.path.dirname(__file__), 'tsrun2.json')))
SER = [k for k in R if not k.startswith('_')]
W, H = 720, 480
BG, AX, CTX, TRUE, C2, ETS, BAND = 0, 150, 170, 245, 210, 150, 60

def dashed(d, pts, fill, width, on=7, off=6):
    # walk the polyline, drawing alternating segments of length on/off
    acc, draw = 0.0, True
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        L = math.hypot(x2 - x1, y2 - y1); t = 0.0
        while t < L:
            step = min((on if draw else off) - acc, L - t)
            a = (x1 + (x2 - x1) * t / L, y1 + (y2 - y1) * t / L); t += step
            b = (x1 + (x2 - x1) * t / L, y1 + (y2 - y1) * t / L)
            if draw: d.line([a, b], fill=fill, width=width)
            acc += step
            if acc >= (on if draw else off) - 1e-9: acc, draw = 0.0, not draw

def panel(d, box, s, band=True):
    x0, y0, x1, y1 = box
    tail, test = s['tail'], s['test']; c2 = s['methods']['Chronos-2']['last']; et = s['methods']['ETS']['last']
    allv = tail + test + c2['median'] + et['median'] + (c2['lo'] + c2['hi'] if band else [])
    lo, hi = min(allv), max(allv); pad = (hi - lo) * .08 or 1; lo -= pad; hi += pad
    n = len(tail) + len(test)
    X = lambda i: x0 + (x1 - x0) * i / (n - 1)
    Y = lambda v: y1 - (y1 - y0) * (v - lo) / (hi - lo)
    d.line([(x0, y1), (x1, y1)], fill=AX, width=1)
    k = len(tail)
    if band:
        poly = [(X(k + i), Y(v)) for i, v in enumerate(c2['hi'])] + [(X(k + i), Y(v)) for i, v in reversed(list(enumerate(c2['lo'])))]
        d.polygon(poly, fill=BAND)
    for yy in range(int(y0), int(y1), 8): d.line([(X(k - .5), yy), (X(k - .5), yy + 3)], fill=110)
    d.line([(X(i), Y(v)) for i, v in enumerate(tail)] + [(X(k), Y(test[0]))], fill=CTX, width=2)
    d.line([(X(k + i), Y(v)) for i, v in enumerate(test)], fill=TRUE, width=4)
    dashed(d, [(X(k + i), Y(v)) for i, v in enumerate(c2['median'])], C2, 3)
    dashed(d, [(X(k + i), Y(v)) for i, v in enumerate(et['median'])], ETS, 2, 2, 5)

# Six panels: the last origin of each series
im = Image.new('L', (W, H), BG); d = ImageDraw.Draw(im)
for i, name in enumerate(SER):
    c, r = i % 3, i // 3
    panel(d, (24 + c * 236, 30 + r * 225, 24 + c * 236 + 200, 30 + r * 225 + 180), R[name])
im.save(f'{OUT}/six.png')

# Dot plot: MASE per series (rows, in SER order) on a log axis
im = Image.new('L', (W, H), BG); d = ImageDraw.Draw(im)
lo, hi = math.log(.3), math.log(4.2)
X = lambda v: 60 + 620 * (math.log(v) - lo) / (hi - lo)
d.line([(X(1), 30), (X(1), 450)], fill=AX, width=2)
for v in (.5, 2):
    for yy in range(30, 450, 10): d.line([(X(v), yy), (X(v), yy + 3)], fill=90)
for i, name in enumerate(SER):
    y = 60 + i * 72; m = R[name]['methods']
    d.line([(60, y), (680, y)], fill=45, width=1)
    sn = m['Seasonal naive']['mase']; d.ellipse([X(sn) - 5, y - 5, X(sn) + 5, y + 5], fill=120)
    e = m['ETS']['mase']; d.ellipse([X(e) - 11, y - 11, X(e) + 11, y + 11], outline=200, width=3)
    b = m['Chronos-Bolt Small']['mase']; d.line([(X(b) - 9, y - 9), (X(b) + 9, y + 9)], fill=200, width=3); d.line([(X(b) - 9, y + 9), (X(b) + 9, y - 9)], fill=200, width=3)
    c = m['Chronos-2']['mase']; d.rectangle([X(c) - 9, y - 9, X(c) + 9, y + 9], fill=245)
im.save(f'{OUT}/mase.png')

# The break: unemployment forecast from February 2020
br = R['_break']
im = Image.new('L', (W, H), BG); d = ImageDraw.Draw(im)
tail, test = br['tail'], br['test']; n = len(tail) + len(test); k = len(tail)
X = lambda i: 60 + 620 * i / (n - 1); Y = lambda v: 430 - 390 * (v - 2) / (15.5 - 2)
d.line([(60, 430), (690, 430)], fill=AX, width=2); d.line([(60, 30), (60, 430)], fill=AX, width=2)
for name, val in (('Chronos-2', 245), ('ETS', 150)):
    m = br['methods'][name]
    poly = [(X(k + i), Y(v)) for i, v in enumerate(m['hi'])] + [(X(k + i), Y(v)) for i, v in reversed(list(enumerate(m['lo'])))]
    d.polygon(poly, fill=70 if name == 'Chronos-2' else 45)
for yy in range(30, 430, 8): d.line([(X(k - .5), yy), (X(k - .5), yy + 3)], fill=110)
d.line([(X(i), Y(v)) for i, v in enumerate(tail)] + [(X(k), Y(test[0]))], fill=CTX, width=3)
d.line([(X(k + i), Y(v)) for i, v in enumerate(test)], fill=TRUE, width=5)
dashed(d, [(X(k + i), Y(v)) for i, v in enumerate(br['methods']['Chronos-2']['median'])], 230, 4)
im.save(f'{OUT}/break.png')
print('six mase break')
