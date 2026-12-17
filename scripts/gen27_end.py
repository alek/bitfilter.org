# Part 16 and colophon of article 2.03, run from gen27.py via exec().
opener(16, 'Open problems', 'OPEN|PROBLEMS', 'Twelve problems for coupled simulation.')
lines('Numerics and systems', [
 ('1. Cheap stable coupling', 'Loosely coupled schemes at high added mass remain conditionally stable and need tuning.'),
 ('2. Multirate coupling', 'Methods for nonlinear partitions and black-box higher-order coupling are new.'),
 ('3. Splitting error in production', 'Rarely measured; it can bias physics, as in E3SM\'s aerosols.'),
 ('4. Conservative mapping', 'Accurate interpolation and conservation conflict across non-matching meshes.'),
 ('5. Concurrency and portability', 'Coupled frameworks run components in sequence and port to GPUs unevenly.'),
 ('6. Real-time inference', 'Exascale digital twins rely on linear, time-invariant physics; nonlinear coupled twins are open.')])
lines('Machine learning', [
 ('7. Fair comparisons', 'Accuracy- or cost-matched baselines against tuned solvers are still rare.'),
 ('8. Long rollouts', 'Autoregressive surrogates drift; stability at foundation-model scale is unsolved.'),
 ('9. Coupled surrogates', 'Few models are built for coupled physics, and only on small problems.'),
 ('10. Conservation', 'No general recipe for conserving energy and mass across learned interfaces.'),
 ('11. Data and benchmarks', 'Outside weather and car aerodynamics, open high-fidelity coupled data is scarce.'),
 ('12. Agents and trust', 'Simulation agents report execution, not correctness; foundation models resist interpretation.')])
essay('Assessment', 'ASSESSMENT', [
 "Classical multiphysics reached a milestone in 2024–25: exascale machines ran coupled problems at scales that were unthinkable a decade earlier, from a billion-parameter tsunami inversion to the full Earth system at kilometer resolution. The methods that made it possible, quasi-Newton coupling, matrix-free high-order solvers, portable libraries, are mature and open. The remaining problems are at the seams: between solvers, meshes, time scales and hardware.",
 "Machine learning arrived with genuine successes and inflated expectations. In weather, with abundant data and strong baselines, it changed operational practice. Elsewhere the evidence is thinner: most claims of beating numerics used weak baselines, surrogates drift over long runs, and coupled physics, the hard part, is barely addressed. The best results keep the solver and learn what it cannot resolve.",
 "The productive future is hybrid: numerical methods that guarantee structure and conservation, learned components where the physics is unresolved or the solver too slow, and evaluations that match accuracy and cost honestly. Coupling is where both traditions are tested hardest, and where they need each other most."])
shout('Closing', 'MULTI|PHYSICS')
lines('Glossary', [
 ('Partitioned / monolithic', 'Separate solvers that iterate / one solver for all the physics.'), ('Added mass', 'Fluid that must accelerate with a moving structure.'),
 ('Dirichlet–Neumann', 'Passing motion one way and force back the other between solvers.'), ('Quasi-Newton (IQN-ILS)', 'Accelerating coupling by learning the interface\'s response.'),
 ('Operator splitting', 'Advancing coupled processes one after another.'), ('Multirate', 'Different time steps for fast and slow processes.'),
 ('Matrix-free', 'Applying an operator without storing its matrix.'), ('Neural operator', 'A network that maps input functions to solution fields.'),
 ('Rollout', 'Running a one-step model forward repeatedly.'), ('Closure', 'A model of physics too small or fast to resolve.')])
lines('Reading list: numerics', [
 ('Coupling', a('Stable loosely coupled FSI', '2511.01035') + '. ' + a('Multirate QN waveform', '2502.03265') + '. ' + a('preCICE waveform', '2511.07616') + '. ' + a('MOOSE transfers', MOOSE_TRANSFERS)),
 ('Solvers and HPC', a('MFEM', '2402.15940') + '. ' + a('PETSc on GPUs', '2406.08646') + '. ' + a('Mixed precision survey', '2412.19322') + '. ' + a('Aurora', '2509.08207')),
 ('Prizes', a('Tsunami digital twin', '2504.16344') + '. ' + a('Earth system at 1.25 km', '2511.02021') + '. ' + a('Climate emulator', '2408.04440'))])
lines('Reading list: machine learning', [
 ('Critiques', a('Weak baselines', '10.1038/s42256-024-00897-5') + '. ' + a('PINNs against FEM', '2302.04107') + '. ' + a('PDE-Refiner', '2308.05732') + '. ' + a('Inside Walrus', '2606.11657')),
 ('Models', a('Poseidon', '2405.19101') + '. ' + a('The Well', '2412.00568') + '. ' + a('Transolver', '2402.02366') + '. ' + a('Coupled DeepONets', '2507.03660')),
 ('Weather', a('GenCast', '10.1038/s41586-024-08252-9') + '. ' + a('NeuralGCM', '10.1038/s41586-024-07744-y') + '. ' + a('Aurora', '2405.13063') + '. ' + a('ACE2', '2411.11268'))])
h.part = None
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 2.03, November 12, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written for this article from the papers, software documentation and laboratory pages linked throughout. arXiv identifiers were checked against arXiv and DOIs against Crossref; other pages were fetched directly. Laboratory and company claims are reported as claims.</dd>
    <dt>Data</dt><dd>Coupling, splitting and surrogate experiments run in NumPy (mp27.py, in the article's source).</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('2.03', 'November 12, 2026', 'Multiphysics simulation', 'Multiphysics simulation since 2024: partitioned and monolithic coupling, the added-mass problem, splitting and mapping, solvers, frameworks, exascale, Gordon Bell prizes, applications, neural operators, foundation models, reliability, hybrids, weather and agents, with our own experiments',
 'Article 2.03 of bitfilter: research since 2024 on multiphysics simulation, from fluid-structure coupling, solvers and exascale digital twins to neural operators, physics foundation models, AI weather forecasting and the critique of weak baselines.',
 'MULTI|PHYSICS', 'Two meshes, one coarse and one fine, meeting along a curved interface with arrows of exchange between them.', body)
os.makedirs(f'{ROOT}/issues/2/articles/03', exist_ok=True)
open(f'{ROOT}/issues/2/articles/03/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
