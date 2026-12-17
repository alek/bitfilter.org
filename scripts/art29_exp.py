# Experiment figures for article 29, exec'd from art29.py (shares its helpers and D = sae_data.json).
SW = D['sweep']
relu = sorted([r for r in SW if r['kind'] == 'relu'], key=lambda r: r['l0']); topk = sorted([r for r in SW if r['kind'] == 'topk'], key=lambda r: r['l0'])
lx0, lx1 = math.log10(min(r['l0'] for r in SW)) - 0.1, math.log10(max(r['l0'] for r in SW)) + 0.1
Xl = lambda v: x0 + 20 + (math.log10(v) - lx0) / (lx1 - lx0) * (x1 - x0 - 40)

# Frontier: FVU against L0.
fmax = max(r['fvu'] for r in SW) * 1.1
Yf = lambda v: yb - v / fmax * (yb - yt)
im, d = new(); axes(d)
for rows, mk in [(relu, dot), (topk, sq)]:
    pts = [(Xl(r['l0']), Yf(r['fvu'])) for r in rows]; poly(d, pts, HI, 5, dash=(mk is sq))
    for p in pts: mk(d, p, 9)
im.save(f'{OUT}/frontier.png')

# Loss recovered against L0.
lmin = min(r['loss_recovered'] for r in SW); lo = math.floor(lmin * 20) / 20
Yr = lambda v: yb - (v - lo) / (1 - lo) * (yb - yt)
im, d = new(); axes(d)
dashed(d, (x0, Yr(1)), (x1, Yr(1)), DIM, 14, 3)
for rows, mk in [(relu, dot), (topk, sq)]:
    pts = [(Xl(r['l0']), Yr(r['loss_recovered'])) for r in rows]; poly(d, pts, HI, 5, dash=(mk is sq))
    for p in pts: mk(d, p, 9)
im.save(f'{OUT}/loss.png')

# Interpretability proxy by basis: corrected (filled) and naive (outlined), ordered by corrected score.
IP = D['interp']; IN = D['interp_naive']; order = sorted(IP, key=lambda k: -IP[k]['prec_mean'])
im, d = new(); axes(d)
bw = (x1 - x0 - 40) / len(order); top = max(max(IP[k]['prec_mean'], IN[k]['prec_mean']) for k in IP) * 1.1
Yi = lambda v: yb - v / top * (yb - yt)
for i, k in enumerate(order):
    xc = x0 + 20 + bw * (i + .5)
    d.rectangle([xc - bw * .38, Yi(IP[k]['prec_mean']), xc - bw * .03, yb], fill=HI)
    d.rectangle([xc + bw * .03, Yi(IN[k]['prec_mean']), xc + bw * .38, yb], outline=HI, width=4)
im.save(f'{OUT}/interp.png')

# Seeds: histogram of best-match cosine.
hist = D['seeds']['hist']; hm = max(hist)
im, d = new(); axes(d)
bw = (x1 - x0 - 40) / len(hist)
for i, c in enumerate(hist):
    if c == 0: continue
    xa = x0 + 20 + i * bw; y = yb - c / hm * (yb - yt)
    d.rectangle([xa + 3, y, xa + bw - 3, yb], fill=HI if i >= 14 else MID)
dashed(d, (x0 + 20 + 14 * bw, yb), (x0 + 20 + 14 * bw, yt), AX, 14, 3)
im.save(f'{OUT}/seeds.png')

# Trained against random: three measures, pairs of bars.
RM = D['random_model']
pairs = [(IP['SAE (TopK, k=32)']['prec_mean'], RM['interp_sae']['prec_mean']),
         (IP['Residual basis']['prec_mean'], RM['interp_basis']['prec_mean']),
         (D['token_r2']['trained'], D['token_r2']['random'])]
im, d = new(); axes(d)
for i, (t, r) in enumerate(pairs):
    xc = x0 + 110 + i * 200
    d.rectangle([xc - 60, yb - max(t, 0) * (yb - yt), xc - 6, yb], fill=HI)
    d.rectangle([xc + 6, yb - max(r, 0) * (yb - yt), xc + 60, yb], outline=HI, width=5)
im.save(f'{OUT}/random.png')
