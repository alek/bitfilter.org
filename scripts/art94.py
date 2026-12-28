# Figures for article 7.09: python3 scripts/art94.py issues/7/articles/09/images
# Grayscale, no text (the captions in the article carry the labels). Numbers from scripts/demo94_out.json; fields
# recomputed with the functions in scripts/demo94.py (the bracket, the margins and the box-minus-disk field).
import os, sys, json, math
import numpy as np
import torch
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import demo94 as dm
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
D = json.load(open(f'{HERE}/demo94_out.json'))
W, H = 720, 480
def new(c=0): im = Image.new('L', (W, H), c); return im, ImageDraw.Draw(im)

# ---------------------------------------------------------------- cover: the bracket's field and its labelled faces
n = 720; xs = torch.linspace(-1.8, 1.8, n); ys = torch.linspace(-1.2, 1.2, 480)
X, Y = torch.meshgrid(xs, ys, indexing='xy')
F, phi, m = dm.margins(dm.bracket(), X, Y, None)
Fn = F.numpy()
bands = (np.floor(Fn / 0.08) % 2 == 0)
img = np.where(Fn <= 0, np.where(bands, 34, 22), np.where(bands, 14, 0)).astype(np.uint8)
names = list(m); owner = torch.stack([m[k] for k in names]).argmax(0).numpy()
h = float(xs[1] - xs[0])
edge = np.abs(Fn) < 3.2 * h
shades = [255, 85, 205, 130, 240, 60, 175, 105, 225]
for i in range(len(names)):
    img[edge & (owner == i)] = shades[i]
Image.fromarray(img[::-1]).save(f'{OUT}/cover.png')

# ---------------------------------------------------------------- dependency map
im, d = new(0)
cols = [
 ['calc', 'float'],
 ['diffgeo', 'splines', 'robust', 'topo'],
 ['brep', 'csg', 'frep', 'mesh', 'constr', 'ad'],
 ['kernel', 'tol', 'implicit', 'gpu'],
 ['torchcad']]
edges = [('calc', 'diffgeo'), ('calc', 'splines'), ('float', 'robust'), ('calc', 'ad'), ('float', 'splines'),
         ('diffgeo', 'frep'), ('diffgeo', 'brep'), ('splines', 'brep'), ('robust', 'brep'), ('robust', 'mesh'), ('topo', 'brep'),
         ('topo', 'csg'), ('csg', 'frep'), ('frep', 'mesh'), ('brep', 'kernel'), ('csg', 'kernel'), ('constr', 'kernel'),
         ('brep', 'tol'), ('constr', 'tol'), ('ad', 'implicit'), ('ad', 'gpu'), ('frep', 'gpu'), ('diffgeo', 'constr'),
         ('kernel', 'torchcad'), ('tol', 'torchcad'), ('implicit', 'torchcad'), ('gpu', 'torchcad'), ('mesh', 'torchcad'), ('frep', 'torchcad')]
pos = {}
for ci, col in enumerate(cols):
    x = 70 + ci * 145
    for ri, k in enumerate(col):
        y = H / 2 + (ri - (len(col) - 1) / 2) * 70
        pos[k] = (x, y)
for a, b in edges:
    (x0, y0), (x1, y1) = pos[a], pos[b]
    d.line([x0 + 34, y0, x1 - 34, y1], fill=70, width=2)
for k, (x, y) in pos.items():
    big = k == 'torchcad'
    w2, h2 = (44, 30) if big else (34, 20)
    d.rounded_rectangle([x - w2, y - h2, x + w2, y + h2], radius=8, fill=240 if big else 170, outline=255)
im.save(f'{OUT}/deps.png')

# ---------------------------------------------------------------- robustness: orientation sign maps
im, d = new(0)
S = D['orient2d']['signs']; N = len(S)
val = {'+': 235, '-': 30, '0': 128}
A = np.zeros((N, N), np.uint8); Bx = np.zeros((N, N), np.uint8)
for j, row in enumerate(S):
    for i in range(N):
        A[j, i] = val[row[2 * i]]; Bx[j, i] = val[row[2 * i + 1]]
pa = Image.fromarray(A[::-1]).resize((300, 300), Image.NEAREST); pb = Image.fromarray(Bx[::-1]).resize((300, 300), Image.NEAREST)
im.paste(pa, (40, 90)); im.paste(pb, (380, 90))
im.save(f'{OUT}/robust.png')

