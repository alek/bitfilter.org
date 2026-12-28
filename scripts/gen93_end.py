# Settled and open, open problems, assessment, glossary, reading list and colophon of article 7.08, run from gen93.py.

table('Settled and open, December 2026', ['Question', 'State of evidence', 'Main sources'], [
 ['Do learned models forecast medium-range weather as well as physics models?', 'Yes, on standard scores; operational at ECMWF', a('GraphCast', GRAPHCAST) + ', ' + a('GenCast', GENCAST) + ', ' + a('AIFS', AIFS)],
 ['Do they forecast extremes absent from training?', 'No, in the one controlled test', a('Gray swans', GRAYSWAN)],
 ['Can RL control a real tokamak?', 'Yes, on TCV and DIII-D', a('Degrave et al.', DEGRAVE) + ', ' + a('Seo et al.', SEO24)],
 ['Did GNoME find millions of useful new materials?', 'Computed stable structures, yes; useful materials, disputed', a('GNoME', GNOME) + ', ' + a('Cheetham and Seshadri', CHEETHAM)],
 ['Can a lab discover materials autonomously?', 'Synthesis automated; phase identification disputed', a('A-Lab', ALAB) + ', ' + a('Leeman et al.', LEEMAN)],
 ['Do neural PDE solvers beat classical ones?', 'Rarely, against strong baselines', a('McGreivy and Hakim', MCGREIVY) + '; our demonstration'],
 ['Can deep learning forecast aftershocks better than physics?', 'Not better than a two-parameter model', a('Mignan and Broccardo', MIGNAN)],
 ['Has an AI agent made a confirmed physical-science discovery autonomously?', 'No uncontested case', a('Evaluations', BEEL) + ', ' + a('position paper', NOTBUILT)],
 ['Does AI raise discovery rates overall?', 'Unknown; the leading causal study was disowned', a('MIT statement', MIT_STATEMENT)]])

table('Open problems', ['Problem', 'Status, December 2026', 'Why it matters', 'What a resolution would change'], [
 ['Out-of-distribution extremes in learned weather models', 'Shown to fail for unseen intensities', 'The forecasts that matter most', 'Trust in learned ensembles for risk'],
 ['End-to-end learned data assimilation', 'Research systems', 'The expensive half of forecasting', 'Forecasts from observations alone'],
 ['Automated characterization of synthesized materials', 'Disputed in the A-Lab case', 'The step that decides what was made', 'Closed-loop materials discovery'],
 ['Experimental and negative data for materials', 'Scarce, unpublished', 'Models only learn DFT', 'Models of synthesizability'],
 ['Flow-based sampling for 4D lattice QCD', 'Hard scaling with volume', 'Supercomputer budgets', 'Cheaper first-principles hadron physics'],
 ['Real-time learned decoders', 'Too slow for superconducting cycles', 'Fault-tolerant quantum computing', 'Better logical error rates in hardware'],
 ['Simulator misspecification in neural inference', 'Diagnostics immature', 'Cosmology, particle physics', 'Trustworthy amortized inference'],
 ['Reproducible comparisons in engineering design', 'Contested (AlphaChip)', 'Claims of superhuman design', 'Settled baselines and benchmarks'],
 ['Evaluating AI scientists with physical feedback', 'Benchmarks are reproductions', 'Claims of autonomy', 'A meaningful test of discovery']])

essay('Assessment', 'ASSESSMENT', [
 "The physical sciences offer an AI engineer two kinds of opportunity, and the evidence of 2017 to 2026 separates them cleanly. The first is making expensive steps cheap: forecasting the weather, screening crystal stability, picking seismic arrivals, inferring gravitational-wave sources, decoding qubits, controlling plasmas. Here the record is strong, several systems are operational, and the pattern of success is consistent: a large curated archive, a trusted simulator or verifier, an agreed baseline, and a learned component placed where the physics can check it.",
 "The second is changing what fields discover. Here the record is thin and the overclaims are instructive: millions of “new materials” that were computed structures, an autonomous lab whose products were disputed, a corporate productivity study whose data were disowned, neural PDE solvers that won against weak baselines, an aftershock network matched by logistic regression, agents that misjudge novelty. None of these refutes the promise; each shows that the decisive evidence lies in the experimental and evaluative steps that machine learning has touched least.",
 "The practical advice follows. Pick a field with a verifier and an archive, or help build them. Compare against the best classical method, tuned by someone who knows it. Test out of distribution, because that is where discoveries are. And learn the experimental side, because characterization, instruments and data are where the binding constraints, and therefore the largest opportunities, now lie."])

shout('Closing', 'MEASURE|TWICE')

