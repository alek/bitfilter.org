# Demonstration for article 7.09 (prerequisites for reading TorchCAD, arXiv 2612.37246). Everything is computed
# here from first principles with numpy, scipy and torch (CPU, float64); TorchCAD itself is not installed or run.
#   1. splines: de Casteljau against the power basis; the exact rational circle against a cubic Bezier; de Boor
#      evaluation and knot multiplicity against continuity
#   2. differential geometry: torus curvature from the fundamental forms (autograd) and from the implicit Hessian
#      (Goldman's formula), and Gauss-Bonnet
#   3. robustness: the orientation predicate near a line in floating point against exact rationals (Kettner et al.)
#      and Shewchuk's static error bound
#   4. topology: half-edge construction and the Euler characteristic of closed meshes; a non-manifold edge
#   5. CSG fields are not distance fields: max/min of exact SDFs against the exact distance, local extrema outside the
#      solid, and the shared-face union whose inward offset splits
#   6. the paper's winning margin (its Eq. 1), face labels, edge points by Gauss-Newton (its Eq. 3), the exposure
#      M as a parameter buries a face, its gradient by autograd against finite differences, and leaf names against
#      a B-rep-style face list when a slot closes
#   7. the interference metric (Section 6): gradients near contact and for a thin wall inside a body
# Usage: python3 scripts/demo94.py   (writes scripts/demo94_out.json; about a minute)
import json, math, os, time, itertools
from fractions import Fraction
import numpy as np
import torch
torch.set_default_dtype(torch.float64)
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = {}

# ---------------------------------------------------------------- 1. splines
def decasteljau(P, t):
    Q = np.array(P, float)
    for r in range(1, len(Q)):
        Q = (1 - t) * Q[:-1] + t * Q[1:]
    return Q[0]

def to_power(P):
    # monomial coefficients a_k of sum_i P_i B_i^n(t) = sum_k a_k t^k (exact integers times the P_i)
    n = len(P) - 1
    return [sum((-1) ** (k - i) * math.comb(n, k) * math.comb(k, i) * P[i] for i in range(k + 1)) for k in range(n + 1)]