# ---------------------------------------------------------------- bases: power basis against de Casteljau; the circle
im, d = new(0)
B = D['basis']
def px(deg): return 60 + (deg - 5) / 35 * 280
def py(e): return 60 + (math.log10(max(e, 1e-17)) - 2) / (-19) * 360
d.line([60, py(1e-16), 340, py(1e-16)], fill=50)
d.line([60, py(1.0), 340, py(1.0)], fill=50)
for key, g in (('power_horner_max_err', 110), ('decasteljau_max_err', 250)):
    pts = [(px(r['degree']), py(r[key])) for r in B]
    d.line(pts, fill=g, width=3)
    for x, y in pts: d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=g)
cx, cy, R0 = 540, 240, 150
eb = D['circle']['bezier_err_curve']; en = D['circle']['nurbs_err_curve']
ang = np.linspace(0, math.pi / 2, len(eb))
for q in range(4):
    pts = [(cx + R0 * (1 + 400 * e) * math.cos(a + q * math.pi / 2), cy - R0 * (1 + 400 * e) * math.sin(a + q * math.pi / 2)) for a, e in zip(ang, eb)]
    d.line(pts, fill=120, width=3)
angn = np.linspace(0, 2 * math.pi, len(en))
ptsn = [(cx + R0 * (1 + 400 * e) * math.cos(a), cy - R0 * (1 + 400 * e) * math.sin(a)) for a, e in zip(angn, en)]
d.line(ptsn, fill=250, width=2)
im.save(f'{OUT}/basis.png')

# ---------------------------------------------------------------- pseudo-distance: error map and the shared-face union
G = dm.pseudo_sdf() if False else None
from scipy.spatial import cKDTree
n2 = 361; xs2 = np.linspace(-2, 2, n2); X2, Y2 = np.meshgrid(xs2, xs2)
box = dm.sd_box(X2, Y2, 0, 0, 1.0, 0.6); disk = np.hypot(X2 - 1.0, Y2 - 0.6) - 0.5; F2 = np.maximum(box, -disk)
t = np.linspace(0, 1, 20001)
bp = np.vstack([np.c_[-1 + 2 * t, -0.6 + 0 * t], np.c_[-1 + 2 * t, 0.6 + 0 * t], np.c_[-1 + 0 * t, -0.6 + 1.2 * t], np.c_[1 + 0 * t, -0.6 + 1.2 * t]])
bp = bp[np.hypot(bp[:, 0] - 1, bp[:, 1] - 0.6) >= 0.5]
a = np.linspace(0, 2 * np.pi, 40001); arc = np.c_[1 + 0.5 * np.cos(a), 0.6 + 0.5 * np.sin(a)]
arc = arc[dm.sd_box(arc[:, 0], arc[:, 1], 0, 0, 1.0, 0.6) <= 1e-12]
dd, _ = cKDTree(np.vstack([bp, arc])).query(np.c_[X2.ravel(), Y2.ravel()]); dd = dd.reshape(X2.shape)
err = np.abs(np.abs(F2) - dd)
e8 = np.clip(err / 0.45, 0, 1) ** 0.6 * 230
img = e8.astype(np.uint8)
img[np.abs(F2) < 0.012] = 255
img[(F2 < 0) & (np.abs(F2) >= 0.012)] = 45
im = Image.new('L', (W, H), 0)
im.paste(Image.fromarray(img[::-1]).resize((400, 400)), (20, 40))
xs3 = np.linspace(-1.3, 1.3, 261); ys3 = np.linspace(-0.8, 0.8, 161); X3, Y3 = np.meshgrid(xs3, ys3)
U = np.minimum(dm.sd_box(X3, Y3, -0.5, 0, 0.5, 0.5), dm.sd_box(X3, Y3, 0.5, 0, 0.5, 0.5)); Ue = dm.sd_box(X3, Y3, 0, 0, 1.0, 0.5)
for k, fld in enumerate((U, Ue)):
    pic = np.where(fld <= -0.05, 220, np.where(fld <= 0, 70, 0)).astype(np.uint8)
    im.paste(Image.fromarray(pic[::-1]).resize((261, 161)), (440, 50 + k * 200))
