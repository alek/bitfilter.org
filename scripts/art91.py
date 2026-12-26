# Figures for article 7.06: python3 scripts/art91.py issues/7/articles/06/images
# Grayscale, no text (the captions in the article carry the labels). Data from scripts/demo91_out.json, the
# 4x4:48 scheme in the git-ignored scripts/demo91_cache/schemes (from fmm.univ-lille.fr), and the list OMEGA below
# (bounds on the matrix multiplication exponent by year, from the papers cited in the article; the 1978–1986
# values are from Pan's 1984 survey and the Wikipedia table, see the colophon).
import os, sys, json, math, re
from fractions import Fraction
from PIL import Image, ImageDraw
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(f'{HERE}/demo91_out.json'))
W, H = 720, 480
def new(c=0): im = Image.new('L', (W, H), c); return im, ImageDraw.Draw(im)

OMEGA = [(1969, 2.8074), (1978, 2.796), (1979, 2.780), (1981, 2.522), (1982, 2.517), (1982.7, 2.496), (1986, 2.479),
         (1990, 2.3755), (2010, 2.3737), (2012, 2.3729), (2014, 2.3728639), (2020, 2.3728596), (2022, 2.371866),
         (2023, 2.371552), (2024, 2.371339), (2026.6, 2.371177), (2026.72, 2.258), (2026.75, 2.25)]