def splines():
    rng = np.random.default_rng(7)
    res = []
    for n in (5, 10, 20, 30, 40):
        P = rng.uniform(-1, 1, n + 1)
        Pf = [Fraction(float(x)) for x in P]
        ts = np.linspace(0, 1, 201)
        e_dc = e_pw = 0.0
        a = [float(c) for c in to_power(Pf)]
        for t in ts:
            tf = Fraction(float(t))
            exact = sum(math.comb(n, i) * tf ** i * (1 - tf) ** (n - i) * Pf[i] for i in range(n + 1))
            dc = decasteljau(P, t)
            pw = 0.0
            for c in reversed(a): pw = pw * t + c
            e_dc = max(e_dc, abs(dc - float(exact))); e_pw = max(e_pw, abs(pw - float(exact)))
        res.append({'degree': n, 'decasteljau_max_err': e_dc, 'power_horner_max_err': e_pw,
                    'max_abs_power_coeff': max(abs(x) for x in a)})
    OUT['basis'] = res

    # rational quadratic circle, 9 control points (Piegl and Tiller, Section 7.5)
    w = math.sqrt(0.5)
    CP = np.array([[1, 0], [1, 1], [0, 1], [-1, 1], [-1, 0], [-1, -1], [0, -1], [1, -1], [1, 0]], float)
    W = np.array([1, w, 1, w, 1, w, 1, w, 1])
    U = [0, 0, 0, .25, .25, .5, .5, .75, .75, 1, 1, 1]
    def deboor(t, Pw, U, p):
        k = max(i for i in range(len(U) - 1) if U[i] <= t and (U[i] < U[i + 1] or i == len(U) - p - 2)) if t < 1 else len(U) - p - 2
        d = [Pw[j + k - p].copy() for j in range(p + 1)]
        for r in range(1, p + 1):
            for j in range(p, r - 1, -1):
                al = (t - U[j + k - p]) / (U[j + 1 + k - r] - U[j + k - p])
                d[j] = (1 - al) * d[j - 1] + al * d[j]
        return d[p]
    Pw = np.c_[CP * W[:, None], W]
    ts = np.linspace(0, 1, 20001)
    pts = np.array([deboor(t, Pw, U, 2) for t in ts]); xy = pts[:, :2] / pts[:, 2:]
    rad = np.hypot(xy[:, 0], xy[:, 1])
    # cubic Bezier quarter circle with the usual k = 4(sqrt2 - 1)/3
    k = 4 * (math.sqrt(2) - 1) / 3
    B = [np.array(p) for p in ([1, 0], [1, k], [k, 1], [0, 1])]
    bz = np.array([decasteljau(B, t) for t in np.linspace(0, 1, 20001)])
    rb = np.hypot(bz[:, 0], bz[:, 1])
    # speed of the rational parametrization (not arc length): ratio of max to min |C'(t)|
    sp = np.hypot(*np.gradient(xy, ts, axis=0).T)
    OUT['circle'] = {'nurbs_max_radius_err': float(np.max(np.abs(rad - 1))), 'nurbs_speed_ratio': float(sp.max() / sp.min()),
                     'bezier_k': k, 'bezier_max_radius_err': float(np.max(np.abs(rb - 1))),
                     'bezier_radius_range': [float(rb.min()), float(rb.max())],
                     'bezier_err_curve': [float(x) for x in (rb[::200] - 1)], 'nurbs_err_curve': [float(x) for x in (rad[::200] - 1)]}

    # cubic B-spline continuity against knot multiplicity: jump of derivatives at an interior knot
    def basis_curve(U, P, p):
        def C(t, der=0):
            # derivative by differencing control points (de Boor), then evaluation
            Uc, Pc, pc = list(U), np.array(P, float), p
            for _ in range(der):
                Pc = np.array([pc * (Pc[i + 1] - Pc[i]) / (Uc[i + pc + 1] - Uc[i + 1]) if Uc[i + pc + 1] > Uc[i + 1] else 0 * Pc[i]
                               for i in range(len(Pc) - 1)])
                Uc = Uc[1:-1]; pc -= 1
            if pc == 0:
                i = max(j for j in range(len(Uc) - 1) if Uc[j] <= t and Uc[j] < Uc[j + 1])
                return Pc[i]
            return deboor(t, np.c_[Pc, np.ones(len(Pc))], Uc, pc)[:-1] if Pc.ndim == 2 else deboor(t, np.c_[Pc[:, None], np.ones(len(Pc))], Uc, pc)[0]
        return C
    rng = np.random.default_rng(3)
    jumps = []
    for mult in (1, 2, 3):
        U = [0] * 4 + [0.5] * mult + [1] * 4
        P = rng.uniform(-1, 1, (len(U) - 4, 2))
        C = basis_curve(U, P, 3)
        e = 1e-9
        row = {'multiplicity': mult}
        for der in (0, 1, 2):
            row[f'jump_d{der}'] = float(np.linalg.norm(C(0.5 - e, der) - C(0.5 + e, der)))
        jumps.append(row)
    OUT['bspline_continuity'] = jumps

