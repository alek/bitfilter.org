# Experiments for article 1.11 (multiphysics simulation), in NumPy.
#   A. Partitioned fluid-structure coupling and the added-mass effect. An elastic wall (N nodes, mass, stiffness, tension)
#      bounds a 1D incompressible flow; the fluid's pressure responds to wall acceleration through an added-mass matrix.
#      Each implicit time step is solved by Dirichlet-Neumann iteration with four strategies (plain, fixed relaxation,
#      Aitken, IQN-ILS), against a monolithic solve, for fluid/solid density ratios from 0.01 to 100.
#   B. Operator splitting: a reaction-diffusion problem (heat with an Arrhenius-like source) advanced by Lie and Strang
#      splitting; error against a fine reference as the time step shrinks.
#   C. A learned surrogate: a one-step linear-quadratic model fitted by least squares to snapshots of B, rolled out
#      autoregressively; error growth over the rollout.
# Writes scripts/mp_data.json. Takes under a minute.
import json, os, time
import numpy as np
np.seterr(all='ignore')  # Accelerate's BLAS raises spurious floating-point flags on this machine; results are checked below
HERE = os.path.dirname(os.path.abspath(__file__))
t0 = time.time()

# ---------- A ----------
N = 60; L = 1.0; dx = L / (N + 1)
lap = (np.diag(-2 * np.ones(N)) + np.diag(np.ones(N - 1), 1) + np.diag(np.ones(N - 1), -1)) / dx ** 2  # Dirichlet ends
def setup(ratio):
    rho_s_h = 1.0; k = 50.0; T = 1.0
    Ma = ratio * np.linalg.inv(-lap) * 1.0  # added mass: fluid pressure = -Ma @ accel (SPD), scaled by density ratio
    Ms = rho_s_h * np.eye(N)
    Ks = k * np.eye(N) - T * lap
    return Ms, Ma, Ks
dt = 0.01; beta, gamma = 0.25, 0.5  # Newmark average acceleration
def forcing(t): xs = np.linspace(dx, L - dx, N); return 5.0 * np.sin(2 * np.pi * xs) * np.sin(8 * t)
def run(ratio, method, steps=60, tol=1e-8, maxit=200, omega=0.5):
    Ms, Ma, Ks = setup(ratio)
    w = np.zeros(N); v = np.zeros(N); acc = np.zeros(N)
    iters = []; diverged = False
    Seff = Ms + beta * dt ** 2 * Ks  # structure operator for the new acceleration
    Sinv = np.linalg.inv(Seff)
    for n in range(steps):
        t = (n + 1) * dt
        wpred = w + dt * v + dt ** 2 * (0.5 - beta) * acc
        rhs_s = forcing(t) - Ks @ wpred
        if method == 'monolithic':
            a_new = np.linalg.solve(Seff + Ma, rhs_s); iters.append(1)
        else:
            a = acc.copy(); Vs, Ws = [], []; r_old = None; om = omega
            for k in range(1, maxit + 1):
                p = -Ma @ a                      # fluid: pressure from interface acceleration
                a_tilde = Sinv @ (rhs_s + p)     # structure: acceleration from pressure
                r = a_tilde - a
                if np.linalg.norm(r) <= tol * max(1.0, np.linalg.norm(a_tilde)): a = a_tilde; break
                if not np.isfinite(np.linalg.norm(r)) or np.linalg.norm(r) > 1e12: diverged = True; break
                if method == 'plain': a = a_tilde
                elif method == 'relaxed': a = a + omega * r
                elif method == 'aitken':
                    if r_old is not None:
                        dr = r - r_old; om = -om * (r_old @ dr) / (dr @ dr)
                    a_prev = a; a = a + om * r; r_old = r
                elif method == 'iqn':
                    if k > 1:
                        Vs.append(r - r_prev); Ws.append(a_tilde - at_prev)
                        V = np.array(Vs).T; Wm = np.array(Ws).T
                        c = np.linalg.lstsq(V, -r, rcond=None)[0]
                        r_prev, at_prev = r, a_tilde
                        a = a_tilde + Wm @ c
                    else:
                        r_prev, at_prev = r, a_tilde
                        a = a + 0.01 * r  # small first step, as in IQN-ILS
            else:
                diverged = True
            if diverged: break
            a_new = a; iters.append(k)
        v = v + dt * ((1 - gamma) * acc + gamma * a_new)
        w = wpred + beta * dt ** 2 * a_new
        acc = a_new
    rho = float(np.max(np.abs(np.linalg.eigvals(np.linalg.solve(Seff, Ma)))))
    return {'ratio': ratio, 'method': method, 'mean_iters': float(np.mean(iters)) if iters and not diverged else None,
            'diverged': diverged, 'spectral_radius': rho, 'w_norm': float(np.linalg.norm(w))}