# Cover: the 48 rank-one terms of the rational 4x4:48 scheme, eight across and six down; each term is three 4x4
# tiles (the linear forms in A, in B, and the output pattern); a cell's brightness is the coefficient's magnitude
# (1, 1/2, 1/4, 1/8 from bright to dim), positive coefficients filled, negative ones drawn as hollow squares.
s = open(f'{HERE}/demo91_cache/schemes/444_48.mpl').read()
mats = re.findall(r'Matrix\(4, 4, \[(.*?)\]\)', s[s.index('TriadSet'):])
vals = [[Fraction(x) for x in re.findall(r'-?\d+(?:/\d+)?', m)] for m in mats]
tri = [vals[i:i + 3] for i in range(0, len(vals), 3)]
im, d = new(0)
c = 5; tile = 4 * c; gap_t = 3; gap_x = 12; gap_y = 16
tw = 3 * tile + 2 * gap_t
x0 = (W - (8 * tw + 7 * gap_x)) // 2; y0 = (H - (6 * tile + 5 * gap_y)) // 2
shade = {Fraction(1): 250, Fraction(1, 2): 195, Fraction(1, 4): 150, Fraction(1, 8): 115}
for t, (U, V, Wm) in enumerate(tri):
    bx = x0 + (t % 8) * (tw + gap_x); by = y0 + (t // 8) * (tile + gap_y)
    for q, M in enumerate((U, V, Wm)):
        tx = bx + q * (tile + gap_t)
        d.rectangle([tx - 1, by - 1, tx + tile, by + tile], outline=28)
        for k, v in enumerate(M):
            if v == 0: continue
            cx, cy = tx + (k % 4) * c, by + (k // 4) * c
            g = shade.get(abs(v), 100)
            if v > 0: d.rectangle([cx, cy, cx + c - 2, cy + c - 2], fill=g)
            else: d.rectangle([cx, cy, cx + c - 2, cy + c - 2], outline=g)
im.save(f'{OUT}/cover.png')

# Exponent timeline: bound on ω (vertical, 2.0 at the bottom to 3.0 at the top) against year (1965 to 2027, the
# last two years stretched tenfold so the 2026 steps are visible); the bright staircase is the upper bound, the
# dashed level at 2.25 from November 2026 marks the matching lower bound; the faint line is ω = 2.
def X(y):
    lo, mid, hi = 1965, 2025, 2027
    if y <= mid: return 50 + (W - 230) * (y - lo) / (mid - lo)
    return 50 + (W - 230) + 160 * (y - mid) / (hi - mid)
Y = lambda w: H - 40 - (H - 80) * (w - 2.0) / 1.0
im, d = new(0)
for w in (2.0, 2.25, 2.5, 2.75, 3.0): d.line([(40, Y(w)), (W - 20, Y(w))], fill=22)
d.line([(X(2025), 30), (X(2025), H - 30)], fill=40)
pts = [(X(1965), Y(3.0)), (X(1969), Y(3.0))]
for y, w in OMEGA:
    pts.append((X(y), pts[-1][1])); pts.append((X(y), Y(w)))
pts.append((X(2027), pts[-1][1]))
d.line(pts, fill=245, width=3)
for y, w in OMEGA: d.ellipse([X(y) - 3, Y(w) - 3, X(y) + 3, Y(w) + 3], fill=245)
for xx in range(int(X(2026.9)), int(X(2027)), 10): d.line([(xx, Y(2.25) + 6), (xx + 5, Y(2.25) + 6)], fill=150, width=2)
im.save(f'{OUT}/omega.png')

# Flip-graph walks: rank (vertical, from the standard algorithm's n^3 at the top) against flips taken (log scale),
# one staircase per walk; 2x2 walks dim, 3x3 bright, 4x4 mid gray.
runs = D['flips']['runs'] + D['flips2']['runs']
maxs = max(max(r['steps'], 2) for r in runs)
LX = lambda s: 50 + (W - 90) * math.log10(max(s, 1)) / math.log10(maxs * 1.2)
im, d = new(0)
for e in range(0, int(math.log10(maxs)) + 1):
    d.line([(LX(10 ** e), 30), (LX(10 ** e), H - 30)], fill=22)
for r in runs:
    n = r['n']; top = n ** 3; bot = {2: 7, 3: 22, 4: 46}[n]
    YR = lambda k: 40 + (H - 80) * (top - k) / (top - bot)
    shade = {2: 110, 3: 245, 4: 175}[n]
    pts = []
    for (st, rk) in r['history']:
        x = LX(st); y = YR(rk)
        if pts: pts.append((x, pts[-1][1]))
        pts.append((x, y))
    pts.append((LX(r['steps']), pts[-1][1]))
    d.line(pts, fill=shade, width=2)
    d.ellipse([pts[-1][0] - 3, pts[-1][1] - 3, pts[-1][0] + 3, pts[-1][1] + 3], fill=shade)
im.save(f'{OUT}/flips.png')

# Kernel ladder: GFLOP/s (log scale) against matrix size (log scale) for the four C kernels (dim to bright: ijk,
# ikj, blocked, packed) and Accelerate's sgemm on one thread (brightest, thick) and dgemm (dashed).
K = D['kernels']
LXn = lambda n: 60 + (W - 110) * (math.log2(n) - 5) / (12 - 5)
LY = lambda g: H - 40 - (H - 80) * (math.log10(max(g, 1)) - 0) / (math.log10(4000))
im, d = new(0)
for e in (1, 10, 100, 1000): d.line([(50, LY(e)), (W - 30, LY(e))], fill=25)
for kname, shade in (('mm_ijk', 80), ('mm_ikj', 130), ('mm_blocked', 160), ('mm_packed', 200)):
    pts = [(LXn(r['n']), LY(r['gflops'])) for r in K['c_kernels'] if r['kernel'] == kname]
    d.line(pts, fill=shade, width=2)
    for p in pts: d.ellipse([p[0] - 3, p[1] - 3, p[0] + 3, p[1] + 3], fill=shade)
for dt, dash in (('float32', False), ('float64', True)):
    pts = [(LXn(r['n']), LY(r['gflops'])) for r in K['blas']['1'] if r['dtype'] == dt]
    if not dash: d.line(pts, fill=250, width=4)
    else:
        for (a, b), (c2, e2) in zip(pts, pts[1:]):
            for t in range(0, 10, 2):
                d.line([(a + (c2 - a) * t / 10, b + (e2 - b) * t / 10), (a + (c2 - a) * (t + 1) / 10, b + (e2 - b) * (t + 1) / 10)], fill=230, width=3)
    for p in pts: d.ellipse([p[0] - 4, p[1] - 4, p[0] + 4, p[1] + 4], fill=250)
im.save(f'{OUT}/kernels.png')

# Roofline: attainable GFLOP/s (log) against arithmetic intensity in flops per byte (log); the slanted roof is the
# measured copy bandwidth, the flat roof the best single-thread sgemm; dots are sgemm at each size, placed at the
# intensity of a square product with minimal traffic, n/6 flops per byte for float32.
bw = D['bandwidth']['copy_GBps']; peak = max(r['gflops'] for r in K['blas']['1'] if r['dtype'] == 'float32')
IX = lambda i: 50 + (W - 90) * (math.log10(i) + 1) / 4.5
GY = lambda g: H - 40 - (H - 80) * (math.log10(g) - 0) / 3.6
im, d = new(0)
for e in (1, 10, 100, 1000): d.line([(40, GY(e)), (W - 20, GY(e))], fill=22)
for e in (0.1, 1, 10, 100, 1000): d.line([(IX(e), 30), (IX(e), H - 30)], fill=22)
ridge = peak / bw
d.line([(IX(0.1), GY(bw * 0.1)), (IX(ridge), GY(peak))], fill=200, width=3)
d.line([(IX(ridge), GY(peak)), (IX(3000), GY(peak))], fill=200, width=3)
for r in K['blas']['1']:
    if r['dtype'] != 'float32': continue
    i = r['n'] / 6
    if i < 0.1 or i > 3000: continue
    d.ellipse([IX(i) - 5, GY(r['gflops']) - 5, IX(i) + 5, GY(r['gflops']) + 5], fill=250)
for r in K['c_kernels']:
    if r['kernel'] != 'mm_packed': continue
    i = r['n'] / 6
    d.ellipse([IX(i) - 4, GY(r['gflops']) - 4, IX(i) + 4, GY(r['gflops']) + 4], outline=150, width=2)
im.save(f'{OUT}/roofline.png')

# Rounding error: max entrywise error relative to |A||B| (log) against recursion levels 0 to 5 for Strassen
# (bright) and Winograd's variant (mid gray), on inputs uniform in [0, 1] (solid) and [-1, 1] (dashed); level 0 is
# the classical BLAS product; the hollow square is one level of the 4x4:48 rational scheme, at level 2 (it does the
# work of two Strassen levels).
E = {r['dist']: r for r in D['error']['results']}
LXl = lambda l: 80 + (W - 160) * l / 5
EY = lambda e: H - 40 - (H - 80) * (math.log10(e) + 7.5) / 3.5
im, d = new(0)
for e in (1e-7, 1e-6, 1e-5, 1e-4): d.line([(50, EY(e)), (W - 30, EY(e))], fill=22)
for dist, dashed in (('uniform01', False), ('uniform11', True)):
    for alg, shade in (('strassen', 245), ('winograd', 150)):
        pts = [(LXl(0), EY(E[dist]['classical']['max_rel_to_absAB']))] + [(LXl(l), EY(E[dist][f'{alg}_L{l}']['max_rel_to_absAB'])) for l in range(1, 6)]
        if not dashed: d.line(pts, fill=shade, width=3)
        else:
            for (a, b), (c2, e2) in zip(pts, pts[1:]):
                for t in range(0, 10, 2):
                    d.line([(a + (c2 - a) * t / 10, b + (e2 - b) * t / 10), (a + (c2 - a) * (t + 1) / 10, b + (e2 - b) * (t + 1) / 10)], fill=shade, width=3)
        for p in pts: d.ellipse([p[0] - 3, p[1] - 3, p[0] + 3, p[1] + 3], fill=shade)
    v = E[dist]['rule48_L1']['max_rel_to_absAB']
    d.rectangle([LXl(2) - 6, EY(v) - 6, LXl(2) + 6, EY(v) + 6], outline=255, width=2)
im.save(f'{OUT}/error.png')

# Rectangular exponent: ω(1, 1, t), the cost exponent of multiplying n x n by n x n^t, for t from 0 to 1 (bright,
# the 2026 formula), against the trivial 2 + t (dim) and the floor of 2 (faint); the knee is α = 1/2.
R = D['counts']['rect']
TX = lambda t: 60 + (W - 120) * t
OY = lambda w: H - 50 - (H - 100) * (w - 1.9) / 1.2
im, d = new(0)
for w in (2.0, 2.25, 2.5, 2.75, 3.0): d.line([(50, OY(w)), (W - 40, OY(w))], fill=22)
d.line([(TX(0), OY(2)), (TX(1), OY(3))], fill=90, width=2)
d.line([(TX(r['t']), OY(r['omega_11t'])) for r in R], fill=250, width=4)
d.line([(TX(0.5), OY(1.95)), (TX(0.5), OY(2.0))], fill=200, width=2)
d.ellipse([TX(1) - 5, OY(2.25) - 5, TX(1) + 5, OY(2.25) + 5], fill=250)
im.save(f'{OUT}/rect.png')

# Ozaki slices: max error relative to |A||B| (log) against the number of int8 slices per input, for inputs
# uniform in [-1, 1] (bright) and with exponents spread over 2^-30 to 2^30 (mid gray); the faint levels are each
# input set's float64 BLAS error.
O = {r['dist']: r for r in D['ozaki']['results']}
SX = lambda s: 60 + (W - 120) * (s - 1) / 13
ZY = lambda e: H - 40 - (H - 80) * (math.log10(max(e, 1e-17)) + 17) / 17.5
im, d = new(0)
for e in range(-16, 1, 4): d.line([(50, ZY(10.0 ** e)), (W - 30, ZY(10.0 ** e))], fill=22)
for dist, shade in (('uniform', 245), ('wide', 150)):
    f = O[dist]['fp64_blas']
    for xx in range(60, W - 60, 12): d.line([(xx, ZY(f)), (xx + 6, ZY(f))], fill=shade // 2, width=2)
    pts = [(SX(x['s']), ZY(x['err'])) for x in O[dist]['slices']]
    d.line(pts, fill=shade, width=3)
    for p in pts: d.ellipse([p[0] - 3, p[1] - 3, p[0] + 3, p[1] + 3], fill=shade)
im.save(f'{OUT}/ozaki.png')
print('figures written to', OUT)