# ---------------------------------------------------------------- 2. differential geometry
def diffgeo():
    R, r = 2.0, 1.0
    def X(uv):
        u, v = uv[..., 0], uv[..., 1]
        return torch.stack(((R + r * torch.cos(v)) * torch.cos(u), (R + r * torch.cos(v)) * torch.sin(u), r * torch.sin(v)), -1)
    from torch.func import jacrev, hessian, vmap
    n = 64
    us = (torch.arange(n) + 0.5) * 2 * math.pi / n
    UV = torch.cartesian_prod(us, us)
    J = vmap(jacrev(X))(UV)                    # [N, 3, 2]
    Hs = vmap(hessian(X))(UV)                  # [N, 3, 2, 2]
    Xu, Xv = J[..., 0], J[..., 1]
    Nn = torch.linalg.cross(Xu, Xv); Nn = Nn / Nn.norm(dim=-1, keepdim=True)
    E, F, G = (Xu * Xu).sum(-1), (Xu * Xv).sum(-1), (Xv * Xv).sum(-1)
    L = (Hs[..., 0, 0] * Nn).sum(-1); M = (Hs[..., 0, 1] * Nn).sum(-1); Nf = (Hs[..., 1, 1] * Nn).sum(-1)
    K = (L * Nf - M * M) / (E * G - F * F)
    Hm = (E * Nf - 2 * F * M + G * L) / (2 * (E * G - F * F))
    v = UV[:, 1]
    K_exact = torch.cos(v) / (r * (R + r * torch.cos(v)))
    dA = torch.sqrt(E * G - F * F) * (2 * math.pi / n) ** 2
    # implicit torus f(p) = sqrt((sqrt(x^2+y^2) - R)^2 + z^2) - r; Goldman: K = -det([[H, g], [g^T, 0]]) / |g|^4
    def f(p): return torch.sqrt((torch.sqrt(p[0] ** 2 + p[1] ** 2) - R) ** 2 + p[2] ** 2) - r
    P3 = X(UV)
    g = vmap(jacrev(f))(P3); Hf = vmap(hessian(f))(P3)
    Bm = torch.zeros(len(P3), 4, 4); Bm[:, :3, :3] = Hf; Bm[:, :3, 3] = g; Bm[:, 3, :3] = g
    K_imp = -torch.linalg.det(Bm) / (g.norm(dim=-1) ** 4)
    # sphere Gauss-Bonnet for contrast (radius 1.3), and the mean curvature of the implicit sphere SDF = 1/R
    def S(uv):
        th, ph = uv[..., 0], uv[..., 1]
        return 1.3 * torch.stack((torch.sin(th) * torch.cos(ph), torch.sin(th) * torch.sin(ph), torch.cos(th)), -1)
    th = (torch.arange(n) + 0.5) * math.pi / n; ph = (torch.arange(2 * n) + 0.5) * math.pi / n
    UV2 = torch.cartesian_prod(th, ph)
    J2 = vmap(jacrev(S))(UV2); H2 = vmap(hessian(S))(UV2)
    a, b = J2[..., 0], J2[..., 1]
    N2 = torch.linalg.cross(a, b); N2 = N2 / N2.norm(dim=-1, keepdim=True)
    E2, F2, G2 = (a * a).sum(-1), (a * b).sum(-1), (b * b).sum(-1)
    L2 = (H2[..., 0, 0] * N2).sum(-1); M2 = (H2[..., 0, 1] * N2).sum(-1); Q2 = (H2[..., 1, 1] * N2).sum(-1)
    K2 = (L2 * Q2 - M2 ** 2) / (E2 * G2 - F2 ** 2)
    dA2 = torch.sqrt(E2 * G2 - F2 ** 2) * (math.pi / n) ** 2
    OUT['curvature'] = {
        'torus_R_r': [R, r], 'grid': n,
        'K_param_max_err': float((K - K_exact).abs().max()), 'K_implicit_max_err': float((K_imp - K_exact).abs().max()),
        'K_range': [float(K_exact.min()), float(K_exact.max())],
        'H_range': [float(Hm.min()), float(Hm.max())],
        'gauss_bonnet_torus': float((K * dA).sum()), 'gauss_bonnet_sphere': float((K2 * dA2).sum()), 'four_pi': 4 * math.pi}

# ---------------------------------------------------------------- 3. robustness
def robustness():
    eps = 2.0 ** -53
    q, r = (12.0, 12.0), (24.0, 24.0)
    N = 256; u = 2.0 ** -53
    wrong = zero_wrong = filt_caught = filt_uncertain = 0
    signs = []
    for j in range(N):
        row = ''
        for i in range(N):
            px, py = 0.5 + i * u, 0.5 + j * u
            dl = (q[0] - px) * (r[1] - py); dr = (q[1] - py) * (r[0] - px)
            det = dl - dr
            ex = (Fraction(q[0]) - Fraction(px)) * (Fraction(r[1]) - Fraction(py)) - (Fraction(q[1]) - Fraction(py)) * (Fraction(r[0]) - Fraction(px))
            sf = (det > 0) - (det < 0); se = (ex > 0) - (ex < 0)
            bound = (3 + 16 * eps) * eps * (abs(dl) + abs(dr))
            unsure = abs(det) <= bound
            filt_uncertain += unsure
            if sf != se:
                wrong += 1; filt_caught += unsure
                if se == 0 or sf == 0: zero_wrong += 1
            row += '+' if sf > 0 else ('-' if sf < 0 else '0')
            row += '+' if se > 0 else ('-' if se < 0 else '0')
        signs.append(row)
    OUT['orient2d'] = {'grid': N, 'step': 'one ulp of 0.5 (2^-53)', 'q': q, 'r': r, 'wrong_sign': wrong,
                       'of_which_zero_involved': zero_wrong, 'filter_uncertain': filt_uncertain, 'wrong_caught_by_filter': filt_caught,
                       'signs': signs}

# ---------------------------------------------------------------- 4. topology
def halfedge(faces):
    he = {}
    for fi, f in enumerate(faces):
        for k in range(len(f)):
            a, b = f[k], f[(k + 1) % len(f)]
            if (a, b) in he: return {'ok': False, 'reason': 'directed edge used twice (orientation or non-manifold)'}
            he[(a, b)] = fi
    unpaired = [e for e in he if (e[1], e[0]) not in he]
    edges = {frozenset(e) for e in he}
    inc = {}
    for f in faces:
        for k in range(len(f)): inc[frozenset((f[k], f[(k + 1) % len(f)]))] = inc.get(frozenset((f[k], f[(k + 1) % len(f)])), 0) + 1
    V = len({v for f in faces for v in f}); E = len(edges); Fc = len(faces)
    chi = V - E + Fc
    return {'ok': not unpaired, 'V': V, 'E': E, 'F': Fc, 'chi': chi, 'genus': (2 - chi) / 2 if not unpaired else None,
            'half_edges': len(he), 'max_faces_per_edge': max(inc.values())}