Ares = []
for ratio in [0.01, 0.1, 1, 3, 5, 8, 12, 20, 50, 100]:
    for m in ['monolithic', 'plain', 'relaxed', 'aitken', 'iqn']:
        Ares.append(run(ratio, m)); print(Ares[-1])
print('A done', round(time.time() - t0, 1))

# ---------- B ----------
M = 200; xs = np.linspace(0, 1, M + 2)[1:-1]; h = 1 / (M + 1)
Lap = (np.diag(-2 * np.ones(M)) + np.diag(np.ones(M - 1), 1) + np.diag(np.ones(M - 1), -1)) / h ** 2
D = 0.01; Tend = 1.0
u0 = 0.2 + 0.8 * np.exp(-((xs - 0.5) / 0.08) ** 2)
def react(u, tau):  # exact-ish: integrate du/dt = 5 u^2 (1-u) with RK4 substeps
    n = max(1, int(np.ceil(tau / 1e-3))); s = tau / n
    f = lambda u: 5.0 * u ** 2 * (1 - u)
    for _ in range(n):
        k1 = f(u); k2 = f(u + s / 2 * k1); k3 = f(u + s / 2 * k2); k4 = f(u + s * k3); u = u + s / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return u
def diffuse_op(tau):  # exact diffusion via matrix exponential (eigendecomposition of the symmetric Laplacian)
    lam, Q = np.linalg.eigh(D * Lap); return Q @ np.diag(np.exp(lam * tau)) @ Q.T
def split(dtt, kind):
    u = u0.copy(); n = int(round(Tend / dtt))
    if kind == 'lie':
        E = diffuse_op(dtt)
        for _ in range(n): u = E @ react(u, dtt)
    else:
        E = diffuse_op(dtt / 2)
        for _ in range(n): u = E @ react(E @ u, dtt)
    return u
ref = split(Tend / 4096, 'strang')
Bres = []
for k in [4, 8, 16, 32, 64, 128, 256]:
    dtt = Tend / k
    for kind in ['lie', 'strang']:
        err = float(np.max(np.abs(split(dtt, kind) - ref)))
        Bres.append({'dt': dtt, 'kind': kind, 'max_err': err}); print(Bres[-1])
print('B done', round(time.time() - t0, 1))

# ---------- C ----------
rng = np.random.default_rng(27)
dtc = 1 / 256; E = diffuse_op(dtc / 2)
step = lambda u: E @ react(E @ u, dtc)
# training data: 40 random initial bumps, 60 steps each
X, Y = [], []
for s in range(40):
    c = rng.uniform(0.2, 0.8); wdt = rng.uniform(0.04, 0.15); amp = rng.uniform(0.3, 0.9)
    u = 0.1 + amp * np.exp(-((xs - c) / wdt) ** 2)
    for _ in range(60):
        un = step(u); X.append(u); Y.append(un); u = un
X = np.array(X); Y = np.array(Y)
P = rng.standard_normal((M, 24)) / np.sqrt(M)  # 24 random projections: features = [z, z^2, 1] with z = P^T u
def feats(U):
    Z = U @ P; return np.hstack([Z, Z ** 2, np.ones((U.shape[0], 1))])
lamr = 1e-6
for noise in [0.0]:
    F = feats(X + noise * rng.standard_normal(X.shape))
    Wfit = np.linalg.solve(F.T @ F + lamr * np.eye(F.shape[1]), F.T @ (Y - X))  # learn the increment in a reduced basis lifted back
Cres = []
c = 0.45; u_true = 0.1 + 0.7 * np.exp(-((xs - c) / 0.1) ** 2); u_sur = u_true.copy()
one_step = float(np.max(np.abs((u_true + feats(u_true[None])[0] @ Wfit) - step(u_true))))
for n in range(1, 257):
    u_true = step(u_true); u_sur = u_sur + feats(u_sur[None])[0] @ Wfit
    if n in (1, 2, 4, 8, 16, 32, 64, 128, 256):
        err = float(np.max(np.abs(u_sur - u_true))); Cres.append({'steps': n, 'max_err': err if np.isfinite(err) else None}); print(Cres[-1])
json.dump({'A': Ares, 'B': Bres, 'C': {'rollout': Cres, 'one_step_err': one_step, 'train_pairs': int(X.shape[0])}, 'seconds': time.time() - t0},
          open(f'{HERE}/mp_data.json', 'w'), indent=1)
print('done', round(time.time() - t0, 1))
