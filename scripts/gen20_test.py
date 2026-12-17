# Part 14 of article 1.08, run from gen20.py via exec(): our experiments. Numbers from cs_data.json (cs20.py).
SAT = CD['sat']; BB = {b['states']: b for b in CD['bb']}
ns = sorted({r['n'] for r in SAT})
def row(n, a_): return next(r for r in SAT if r['n'] == n and abs(r['alpha'] - a_) < 1e-9)
peak = {n: max((r for r in SAT if r['n'] == n), key=lambda r: r['median_decisions']) for n in ns}
easy = {n: row(n, 3.0)['median_decisions'] for n in ns}
half = {}
for n in ns:
    rs = sorted((r for r in SAT if r['n'] == n), key=lambda r: r['alpha'])
    half[n] = next((r['alpha'] for r in rs if r['p_sat'] <= .5), None)

opener(14, 'Our test', 'OUR|TEST', 'Where hard instances live, and how fast BB grows.')
essay('Two experiments', 'EXPERIMENTS', [
 "NP-hardness is a worst-case statement: some instances of satisfiability are hard. Which ones? Random 3-SAT formulas with n variables and αn clauses have a sharp threshold near α ≈ 4.27: below it almost all are satisfiable, above it almost none. Since the early 1990s it has been known that the hardest random instances for complete solvers sit at the threshold. We reproduced it with a simple solver.",
 f"We generated random 3-SAT formulas with {', '.join(str(n) for n in ns[:-1])} and {ns[-1]} variables and clause ratios from 3 to 6, 30 to 60 formulas per point, and solved each with a basic DPLL solver: unit propagation and branching on the most frequent literal, without the clause learning of modern solvers. We counted branching decisions, a machine-independent measure of work, and recorded the share of satisfiable formulas.",
 "The second experiment is the Busy Beaver of Part 9. We enumerated every two-state and three-state, two-symbol Turing machine with a halt transition, after the standard normalization of the first transition, ran each from a blank tape, and recorded the longest running time among those that halt. BB(2) = 6 and BB(3) = 21 are known; the question is what it takes to see them."],
 "Script: cs20.py, in the article's source. Pure Python on a laptop; both experiments together took under a minute. The solver is deliberately simple; modern solvers are orders of magnitude faster but show the same peak.")
image('The threshold', 'satprob', 480, 'Share of random 3-SAT formulas that are satisfiable (vertical, 0 to 1) against the clause ratio α (horizontal, 3 to 6), one line per number of variables. The transition sharpens as n grows, around α ≈ 4.2 to 4.4; the dashed vertical line is the known asymptotic threshold, 4.267.', 'threshold')
table('Work at the threshold', ['Variables', 'α where half are satisfiable', 'Hardest α', 'Median decisions there', 'At α = 3'],
 [[str(n), f"{half[n]:.1f}" if half[n] else '—', f"{peak[n]['alpha']:.1f}", n0(peak[n]['median_decisions']), n0(easy[n])] for n in ns],
 'Median number of branching decisions of a simple DPLL solver. The figure in Part 7 shows the full curves.')
essay('Hardness has a location', 'THRESHOLD', [
 f"The pattern is as expected and strikingly clean. For {ns[-1]} variables, formulas at α = 3 needed a median of {easy[ns[-1]]} decisions; at the hardest ratio, α = {peak[ns[-1]]['alpha']:.1f}, they needed {n0(peak[ns[-1]]['median_decisions'])}, about {peak[ns[-1]]['median_decisions'] / easy[ns[-1]]:.0f} times as many. Far above the threshold work falls again, because contradictions are found quickly. The peak grows with n, while the easy regions grow slowly.",
 f"The peak sits just above the ratio at which half the formulas are satisfiable, and both move toward the asymptotic threshold of about 4.267 as n grows: the half-satisfiable point falls from {half[ns[0]]:.1f} at {ns[0]} variables to {half[ns[-1]]:.1f} at {ns[-1]}. Under-constrained formulas have many solutions and are easy to satisfy; over-constrained ones are easy to refute; at the threshold the solver must explore a large tree to decide either way.",
 "This is a small illustration of why P vs NP and average-case complexity are different questions. A proof that P ≠ NP would say some instances are hard. Which distributions of instances are hard on average, the question behind Impagliazzo's worlds and the existence of one-way functions, is a separate open problem, and random 3-SAT near the threshold is one of the best-studied candidates."])
b2, b3 = BB[2], BB[3]
table('Busy Beaver by brute force', ['States', 'Machines enumerated', 'Halted within cap', 'Still running at cap', 'Longest halting run'],
 [[str(k), n0(BB[k]['machines']), n0(BB[k]['halting']), n0(BB[k]['not_halted_by_cap']), str(BB[k]['max_steps'])] for k in (2, 3)],
 f"Step caps of {b2['cap']} and {b3['cap']}. The longest runs match the known values BB(2) = 6 and BB(3) = 21. Machines still running at the cap are not proved to run forever; deciding that is the hard part.")
image('Running times of three-state machines', 'bbhist', 480, 'How many three-state machines halt after each number of steps (horizontal, 1 to 21; vertical, number of machines on a logarithmic scale). Most halt within a few steps; the longest runs last 21 steps, BB(3). The many machines that never halt are not shown.', 'threshold')
essay('Where enumeration ends', 'ENUMERATION', [
 f"Brute force recovers BB(2) and BB(3) in seconds. Of {n0(b3['machines'])} three-state machines, {n0(b3['halting'])} halted within {b3['cap']} steps, the longest after exactly {b3['max_steps']}, and {n0(b3['not_halted_by_cap'])} were still running. For three states, Shen Lin and Tibor Radó proved in 1965 that the machines that do not halt early run forever. For five states, the bbchallenge collaboration had to decide 181,385,789 machines, most automatically and some by hand-written proofs, and the champion runs for 47,176,870 steps.",
 "The difficulty is not enumeration but proof. Every machine still running at the cap is a halting-problem instance, and the hard ones encode open mathematics. At six states some encode Collatz-type problems no one can solve, which is why BB(6) is out of reach and why the Busy Beaver function is uncomputable: at some size, its values would settle statements independent of the axioms of set theory.",
 "The two experiments bracket the subject of this article. At one end, a problem we can solve but not efficiently, whose hard cases we can locate but not eliminate. At the other, a problem we cannot solve at all, whose small cases yield to brute force and proof and whose large ones never will. Most of the open problems in between are about where, precisely, one regime turns into the other."])