def topology():
    cube = [[0, 1, 2, 3], [4, 7, 6, 5], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0]]
    def torus(n, m, g=1):
        idx = lambda i, j: (i % n) * m + (j % m)
        return [[idx(i, j), idx(i + 1, j), idx(i + 1, j + 1), idx(i, j + 1)] for i in range(n) for j in range(m)]
    tet = [[0, 1, 2], [0, 3, 1], [1, 3, 2], [2, 3, 0]]
    # two cubes sharing one edge: cube 2's edge (3,7) glued onto cube 1's edge (1,5), only those two vertices shared
    c2 = [[(v + 8) for v in f] for f in cube]; g2 = {8 + 3: 1, 8 + 7: 5}
    c2 = [[g2.get(v, v) for v in f] for f in c2]
    nm = cube + c2
    inc = {}
    for f in nm:
        for k in range(len(f)): e = frozenset((f[k], f[(k + 1) % len(f)])); inc[e] = inc.get(e, 0) + 1
    OUT['euler'] = {'cube': halfedge(cube), 'tetrahedron': halfedge(tet), 'torus_12x8': halfedge(torus(12, 8)),
                    'two_cubes_sharing_edge': {'faces': len(nm), 'max_faces_per_edge': max(inc.values()),
                                               'edges_with_4_faces': sum(1 for v in inc.values() if v == 4),
                                               'halfedge': halfedge(nm)}}

# ---------------------------------------------------------------- 5. CSG fields against distance
def sd_box(x, y, cx, cy, hx, hy):
    qx, qy = np.abs(x - cx) - hx, np.abs(y - cy) - hy
    return np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) + np.minimum(np.maximum(qx, qy), 0)

def pseudo_sdf():
    from scipy.spatial import cKDTree
    from scipy import ndimage
    n = 801; xs = np.linspace(-2, 2, n); X, Y = np.meshgrid(xs, xs); h = xs[1] - xs[0]
    box = sd_box(X, Y, 0, 0, 1.0, 0.6); disk = np.hypot(X - 1.0, Y - 0.6) - 0.5
    F = np.maximum(box, -disk)
    # exact distance to the boundary of box minus disk, from a dense boundary sample
    t = np.linspace(0, 1, 40001)
    edges = [np.c_[-1 + 2 * t, -0.6 + 0 * t], np.c_[-1 + 2 * t, 0.6 + 0 * t], np.c_[-1 + 0 * t, -0.6 + 1.2 * t], np.c_[1 + 0 * t, -0.6 + 1.2 * t]]
    bp = np.vstack(edges); bp = bp[np.hypot(bp[:, 0] - 1, bp[:, 1] - 0.6) >= 0.5]
    a = np.linspace(0, 2 * np.pi, 80001); arc = np.c_[1 + 0.5 * np.cos(a), 0.6 + 0.5 * np.sin(a)]
    arc = arc[sd_box(arc[:, 0], arc[:, 1], 0, 0, 1.0, 0.6) <= 1e-12]
    bpts = np.vstack([bp, arc])
    d, _ = cKDTree(bpts).query(np.c_[X.ravel(), Y.ravel()]); d = d.reshape(X.shape) * np.sign(F)
    err = np.abs(F - d)
    gy, gx = np.gradient(F, h); gn = np.hypot(gx, gy)
    # local maxima of F outside the solid (3x3 neighbourhood, away from the border)
    mx = ndimage.maximum_filter(F, size=5)
    locmax = (F == mx) & (F > 0.02); locmax[:3] = locmax[-3:] = False; locmax[:, :3] = locmax[:, -3:] = False
    lm = np.argwhere(locmax)
    # union of two boxes sharing the face x = 0
    b1 = sd_box(X, Y, -0.5, 0, 0.5, 0.5); b2 = sd_box(X, Y, 0.5, 0, 0.5, 0.5); U = np.minimum(b1, b2)
    Ue = sd_box(X, Y, 0, 0, 1.0, 0.5)
    lab_csg = ndimage.label(U <= -0.05)[1]; lab_exact = ndimage.label(Ue <= -0.05)[1]
    i0 = np.argmin(np.abs(xs)); j0 = np.argmin(np.abs(xs))
    OUT['pseudo_sdf'] = {
        'grid': n, 'max_err_outside': float(err[F > 0].max()), 'max_err_inside': float(err[F < 0].max()),
        'frac_err_gt_1e-3': float((err > 1e-3).mean()),
        'F_never_exceeds_distance': bool((np.abs(F) <= np.abs(d) + 2e-4).all()),
        'grad_norm_p01_p99': [float(np.percentile(gn[2:-2, 2:-2], 1)), float(np.percentile(gn[2:-2, 2:-2], 99))],
        'local_maxima_outside': [[float(xs[c]), float(xs[r]), float(F[r, c])] for r, c in lm[:6]],
        'shared_face_F_at_center': float(U[j0, i0]), 'exact_sdf_at_center': float(Ue[j0, i0]),
        'inward_offset_components_csg': int(lab_csg), 'inward_offset_components_exact': int(lab_exact)}
    return {'X': X, 'Y': Y, 'F': F, 'd': d, 'err': err, 'U': U}