im.save(f'{OUT}/pseudo.png')

# ---------------------------------------------------------------- winning margin: m for slot/floor and the labels
im = Image.new('L', (W, H), 0)
xs4 = torch.linspace(-1.6, 1.6, 340); X4, Y4 = torch.meshgrid(xs4, xs4, indexing='xy')
F4, ph4, m4 = dm.margins(dm.bracket(), X4, Y4, None)
mv = m4['slot/floor'].numpy(); Fv = F4.numpy()
pic = np.where(mv >= 0, 70 + np.clip(mv / 0.6, 0, 1) * 150, 30 * np.clip(1 + mv / 1.5, 0, 1)).astype(np.uint8)
pic[np.abs(mv) < 0.012] = 255
pic[np.abs(Fv) < 0.012] = 140
im.paste(Image.fromarray(pic[::-1]), (20, 70))
names4 = list(m4); own = torch.stack([m4[k] for k in names4]).argmax(0).numpy()
lab = np.zeros_like(Fv, np.uint8); hh = float(xs4[1] - xs4[0])
edge = np.abs(Fv) < 1.5 * hh
for i in range(len(names4)): lab[edge & (own == i)] = shades[i]
lab[(Fv < 0) & ~edge] = 28
im.paste(Image.fromarray(lab[::-1]), (380, 70))
# corners found by Gauss-Newton (exact positions from the demo's table): draw rings
corners = [(0.1, 0.6), (0.1, 0.1), (0.5, 0.1), (0.5, 0.6), (1.2, 0.6), (-0.25, -0.6)]
for cxp, cyp in corners:
    u = 380 + (cxp + 1.6) / 3.2 * 339; v = 70 + (1.6 - cyp) / 3.2 * 339
    ImageDraw.Draw(im).ellipse([u - 7, v - 7, u + 7, v + 7], outline=255, width=2)
im.save(f'{OUT}/margin.png')

# ---------------------------------------------------------------- exposure curve
im, d = new(0)
ec = D['margin']['exposure_curve']
X5 = lambda dep: 60 + (dep - 0.05) / 1.53 * 600; Y5 = lambda M: 240 - M / 0.4 * 160
d.line([60, Y5(0), 660, Y5(0)], fill=60)
d.line([X5(1.2), 60, X5(1.2), 420], fill=40)
mx = max(r['labelled_points'] for r in ec)
for r in ec:
    hgt = r['labelled_points'] / mx * 120
    d.rectangle([X5(r['depth']) - 3, 440 - hgt, X5(r['depth']) + 3, 440], fill=90)
d.line([(X5(r['depth']), Y5(r['M'])) for r in ec], fill=250, width=4)
im.save(f'{OUT}/exposure.png')

# ---------------------------------------------------------------- interference gradients near contact (log-log)
im, d = new(0)
rows = [r for r in D['interference']['disks'] if r['d'] < 2]
co = [r for r in D['interference']['coarse']]
LX = lambda depth: 60 + (math.log10(depth) + 3.2) / 3.2 * 600
LY = lambda g: 430 - (math.log10(max(abs(g), 1e-8)) + 7) / 8.3 * 380
for key, g, w in (('dArea_dd', 110, 3), ('dV_dd', 250, 3)):
    pts = [(LX(2 - r['d']), LY(r[key])) for r in rows]
    d.line(pts, fill=g, width=w)
    for x, y in pts: d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=g)
ptsq = [(LX(2 - r['d']), LY(r['dQ_dd'])) for r in co]
for i in range(len(ptsq) - 1):
    x0, y0 = ptsq[i]; x1, y1 = ptsq[i + 1]
    for k in range(0, 20, 2):
        d.line([x0 + (x1 - x0) * k / 20, y0 + (y1 - y0) * k / 20, x0 + (x1 - x0) * (k + 1) / 20, y0 + (y1 - y0) * (k + 1) / 20], fill=190, width=3)
for x, y in ptsq: d.rectangle([x - 4, y - 4, x + 4, y + 4], outline=190, width=2)
s3 = D['interference']['coarse'][0]['s3_dD_dd']
d.line([60, LY(s3), 660, LY(s3)], fill=60)
im.save(f'{OUT}/interf.png')
print('figures written to', OUT)