lines('Glossary', [
 ('DFT', 'Density functional theory: the standard approximate method for computing electronic ground-state energies of materials.'),
 ('Convex hull (of formation energies)', 'The lower envelope of formation energies across compositions; compounds on it are predicted thermodynamically stable.'),
 ('Interatomic potential', 'A function giving the energy and forces of any arrangement of atoms; machine-learned ones are trained on DFT.'),
 ('Tokamak', 'A torus-shaped magnetic-confinement fusion device.'),
 ('Disruption, tearing mode', 'A sudden loss of plasma confinement, and a magnetic instability that is its leading cause.'),
 ('Normalizing flow', 'An invertible neural network with a tractable probability density, used to sample or estimate densities.'),
 ('Trigger', 'The real-time system at a collider that decides which collisions to record.'),
 ('Simulation-based inference', 'Bayesian inference using a simulator in place of an explicit likelihood, often with neural estimators.'),
 ('Surface code, syndrome', 'The leading quantum error-correcting code, and the parity-check outcomes a decoder interprets.'),
 ('Reanalysis (ERA5)', 'A consistent historical reconstruction of the atmosphere produced by a fixed data-assimilation system.'),
 ('Data assimilation', 'Combining a model forecast with observations to estimate the current state.'),
 ('CRPS', 'Continuous ranked probability score: a proper score for probabilistic forecasts.'),
 ('Phase picking', 'Identifying the arrival times of seismic waves in a recording.'),
 ('Neural operator', 'A network that learns a map between function spaces, such as from initial condition to solution of a PDE.'),
 ('PINN', 'Physics-informed neural network: a network trained to satisfy a PDE through its residual.'),
 ('CFL condition', 'The stability limit on a time step relative to grid spacing and wave speed.'),
 ('Bayesian optimization', 'Sequential experiment selection with a probabilistic surrogate and an acquisition function.'),
 ('Leakage', 'Information from the test set reaching training, inflating measured performance.')])

lines('Reading list', [
 ('Discovery and its economics', a('Are ideas getting harder to find?', BLOOM) + '. ' + a('Less disruptive science', PARK) + '. ' + a('Scientific discovery in the age of AI', WANG23) + '. ' + a('On scientific understanding with AI', KRENN) + '. ' + a('Illusions of understanding', MESSERI) + '. ' + a('Leakage', KAPOOR) + '. ' + a('REFORMS', REFORMS) + '.'),
 ('Materials', a('Kohn–Sham', KOHNSHAM) + '. ' + a('Materials Project', MP) + '. ' + a('Bartel et al.', BARTEL) + '. ' + a('GNoME', GNOME) + '. ' + a('Cheetham and Seshadri', CHEETHAM) + '. ' + a('A-Lab', ALAB) + '. ' + a('Leeman et al.', LEEMAN) + '. ' + a('MACE-MP-0', MACEMP) + '. ' + a('Matbench Discovery', MATBENCH) + '. ' + a('Topology hallucination', HALLUC) + '. ' + a('MatterGen', MATTERGEN) + '.'),
 ('Physics', a('TCV control', DEGRAVE) + '. ' + a('Tearing avoidance', SEO24) + '. ' + a('Disruption prediction', KATES) + '. ' + a('Lattice flows', ALBERGO) + '. ' + a('ML at the LHC', RADOVIC) + '. ' + a('LHC Olympics', LHCO) + '. ' + a('Simulation-based inference', SBI) + '. ' + a('Neural quantum states', CARLEO) + '. ' + a('AlphaQubit', ALPHAQUBIT) + '. ' + a('AI Feynman', AIFEYNMAN) + '.'),
 ('Weather and climate', a('ERA5', ERA5) + '. ' + a('GraphCast', GRAPHCAST) + '. ' + a('GenCast', GENCAST) + '. ' + a('AIFS', AIFS) + '. ' + a('NeuralGCM', NEURALGCM) + '. ' + a('ACE2', ACE2) + '. ' + a('WeatherBench 2', WB2) + '. ' + a('Gray swans', GRAYSWAN) + '. ' + a('ExtremePhysBench', EXTREMEPHYS) + '.'),
 ('Earth and sky', a('Machine learning in seismology', MOUSAVI) + '. ' + a('One neuron versus deep learning', MIGNAN) + '. ' + a('Global flood prediction', NEARING) + '. ' + a('Spatial validation', PLOTON) + '. ' + a('Satellite data as a modality', ROLF) + '. ' + a('Kepler-90i', SHALLUE) + '. ' + a('DINGO-BNS', DINGO_BNS) + '. ' + a('CAMELS', CAMELS) + '.'),
 ('Simulation and engineering', a('FNO', FNO) + '. ' + a('PINNs', PINN) + '. ' + a('PINN failure modes', KRISHNA) + '. ' + a('Weak baselines', MCGREIVY) + '. ' + a('ML-accelerated CFD', KOCHKOV) + '. ' + a('The Well', THEWELL) + '. ' + a('AlphaChip', ALPHACHIP) + '. ' + a('Updated assessment of macro placement', CHENG) + '. ' + a('Tackling climate change with ML', ROLNICK) + '.'),
 ('Automation and agents', a('Bayesian optimization tutorial', FRAZIER) + '. ' + a('Self-driving thin-film lab', MACLEOD) + '. ' + a('The AI Scientist', AISCI) + '. ' + a('Evaluating the AI Scientist', BEEL) + '. ' + a('Hidden pitfalls', PITFALLS) + '. ' + a('Not built for discovery', NOTBUILT) + '. ' + a('ScienceAgentBench', SCIAGENT) + '.'),
 ('Related bitfilter articles', a('5.12 the 2026 proofs', BF_MATH) + '. ' + a('7.03 complexity', BF_COMPLEX) + '. ' + a('7.06 matrix multiplication', BF_MATMUL) + '. ' + a('2.03 multiphysics simulation', BF_MULTI) + '. ' + a('0.10 time-series foundation models', BF_TS) + '. ' + a('6.09 long-running agents', BF_AGENTS) + '. ' + a('1.10 robotics', BF_ROBOT) + '. ' + a('3.01 causal inference', BF_CAUSAL) + '. ' + a('6.06 models that do not generate', BF_JEPA) + '. ' + a('7.05 store less, compute the rest', BF_STORE) + '.')])