# ---------------------------------------------------------------- 6. winning margin
# A tiny CSG interpreter in 2D. Leaves are halfplanes n.x <= c (field n.x - c) and disks; Booleans are min (union),
# max (intersection) and max(a, -b) (difference). For each leaf we record the Booleans on its path to the root and,
# at each, the sibling field, so that Eq. 1 of the paper can be evaluated: m_v = min over the path of
# sgn(P) * (f_sibling - f_child), with sgn = +1 for min and -1 for max, the subtracted child entering as -f.
class Leaf:
    def __init__(s, name, kind, *p): s.name, s.kind, s.p = name, kind, p
    def field(s, x, y, th):
        if s.kind == 'half':
            nx, ny, c = (v(th) if callable(v) else v for v in s.p); return nx * x + ny * y - c
        cx, cy, rr = (v(th) if callable(v) else v for v in s.p)
        return torch.sqrt((x - cx) ** 2 + (y - cy) ** 2) - rr
class Op:
    def __init__(s, kind, *ch): s.kind, s.ch = kind, ch

def evaluate(node, x, y, th, path=(), out=None):
    # returns the field of node; fills out[leafname] = (phi, [(sgn, f_child, f_sibling), ...]) for margins
    if out is None: out = {}
    if isinstance(node, Leaf):
        f = node.field(x, y, th); out[node.name] = [f, list(path)]; return f, out
    fs = []
    for k, c in enumerate(node.ch):
        sub = {}
        f, sub = evaluate(c, x, y, th, (), sub)
        if node.kind == 'diff' and k == 1: f = -f
        fs.append((f, sub))
    vals = [f for f, _ in fs]
    if node.kind == 'union': F = torch.stack(vals).min(0).values; sgn = 1
    else: F = torch.stack(vals).max(0).values; sgn = -1
    for k, (f, sub) in enumerate(fs):
        others = [vals[j] for j in range(len(vals)) if j != k]
        sib = torch.stack(others).min(0).values if node.kind == 'union' else torch.stack(others).max(0).values
        for name, (phi, pth) in sub.items():
            out[name] = [phi, [(sgn, f, sib)] + pth]
    return F, out

def margins(tree, x, y, th):
    F, info = evaluate(tree, x, y, th)
    m = {}
    for name, v in info.items():
        phi, pth = v[0], v[1]
        terms = [s * (sib - fc) for s, fc, sib in pth]
        m[name] = torch.stack(terms).min(0).values if terms else torch.full_like(phi, float('inf'))
    return F, {k: v[0] for k, v in info.items()}, m

def bracket(depth=0.5, slot_x=0.3, slot_w=0.4, boss_r=0.35, W=2.4, H=1.2):
    plate = Op('inter', Leaf('plate/right', 'half', 1., 0., W / 2), Leaf('plate/left', 'half', -1., 0., W / 2),
               Leaf('plate/top', 'half', 0., 1., H / 2), Leaf('plate/bottom', 'half', 0., -1., H / 2))
    d = depth if callable(depth) else (lambda th, d=depth: d)
    slot = Op('inter', Leaf('slot/right', 'half', 1., 0., slot_x + slot_w / 2), Leaf('slot/left', 'half', -1., 0., -(slot_x - slot_w / 2)),
              Leaf('slot/floor', 'half', 0., -1., lambda th: -(H / 2 - d(th))), Leaf('slot/cap', 'half', 0., 1., H / 2 + 1.0))
    boss = Leaf('boss/mantle', 'disk', -0.6, -H / 2, boss_r)
    return Op('union', Op('diff', plate, slot), boss)

