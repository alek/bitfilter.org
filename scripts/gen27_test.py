# Part 15 of article 2.03, run from gen27.py via exec(): our experiments. Numbers from mp_data.json (mp27.py).
A = MD['A']; B = MD['B']; C = MD['C']
def it(r, m):
    x = next(q for q in A if q['ratio'] == r and q['method'] == m); return x
def itf(r, m):
    x = it(r, m); return 'diverged' if x['diverged'] else f"{x['mean_iters']:.1f}"
def rho(r): return it(r, 'plain')['spectral_radius']
def be(dt, k): return next(q['max_err'] for q in B if abs(q['dt'] - dt) < 1e-12 and q['kind'] == k)
RO = {q['steps']: q['max_err'] for q in C['rollout']}
RATIOS = [0.01, 1, 5, 8, 12, 20, 50, 100]

opener(15, 'Our experiments', 'OUR|TEST', 'Added mass, splitting and drift.')
essay('Three experiments', 'METHOD', [
 "First, the added-mass problem. We built a minimal fluid–structure model: an elastic wall of 60 nodes with mass, stiffness and tension, bounding an incompressible fluid whose pressure responds to the wall's acceleration through an added-mass operator, the inverse of a discrete Laplacian. We advanced it 60 implicit time steps under an oscillating load, solving each step by partitioned Dirichlet–Neumann iteration in four ways, plain, with fixed relaxation of 0.5, with Aitken's dynamic relaxation and with the IQN-ILS quasi-Newton method, and also monolithically, as the fluid-to-structure density ratio rose from 0.01 to 100.",
 "Second, splitting error. We coupled diffusion with a nonlinear reaction, a simple model of heat with an exothermic source, and advanced it with Lie and Strang splitting at time steps from a quarter to 1/256 of the simulated interval, measuring the error against a very fine reference.",
 "Third, a learned surrogate. We fitted a one-step model, linear and quadratic in 24 random projections of the state, to 2,400 pairs of consecutive states of that reaction–diffusion system from 40 different initial conditions, then ran it forward 256 steps from a new initial condition and measured how far it drifted from the true solution."],
 f"Script: mp27.py, in the article's source; all three experiments took under a second on a laptop. The models are deliberately small, chosen to show each effect cleanly.")
table('Iterations per time step', ['Density ratio', 'Error multiplier', 'Plain', 'Relaxed (0.5)', 'Aitken', 'IQN-ILS'], [
 [f"{r:g}", f"{rho(r):.2f}", itf(r, 'plain'), itf(r, 'relaxed'), itf(r, 'aitken'), itf(r, 'iqn')] for r in RATIOS],
 'Average partitioned iterations per implicit time step to a relative tolerance of 10⁻⁸. Error multiplier: the spectral radius of the plain iteration; above 1 it diverges. A monolithic solve needs one linear solve per step at every ratio.')
image('Coupling iterations', 'coupling', 480, 'Average iterations per time step (vertical, 0 to 30) against fluid-to-structure density ratio (horizontal, logarithmic, 0.01 to 100). Line with squares: plain iteration. Dashed line with rings: fixed relaxation of 0.5. Crosses at the top mark the ratios where those two first diverge. Line with dots: Aitken relaxation. Dashed line with dots: IQN-ILS. The last two stay near three to four iterations at every ratio.', 'threshold')
essay('Added mass, reproduced', 'COUPLING', [
 f"The plain Dirichlet–Neumann iteration behaved exactly as the theory predicts. Its error multiplier grew in proportion to the density ratio, and the iteration converged while it was below one, taking {itf(0.01, 'plain')} iterations per step at ratio 0.01 and {itf(8, 'plain')} at 8, and diverged as soon as it exceeded one, from ratio 12 upward, where the multiplier was {rho(12):.2f}.",
 f"Fixed relaxation trades speed for range: with a factor of 0.5 it took about {itf(0.01, 'relaxed')} iterations even when the coupling was weak, survived to ratio 20, and diverged at 50, where the multiplier of {rho(50):.1f} was beyond what a fixed factor can tame. Choosing the factor needs knowledge of the multiplier, which is the problem Renzi and Vergara's tuned α addresses.",
 f"Aitken relaxation and IQN-ILS needed {itf(0.01, 'aitken')} and {itf(0.01, 'iqn')} iterations at ratio 0.01 and {itf(100, 'aitken')} and {itf(100, 'iqn')} at ratio 100. By learning the interface's response as they iterate, both remove the dependence on the density ratio entirely. This is why quasi-Newton coupling is the default in preCICE and why, for strongly coupled schemes, the added-mass problem is largely tamed; the open problem is doing as well with one exchange per step."])
image('Splitting convergence', 'splitting', 480, 'Maximum error against a fine reference (vertical, logarithmic, 10⁻⁷ to 10⁻¹) against time step (horizontal, logarithmic, 1/256 to 1/4 of the interval). Line with dots: Lie splitting. Dashed line with dots: Strang splitting. Halving the step halves Lie\'s error and quarters Strang\'s.', 'threshold')
essay('First and second order', 'SPLITTING', [
 f"Lie splitting's error halved each time the step halved, from {be(0.25, 'lie'):.3f} at a quarter of the interval to {be(1/256, 'lie'):.1e} at 1/256: first-order accuracy. Strang splitting's error quartered, from {be(0.25, 'strang'):.4f} to {be(1/256, 'strang'):.1e}: second order. At the smallest step Strang was about {be(1/256, 'lie') / be(1/256, 'strang'):.0f} times more accurate for nearly the same cost.",
 "In a production code the splitting error is mixed with every other error and is rarely measured separately, which is how the E3SM study in Part 3 could find a coupling order that biased its aerosol physics. Measuring it requires exactly this kind of convergence test, run on the coupled system rather than on each component.",
 "Splitting order is a small choice with a large effect, and one of the cheapest improvements available to existing coupled codes."])
image('Surrogate drift', 'rollout', 480, 'Maximum error of the learned surrogate against the true solution (vertical, logarithmic, 10⁻⁴ to 1) against the number of steps it has been run forward (horizontal, logarithmic, 1 to 256). The one-step error is about 0.1% of the solution\'s range; after 256 steps the surrogate has drifted by more than half of it.', 'threshold')
essay('Accurate for one step', 'DRIFT', [
 f"Our surrogate was accurate for one step, a maximum error of {C['one_step_err']:.1e} on a solution of order one. Run forward, its error grew: {RO[8]:.1e} after 8 steps, {RO[64]:.1e} after 64, {RO[128]:.1e} after 128 and {RO[256]:.2f} after 256, at which point the prediction bore little resemblance to the truth.",
 "Nothing was wrong with the fit. Each step's small error moves the state slightly outside the distribution the model was trained on, where it is less accurate, and the errors compound. This is the autoregressive failure that PDE-Refiner, The Well and CFDBench document at much larger scale.",
 "One-step accuracy is the number most papers report and the least informative about long simulations. A fair test of a surrogate runs it as long as it will be used, against a solver of matched cost, which is the standard McGreivy and Hakim argue the field should adopt."])
