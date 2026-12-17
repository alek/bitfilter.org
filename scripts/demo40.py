# Demonstrations for article 3.04 (graphic design since 2015).
# python3 scripts/demo40.py -> scripts/demo40_out.json. Pure Python + numpy, runs in about a second.
import json, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = {}

# ---------------------------------------------------------------- 1. WCAG 2.x contrast ratio vs APCA
def hex2rgb(h): h = h.lstrip('#'); return [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
def wcag_lum(rgb):
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in rgb]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
def wcag_ratio(fg, bg):
    a, b = wcag_lum(hex2rgb(fg)), wcag_lum(hex2rgb(bg)); hi, lo = max(a, b), min(a, b)
    return (hi + 0.05) / (lo + 0.05)
# APCA 0.0.98G-4g constants, as published by its author (Myndex) in the apca-w3 package.
def apca_Y(rgb):
    return sum(c ** 2.4 * k for c, k in zip(rgb, (0.2126729, 0.7151522, 0.0721750)))
def apca(fg, bg):
    t, b = apca_Y(hex2rgb(fg)), apca_Y(hex2rgb(bg))
    clamp = lambda y: y + (0.022 - y) ** 1.414 if y < 0.022 else y
    t, b = clamp(t), clamp(b)
    if abs(b - t) < 0.0005: return 0.0
    if b > t:   # dark text on light background
        s = (b ** 0.56 - t ** 0.57) * 1.14
        return 0.0 if s < 0.1 else (s - 0.027) * 100
    s = (b ** 0.65 - t ** 0.62) * 1.14       # light text on dark background
    return 0.0 if s > -0.1 else (s + 0.027) * 100
pairs = [('#000000', '#FFFFFF', 'black on white'), ('#FFFFFF', '#000000', 'white on black'),
         ('#767676', '#FFFFFF', 'mid gray on white'), ('#FFFFFF', '#FF6600', 'white on orange'),
         ('#000000', '#FF6600', 'black on orange'), ('#FFFFFF', '#0066CC', 'white on blue'),
         ('#999999', '#222222', 'gray on near-black (dark mode)'), ('#FFFFFF', '#E3000F', 'white on red'),
         ('#000000', '#E3000F', 'black on red'), ('#595959', '#F2F2F2', 'dark gray on off-white')]
OUT['contrast'] = [dict(label=l, fg=f, bg=b, wcag=round(wcag_ratio(f, b), 2), apca=round(apca(f, b), 1)) for f, b, l in pairs]
# 4,000 random pairs: how often do the two methods disagree about "readable body text"?
# Thresholds: WCAG 2 AA body text 4.5:1; APCA guidance Lc 75 for body text, Lc 60 minimum for content text.
rng = np.random.default_rng(1)
cols = ['#%02X%02X%02X' % tuple(rng.integers(0, 256, 3)) for _ in range(8000)]
R = []
for i in range(4000):
    f, b = cols[2 * i], cols[2 * i + 1]; R.append((wcag_ratio(f, b), abs(apca(f, b))))
R = np.array(R)
w_ok, a60, a75 = R[:, 0] >= 4.5, R[:, 1] >= 60, R[:, 1] >= 75
OUT['contrast_random'] = dict(n=len(R), wcag_pass=int(w_ok.sum()), apca60=int(a60.sum()), apca75=int(a75.sum()),
    wcag_pass_apca_fail60=int((w_ok & ~a60).sum()), wcag_fail_apca_pass60=int((~w_ok & a60).sum()),
    spearman=float(np.corrcoef(np.argsort(np.argsort(R[:, 0])), np.argsort(np.argsort(R[:, 1])))[0, 1]),
    sample=R[:1500].round(3).tolist())

# ---------------------------------------------------------------- 2. design tokens: alias resolution and themes
# A small token file in the shape of the Design Tokens Format Module (2025.10): "$value", "$type",
# and aliases written as {group.token}. Two themes override the semantic layer only.
TOK = {
 'color': {'$type': 'color',
   'ink':   {'$value': '#111111'}, 'paper': {'$value': '#FAFAF7'}, 'gray-6': {'$value': '#6B6B6B'},
   'gray-9': {'$value': '#9A9A9A'}, 'night': {'$value': '#161616'}, 'accent': {'$value': '#D9480F'}},
 'theme': {
   'light': {'text': {'$value': '{color.ink}'}, 'muted': {'$value': '{color.gray-6}'}, 'surface': {'$value': '{color.paper}'}, 'link': {'$value': '{color.accent}'}},
   'dark':  {'text': {'$value': '{color.paper}'}, 'muted': {'$value': '{color.gray-9}'}, 'surface': {'$value': '{color.night}'}, 'link': {'$value': '{color.accent}'}}},
 'size': {'$type': 'dimension', 'base': {'$value': {'value': 16, 'unit': 'px'}}}}
def resolve(ref, seen=()):
    path = ref.strip('{}').split('.'); node = TOK
    for p in path: node = node[p]
    v = node['$value']
    if isinstance(v, str) and v.startswith('{'):
        if ref in seen: raise ValueError('alias cycle')
        return resolve(v, seen + (ref,))
    return v
themes = {}
for th in ('light', 'dark'):
    vals = {k: resolve(f'{{theme.{th}.{k}}}') for k in ('text', 'muted', 'surface', 'link')}
    themes[th] = dict(values=vals, checks={k: dict(wcag=round(wcag_ratio(vals[k], vals['surface']), 2), apca=round(apca(vals[k], vals['surface']), 1))
                                           for k in ('text', 'muted', 'link')})
OUT['tokens'] = themes

# ---------------------------------------------------------------- 3. modular type scale on a baseline grid
base, ratio, baseline = 16, 1.25, 8
steps = []
for k in range(-2, 6):
    size = base * ratio ** k; lh = math.ceil(size * 1.3 / baseline) * baseline
    steps.append(dict(step=k, size=round(size, 2), line=lh, lines=lh // baseline))
OUT['scale'] = dict(base=base, ratio=ratio, baseline=baseline, steps=steps)

# ---------------------------------------------------------------- 4. a responsive mark: count distinct variants
# A zigzag "W" that must fill whatever box is left over (as in a responsive identity): for box aspect
# ratios from 1:4 to 4:1 and 2-6 zigzag segments, how many distinct marks does a simple rule produce?
variants = set()
for ar in np.round(np.exp(np.linspace(math.log(0.25), math.log(4), 31)), 3):
    for seg in range(2, 7):
        variants.add((float(ar), seg))
OUT['identity'] = dict(aspect_ratios=31, segment_counts=5, variants=len(variants))

json.dump(OUT, open(f'{HERE}/demo40_out.json', 'w'), indent=1)
for r in OUT['contrast']: print(f"{r['label']:<34}{r['wcag']:6.2f}:1  Lc {r['apca']:7.1f}")
print({k: v for k, v in OUT['contrast_random'].items() if k != 'sample'})
print(json.dumps(OUT['tokens'], indent=1)); print(OUT['scale']['steps'])