def winning_margin():
    res = {}
    n = 601; xs = torch.linspace(-1.6, 1.6, n); X, Y = torch.meshgrid(xs, xs, indexing='xy')
    T = bracket()
    F, phi, m = margins(T, X, Y, None)
    # boundary samples: |F| small; each should have exactly one leaf with m >= 0 and phi = F there
    hgrid = float(xs[1] - xs[0]); band = F.abs() < 0.51 * hgrid
    pos = torch.stack([(m[k] >= 0) & band for k in m]).sum(0)
    owner = torch.stack([m[k] for k in m]).argmax(0)
    names = list(m)
    agree = sum(int(((phi[names[i]].abs() - F.abs()).abs()[band & (owner == i)] < 1e-9).all()) for i in range(len(names)) if (band & (owner == i)).any())
    res['leaves'] = names
    res['band_points'] = int(band.sum())
    res['band_points_one_positive'] = int((pos[band] == 1).sum())
    res['band_points_two_positive'] = int((pos[band] == 2).sum())
    res['leaves_seen_on_surface'] = sorted({names[i] for i in owner[band].unique().tolist()})
    res['owner_phi_equals_F'] = f'{agree} of {len({int(i) for i in owner[band].unique()})} leaves'
    # corners (edges in 3D) by Gauss-Newton on (phi_v, m_v - m_w) = 0, from perturbed starts
    W, H = 2.4, 1.2; sx, sw, dep, br = 0.3, 0.4, 0.5, 0.35
    exact = {('plate/top', 'slot/left'): (sx - sw / 2, H / 2), ('slot/left', 'slot/floor'): (sx - sw / 2, H / 2 - dep),
             ('slot/floor', 'slot/right'): (sx + sw / 2, H / 2 - dep), ('slot/right', 'plate/top'): (sx + sw / 2, H / 2),
             ('plate/top', 'plate/right'): (W / 2, H / 2), ('plate/bottom', 'boss/mantle'): (-0.6 + br, -H / 2)}
    rng = np.random.default_rng(1); errs = []; iters = []
    for (v, w), (ex, ey) in exact.items():
        p = torch.tensor([ex + rng.uniform(-0.04, 0.04), ey + rng.uniform(-0.04, 0.04)], requires_grad=True)
        for it in range(30):
            Fp, ph, mm = margins(T, p[0:1], p[1:2], None)
            r = torch.stack((ph[v][0], mm[v][0] - mm[w][0]))
            if r.abs().max() < 1e-14: break
            Jm = torch.stack([torch.autograd.grad(r[i], p, retain_graph=True)[0] for i in range(2)])
            step = torch.linalg.lstsq(Jm, -r.detach().unsqueeze(1)).solution.squeeze(1)   # minimum-norm step
            p = (p.detach() + step).requires_grad_(True)
        errs.append(float(math.hypot(float(p[0]) - ex, float(p[1]) - ey))); iters.append(it)
    res['corner_max_err'] = max(errs); res['corner_iterations'] = iters

    # exposure M of the slot floor as the slot deepens through the plate (theta = depth); M = max over points on the
    # leaf's zero set of its margin. Gradient dM/dtheta by autograd against central differences.
    def M_floor(depth_t):
        T2 = bracket(depth=lambda th: th)
        xx = torch.linspace(-1.6, 1.6, 6401); yy = (H / 2 - depth_t) * torch.ones_like(xx)
        F2, ph2, m2 = margins(T2, xx, yy, depth_t)
        return m2['slot/floor'].max(), F2, xx
    curve = []
    for dv in np.linspace(0.05, 1.55, 61) + 0.0125:
        th = torch.tensor(float(dv), requires_grad=True)
        M, F2, xx = M_floor(th)
        g = torch.autograd.grad(M, th)[0]
        e = 1e-5
        fd = (float(M_floor(torch.tensor(dv + e))[0]) - float(M_floor(torch.tensor(dv - e))[0])) / (2 * e)
        # discrete count: points of a fine boundary band labelled 'slot/floor'
        T3 = bracket(depth=float(dv))
        F3, ph3, m3 = margins(T3, X, Y, None)
        cnt = int(((F3.abs() < 0.51 * hgrid) & (m3['slot/floor'] >= 0)).sum())
        curve.append({'depth': float(dv), 'M': float(M), 'dM_autograd': float(g), 'dM_fd': fd, 'labelled_points': cnt})
    res['exposure_curve'] = curve
    res['exposure_grad_max_diff'] = max(abs(c['dM_autograd'] - c['dM_fd']) for c in curve)
    # at the kinks of M (depth = slot half-width 0.2, and depth = H - 0.2 = 1.0) autograd returns one one-sided slope
    kinks = []
    for dv in (0.2, 1.0):
        th = torch.tensor(dv, requires_grad=True); M, _, _ = M_floor(th); g = float(torch.autograd.grad(M, th)[0]); e = 1e-6
        left = (float(M_floor(torch.tensor(dv))[0]) - float(M_floor(torch.tensor(dv - e))[0])) / e
        right = (float(M_floor(torch.tensor(dv + e))[0]) - float(M_floor(torch.tensor(dv))[0])) / e
        kinks.append({'depth': dv, 'autograd': g, 'left_slope': left, 'right_slope': right})
    res['exposure_kinks'] = kinks

    # leaf names against a B-rep-style face list when one of five slots closes
    def plate5(widths):
        W5, H5 = 3.0, 1.0
        plate = Op('inter', Leaf('plate/right', 'half', 1., 0., W5 / 2), Leaf('plate/left', 'half', -1., 0., W5 / 2),
                   Leaf('plate/top', 'half', 0., 1., H5 / 2), Leaf('plate/bottom', 'half', 0., -1., H5 / 2))
        node = plate
        for i, w in enumerate(widths):
            cx = -1.0 + 0.5 * i
            sl = Op('inter', Leaf(f'ch{i+1}/right', 'half', 1., 0., cx + w / 2), Leaf(f'ch{i+1}/left', 'half', -1., 0., -(cx - w / 2)),
                    Leaf(f'ch{i+1}/start', 'half', 0., -1., -(H5 / 2 - 0.6)), Leaf(f'ch{i+1}/cap', 'half', 0., 1., H5 / 2 + 1))
            node = Op('diff', node, sl)
        return node
    def faces(widths):
        T5 = plate5(widths); segs = []
        _, ph, mm = margins(T5, torch.zeros(1), torch.zeros(1), None)
        for name in mm:
            leaf = name
            # sample the leaf's zero set: lines for halfplanes
            tt = torch.linspace(-2, 2, 40001)
            if name.endswith(('left', 'right')) or name in ('plate/right', 'plate/left'):
                # vertical lines x = const: find const from the field at origin
                c0 = -float(ph[name][0]) if name.endswith('right') else float(ph[name][0])
                xx, yy = torch.full_like(tt, c0), tt
            else:
                c0 = -float(ph[name][0]) if name.endswith(('top', 'cap')) else float(ph[name][0])
                xx, yy = tt, torch.full_like(tt, c0)
            F5, _, m5 = margins(T5, xx, yy, None)
            on = (m5[name] >= -1e-12) & (F5.abs() < 1e-9)
            o = on.numpy().astype(int); starts = np.flatnonzero(np.diff(np.r_[0, o]) == 1); ends = np.flatnonzero(np.diff(np.r_[o, 0]) == -1)
            for s, e in zip(starts, ends):
                if e - s < 2: continue
                segs.append((name, float(xx[(s + e) // 2]), float(yy[(s + e) // 2])))
        # B-rep-style list: faces in the order of a boundary walk, approximated by angle around the plate centre
        segs.sort(key=lambda s: math.atan2(s[2], s[1]))
        return segs
    before = faces([0.2] * 5); after = faces([0.2, 0.2, -0.02, 0.2, 0.2]); crack = faces([0.2, 0.2, 0.0, 0.2, 0.2])
    same_index_diff = sum(1 for i in range(min(len(before), len(after))) if (before[i][0], round(before[i][1], 3), round(before[i][2], 3)) != (after[i][0], round(after[i][1], 3), round(after[i][2], 3)))
    res['five_slots'] = {'faces_before': len(before), 'faces_after': len(after),
                         'list_indices_now_pointing_elsewhere': same_index_diff,
                         'leaf_labels_before': len({s[0] for s in before}), 'leaf_labels_after': len({s[0] for s in after}),
                         'labels_lost': sorted({s[0] for s in before} - {s[0] for s in after}),
                         'labels_new': sorted({s[0] for s in after} - {s[0] for s in before}),
                         'surviving_segments_same_label': sum(1 for s in after if any(b[0] == s[0] and abs(b[1] - s[1]) < 1e-3 and abs(b[2] - s[2]) < 1e-3 for b in before)),
                         'plate_top_pieces_before': sum(1 for s in before if s[0] == 'plate/top'),
                         'plate_top_pieces_after': sum(1 for s in after if s[0] == 'plate/top'),
                         'zero_width_faces': len(crack), 'zero_width_labels': sorted({s[0] for s in crack} - {s[0] for s in after})}
    OUT['margin'] = res

# ---------------------------------------------------------------- 7. interference metric
def interference():
    n = 1201; xs = np.linspace(-3, 3, n); X, Y = np.meshgrid(xs, xs); h = xs[1] - xs[0]; s = 4 * h
    def V(FA, FB, tanh=True):
        a, b = np.maximum(-FA, 0), np.maximum(-FB, 0); den = a + b
        with np.errstate(invalid='ignore', divide='ignore'):
            q = np.where(den > 0, a * b / (s * np.tanh(den / s)) if tanh else a * b / np.where(den > 0, den, 1), 0)
        return q.sum() * h * h
    def D(FA, FB): return max(-np.maximum(FA, FB).min(), 0)
    rows = []
    for dist in [2.3, 2.1, 2.02, 2.005, 1.99, 1.95, 1.9, 1.8, 1.6, 1.2]:
        def Q(dd):
            FA = np.hypot(X + dd / 2, Y) - 1; FB = np.hypot(X - dd / 2, Y) - 1
            return V(FA, FB), D(FA, FB)
        e = 2 * h
        Vp, Dp = Q(dist + e); Vm, Dm = Q(dist - e); V0, D0 = Q(dist)
        area = 0 if dist >= 2 else 2 * math.acos(dist / 2) - dist / 2 * math.sqrt(4 - dist ** 2)
        rows.append({'d': dist, 'V': V0, 'D': D0, 'dV_dd': (Vp - Vm) / (2 * e), 'dD_dd': (Dp - Dm) / (2 * e),
                     's3_dD_dd': s ** 3 * (Dp - Dm) / (2 * e), 'lens_area': area,
                     'dArea_dd': 0 if dist >= 2 else -math.sqrt(4 - dist ** 2)})
    # thin wall B (thickness t, length 0.8) inside disk A of radius 1, moved sideways by x
    t = 0.06
    def thin(x, tanh=True):
        FA = np.hypot(X, Y) - 1; FB = sd_box(X, Y, x, 0, t / 2, 0.4)
        return V(FA, FB, tanh)
    tw = []
    for x in (0.0, 0.2, 0.4, 0.6):
        e = 2 * h
        tw.append({'x': x, 'dV_dx_tanh': (thin(x + e) - thin(x - e)) / (2 * e), 'dV_dx_no_tanh': (thin(x + e, False) - thin(x - e, False)) / (2 * e),
                   'overlap_area_constant': True})
    # the paper's setting: V integrated at the octree's final cell width s (resolution 32 over the domain), so overlap
    # thinner than a cell is missed by V and only D, weighted by s^3, gives a gradient
    sc = 6.0 / 32; cc = -3 + sc * (np.arange(32) + 0.5); XC, YC = np.meshgrid(cc, cc)
    def Vc(dd):
        FA = np.hypot(XC + dd / 2, YC) - 1; FB = np.hypot(XC - dd / 2, YC) - 1
        a, b = np.maximum(-FA, 0), np.maximum(-FB, 0); den = a + b
        with np.errstate(invalid='ignore', divide='ignore'):
            q = np.where(den > 0, a * b / (sc * np.tanh(den / sc)), 0)
        return q.sum() * sc * sc
    coarse = []
    for dist in [1.999, 1.99, 1.95, 1.9, 1.8, 1.6, 1.2]:
        e = 1e-4
        dV = (Vc(dist + e) - Vc(dist - e)) / (2 * e)
        coarse.append({'d': dist, 'V': Vc(dist), 'dV_dd': dV, 's3_dD_dd': -0.5 * sc ** 3, 'dQ_dd': dV - 0.5 * sc ** 3})
    OUT['interference'] = {'grid': n, 'cell': h, 's': s, 'disks': rows, 'thin_wall': tw, 'wall_thickness': t,
                           'coarse_s': sc, 'coarse': coarse}

if __name__ == '__main__':
    t0 = time.time(); OUT['started'] = time.strftime('%Y-%m-%d %H:%M'); OUT['torch'] = torch.__version__; OUT['numpy'] = np.__version__
    for f in (splines, diffgeo, robustness, topology, pseudo_sdf, winning_margin, interference):
        t1 = time.time(); f(); OUT.setdefault('seconds', {})[f.__name__] = round(time.time() - t1, 2); print(f.__name__, OUT['seconds'][f.__name__], 's', flush=True)
    OUT['total_seconds'] = round(time.time() - t0, 1)
    json.dump(OUT, open(f'{HERE}/demo94_out.json', 'w'), indent=1)
    print('total', OUT['total_seconds'])
