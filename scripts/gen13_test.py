# Part 9 of article 1.01, executed inside gen13.py (uses TAC, MOD and the helpers there).
tt = TAC['tactics']; dr = TAC['drift']; bc = TAC['bycat']
pct = lambda n, d=244: f'{100 * n / d:.0f}%'
opener(9, 'Our test', 'OUR|TEST', 'A standard benchmark on today\'s Lean, with and without AI, on a laptop.')
essay('What we did', 'METHOD', [
 'We wanted three things that papers rarely report together, on a machine anyone could own: whether a standard benchmark still works on current Lean, how much of it Lean\'s own automation solves with no AI at all, and what a small open prover adds. We used an Apple M4 laptop with 24 GB of memory, Lean 4.35.0 and the matching Mathlib release, and miniF2F, in the Lean 4 version published with DeepSeek-Prover-V1.5 in 2024: 488 problems, 244 of them the test set every paper reports on.',
 'First we compiled every statement with its proof replaced by <em>sorry</em>. Then we ran ten tactics, each alone, on each test problem, with Lean\'s default resource limit doubled. Finally we ran ' + a('DeepSeek-Prover-V2-7B', '2504.21801') + ', the small model from that paper, quantized to 8 bits and run with MLX, asking for four complete proofs per problem without its long-reasoning mode. Every proof was grafted onto our copy of the statement, so the model could not change the theorem, and anything containing sorry, native_decide, new axioms or option changes was rejected before Lean saw it.'])
table('Statements that no longer compile', ['Cause', 'Statements'], [
 ['Big-operator syntax ∑ x in s, removed from Mathlib', str(dr['bigop'])],
 ['… of which also needed a type annotation moved', str(dr['typed_binder'])],
 ['Complex.abs, removed from Mathlib', str(dr['complex_abs'])],
 ['<strong>Total, of 488</strong>', f'<strong>{dr["broken"]} ({100 * dr["broken"] / 488:.0f}%)</strong>']],
 f'Compiled with Lean 4.35.0 and Mathlib v4.35.0. {dr["test_broken"]} of the broken statements are in the test set. All were mechanical fixes, and after them every statement compiled. Any paper reporting miniF2F results on recent Lean has had to make the same repairs, and few say how.')
order = sorted(tt, key=lambda t: -tt[t]['n'])
image('Automation and a model', 'tactics', 300, f'Test problems solved, of 244 (dashed line). Gray: each tactic alone, from grind ({tt["grind"]["n"]}) down to positivity (0). Bright: any of the ten ({TAC["union"]}). Dotted: the 7B prover, first attempt on average ({MOD["pass1"]:.0f}) and four attempts ({MOD["passk"]}). Last: both together ({MOD["union_all"]}).', 'bayer4')
table('Built-in tactics, one at a time', ['Tactic', 'Solved', 'Only this one'], [[f'<em>{t}</em>', f'{tt[t]["n"]} ({pct(tt[t]["n"])})', str(TAC['unique'][t])] for t in order] + [['<strong>Any of the ten</strong>', f'<strong>{TAC["union"]} ({pct(TAC["union"])})</strong>', '']],
 'miniF2F test, 244 problems, each tactic alone with a limit of 400,000 heartbeats. “Only this one”: problems no other tactic solved. positivity proves only goals of the form 0 &lt; x or 0 ≤ x, which competition problems rarely are.')
table('Where they succeed', ['Source', 'Problems', 'Any tactic', '7B prover, 4 attempts'], [[c, str(bc[c]['n']), str(bc[c]['any']), str(MOD['bycat'][c])] for c in ('MATH', 'AMC and AIME', 'IMO', 'Other')],
 'MATH: problems from the MATH dataset, mostly computations. AMC and AIME: American competitions. IMO: olympiad problems, including some from the shortlist. Other: custom algebra, number theory and induction problems.')
table('A 7B prover on a laptop', ['Measure', 'Value'], [
 ['Solved, first attempt (average over four)', f'{MOD["pass1"]:.1f} ({100 * MOD["pass1"] / 244:.1f}%)'], ['Solved, any of four attempts', f'{MOD["passk"]} ({pct(MOD["passk"])})'],
 ['Solved by the model but no tactic', str(MOD['model_only'])], ['Solved by a tactic but not the model', str(MOD['tactic_only'])],
 ['Solved by either', f'{MOD["union_all"]} ({pct(MOD["union_all"])})'], ['Proofs rejected before checking', str(MOD['rejected'])],
 ['Mean proof length', f'{MOD["tok_mean"]:.0f} tokens'], ['Generation time, all 976 attempts', f'{MOD["gen_hours"]:.1f} hours']],
 'DeepSeek-Prover-V2-7B, 8-bit, non-chain-of-thought prompt, temperature 1.0, up to 768 tokens per proof. In the same mode its paper reports 55.5% on one attempt and 68.0% with 32, on the Lean version it was trained with, with proofs averaging 443 tokens.')
essay('What we saw', 'WHAT|WE|SAW', MOD['saw'])