sec('Colophon', f'''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 7.08, December 28, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Scope</dt><dd>The physical, Earth and engineering sciences. Biology, chemistry, medicine and neuroscience are deliberately excluded and would need their own article.</dd>
    <dt>Demonstration</dt><dd>scripts/demo93.py and scripts/demo93_fv.py, run December 28, 2026, numbers in scripts/demo93_out.json. (A) Viscous Burgers' equation, ν = {FN['nu']}, periodic domain of length 2π, t from 0 to 1; random initial conditions as sums of Fourier modes with amplitudes decaying as 1/k; reference by an integrating-factor fourth-order Runge–Kutta pseudo-spectral solver with 2/3 dealiasing at 1,024 points and step 5×10<sup>−4</sup> (checked against 2,048 points: relative difference below 10<sup>−8</sup>); baselines are the same solver at coarser grids (first with fixed conservative steps, then with CFL-limited steps) and a MUSCL–Godunov finite-volume scheme with SSP-RK3; the Fourier neural operator ({FN['params']:,} parameters) was trained for {FN['epochs']} epochs with Adam and a cosine schedule on a relative-L2 loss, in PyTorch {D['torch']} on CPU. Timings are best-of-N on a shared machine with load average {D['load_start']:.0f} to {D['load_end']:.0f}; ratios are more reliable than absolute times. (B) NASA Exoplanet Archive, planetary systems composite parameters table, queried through its public TAP service on December 28, 2026; {KN:,} planets with positive period, semi-major axis, stellar mass, radius, temperature and distance; formulas searched as described in part 5, 40 random draws per sample type.</dd>
    <dt>Links</dt><dd>DOIs were checked against Crossref, arXiv identifiers against the arXiv API, and every other URL fetched on December 28, 2026 (scripts/demo93_linkcheck.py). Quantitative claims about papers were checked against their abstracts. Internal links were checked against the titles in scripts/articles.json.</dd>
    <dt>Sources</dt><dd>Paper results are the authors' own; vendor and laboratory systems (GraphCast, GenCast, AIFS, Aurora, GNoME, AlphaQubit, AlphaChip) are described as their developers reported them unless an independent evaluation is cited. A few facts are given from standard knowledge without a link: the LHC's 40 MHz bunch-crossing rate and trigger structure; the TCV controller's 19 coils; ECMWF's IFS resolution and ensemble size; the date (February 2025) on which ECMWF made the AIFS operational; the Rubin Observatory's start of operations in 2025 and its data rate; Kratzert and colleagues' later extension to ungauged basins; the criticism of data overlap in the aftershock study and of reproducibility in the AlphaChip paper before the UCSD assessment, and Nature's editor's note on it; the A-Lab team's response to its critics; Kepler's and Newton's history; and the details of the LK-99 replications.</dd>
    <dt>Not covered</dt><dd>Biology, chemistry and medicine; robotics in general (see 1.10); AI for mathematics in depth (see 5.12, 7.03, 7.06); and the economics of research funding.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('7.08', 'December 28, 2026', TITLE, SUBTITLE, DESC, 'AI FOR|THE PHYSICAL|SCIENCES', "Streamlines of a flow bending around five cylinders; across the middle a horizontal band is rendered in coarse gray blocks instead of lines, as if a cheaper model had been patched into the simulation.", body)
os.makedirs(f'{ROOT}/issues/7/articles/08', exist_ok=True)
open(f'{ROOT}/issues/7/articles/08/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
