# Second pass for article 7.08's Burgers demonstration: stronger classical baselines, added to scripts/demo93_out.json.
# The first pass (demo93.py) used a pseudo-spectral solver with conservative time steps; this pass (1) reruns it with
# CFL-limited steps, and (2) adds a shock-capturing finite-volume scheme (MUSCL reconstruction with a minmod limiter,
# Godunov flux, central viscous term, SSP-RK3 time stepping), which is what a numerical analyst would use for a
# problem with steep fronts. Errors are measured against the same fine spectral reference, on the same 128-point grid.
import json, os, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); C = f'{HERE}/demo93_cache'
src = open(f'{HERE}/demo93.py').read().split('NG = 128')[0].replace("HERE = os.path.dirname(os.path.abspath(__file__))", f"HERE = {HERE!r}")
exec(src)
NG = 128; NREF, DTREF = 1024, 5e-4
z = np.load(f'{C}/burgers_ref.npz'); U0 = {k: z[k + '_0'] for k in ('test', 'ood')}; U1 = {k: z[k + '_1'] for k in ('test', 'ood')}

def cell_avg(u, N):
    """Cell averages on N cells of a periodic function given at NG points (spectral interpolation, then averaging)."""
    fine = resample(u, N * 8)
    return fine.reshape(u.shape[0], N, 8).mean(axis=2)

def fv(u0, N, cfl=0.4):
    dx = L / N; u = cell_avg(u0, N)
    def minmod(a, b): return np.where(a * b > 0, np.sign(a) * np.minimum(abs(a), abs(b)), 0.0)
    def rhs(u):
        du = minmod(u - np.roll(u, 1, 1), np.roll(u, -1, 1) - u)
        uL = u + 0.5 * du; uR = np.roll(u - 0.5 * du, -1, 1)          # states at the interface i+1/2
        fL, fR = 0.5 * uL ** 2, 0.5 * uR ** 2
        # exact Godunov flux for f(u) = u^2 / 2
        F = np.where(uL <= uR, np.where(uL > 0, fL, np.where(uR < 0, fR, 0.0)), np.maximum(fL, fR))
        visc = NU * (np.roll(u, -1, 1) - 2 * u + np.roll(u, 1, 1)) / dx ** 2
        return -(F - np.roll(F, 1, 1)) / dx + visc
    t = 0.0
    while t < T_END - 1e-12:
        umax = np.abs(u).max()
        dt = min(cfl * dx / max(umax, 1e-6), 0.25 * dx * dx / NU, T_END - t)
        u1 = u + dt * rhs(u); u2 = 0.75 * u + 0.25 * (u1 + dt * rhs(u1)); u = u / 3 + 2 / 3 * (u2 + dt * rhs(u2)); t += dt
    return u

def point_from_avg(u, N):
    """Map N cell averages back to point values on the NG grid (spectral interpolation of the averages)."""
    return resample(u, NG)

def timed(fn, reps=3):
    best, out = 1e9, None
    for _ in range(reps):
        t0 = time.perf_counter(); out = fn(); best = min(best, time.perf_counter() - t0)
    return best, out

O = json.load(open(f'{HERE}/demo93_out.json'))
spec_cfl, fvrows = [], []
for N in (32, 48, 64, 96, 128, 192, 256):
    row = {'N': N}; rowf = {'N': N}
    for name in ('test', 'ood'):
        umax = np.abs(U0[name]).max() * 1.2; dt = min(0.5 * (L / N) / umax, 0.02); dt = T_END / np.ceil(T_END / dt)
        s, u1 = timed(lambda: solve(U0[name], N, dt))
        u1 = resample(u1, NG) if N != NG else u1
        row[name] = rel(u1, U1[name]); row[name + '_us'] = s / U0[name].shape[0] * 1e6; row['dt'] = dt
        s, uf = timed(lambda: fv(U0[name], N))
        rowf[name] = rel(point_from_avg(uf, N), U1[name]); rowf[name + '_us'] = s / U0[name].shape[0] * 1e6
    spec_cfl.append(row); fvrows.append(rowf); print('spectral-cfl', row, '\nfv', rowf, flush=True)
O['burgers_spectral_cfl'] = spec_cfl; O['burgers_fv'] = fvrows
import re
log = open(f'{C}/run.log').read()
O['burgers_ref_s'] = {m.group(1): float(m.group(2)) for m in re.finditer(r'reference (\w+) ([\d.]+)s', log)}
sw = []
for r in O['burgers_fno']['sweep']:
    nm, amp = r['modes'], r['amp']
    u0f = ic_batch(100 + nm, 64, nm, amp, NREF); u1f = solve(u0f, NREF, DTREF)
    u0, u1 = resample(u0f, NG), resample(u1f, NG)
    r['fv64'] = rel(point_from_avg(fv(u0, 64), 64), u1); sw.append(r); print('sweep', r, flush=True)
O['burgers_fno']['sweep'] = sw
json.dump(O, open(f'{HERE}/demo93_out.json', 'w'), indent=1)
print('done')
