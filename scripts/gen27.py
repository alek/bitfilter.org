# Article 2.03: multiphysics simulation, research since 2024.
import json, sys, os, importlib
sys.path.insert(0, os.path.dirname(__file__))
import helpers11 as h
importlib.reload(h)
from helpers11 import essay, image, table, lines, quote, shout, opener, sec, head
ROOT = '/Users/alek/apps/bitfilter-zine'
MD = json.load(open(f'{ROOT}/scripts/mp_data.json'))

def a(text, ref):
    if ref.startswith('http'): url = ref
    elif ref.startswith('10.'): url = f'https://doi.org/{ref}'
    else: url = f'https://arxiv.org/abs/{ref}'
    return f'<a href="{url}">{text}</a>'
n0 = lambda x: f'{x:,}'
pc = lambda x: f'{100 * x:.0f}%'
PRECICE2 = '10.12688/openreseurope.14445.2'
PRECICE_LIT = 'https://precice.org/docs/fundamentals/literature-guide/'
MOOSE_TRANSFERS = '10.3389/fnuen.2025.1611173'
MOOSE4 = '10.1016/j.softx.2025.102264'
TOP500_NOV25 = 'https://top500.org/lists/top500/2025/11/'
GB25_RELEASE = 'https://www.eurekalert.org/news-releases/1107037'
SPARC_TWIN = 'https://www.ornl.gov/projects/ai-enabled-digital-twin-platform-for-commonwealth-fusion-systems-sparc-tokamak/'

essay('A note before we start', 'A NOTE', [
 "Almost nothing interesting in engineering or nature involves one kind of physics. Blood pushes on a heart wall that is also an electrical conductor; a reactor's neutrons heat the coolant whose temperature changes how neutrons move; a battery is chemistry, heat and mechanical stress at once; the climate is an atmosphere, an ocean, ice and living carbon, each with its own equations and time scales. Simulating them means solving equations that depend on each other, and the hard part is the coupling.",
 "Since 2024 the field has moved on two fronts. Classical numerics reached exascale: a tsunami digital twin inferred a billion parameters on all of El Capitan, and a coupled Earth-system model ran at 1.25 km. And machine learning arrived in force, with neural operators, physics foundation models and operational AI weather forecasts, followed by a sharp critique of how such work is evaluated.",
 "This article surveys both as of November 2026. We also ran three small experiments: on the added-mass instability that makes coupling fluids and structures hard, on the error of splitting coupled equations apart, and on how a learned surrogate's error grows as it is run forward."],
 "Sources checked against arXiv, Crossref and the original pages. Laboratory and company claims are reported as claims. Current to November 12, 2026.")

# Part 1
opener(1, 'The situation', 'THE|SITUA|TION', 'Several equations that need each other.')
lines('Since 2024', [
 ('Jun 2024', 'TORAX, a differentiable tokamak transport simulator in JAX, is released.'),
 ('Jul 2024', 'NeuralGCM, a hybrid physics–ML climate model, is published in Nature.'),
 ('Sep 2024', 'McGreivy and Hakim find 79% of ML-for-fluids papers compare against weak baselines.'),
 ('Nov 2024', 'The Well: 15 TB of physics simulations for machine learning.'),
 ('Dec 2024', 'GenCast beats ECMWF\'s ensemble on 97.2% of targets.'),
 ('Feb 2025', 'ECMWF makes its AI forecasting system operational.'),
 ('May 2025', 'Aurora, a foundation model for the Earth system, appears in Nature.'),
 ('Nov 2025', 'Gordon Bell Prizes: a tsunami digital twin on El Capitan; the full Earth system at 1.25 km.'),
 ('Nov 2025', 'Walrus, a 1.3B-parameter foundation model for continuum dynamics.')])
table('The board', ['Question', 'State in November 2026'], [
 ['Coupling fluids and structures', 'Quasi-Newton methods robust; cheap stable explicit schemes still conditional'],
 ['Exascale multiphysics', 'Achieved for several flagship problems'],
 ['GPU-ready frameworks', 'Libraries ported; coupled frameworks partly'],
 ['Neural operators', 'Fast on narrow tasks; long rollouts unstable'],
 ['Foundation models for physics', 'Transfer helps; one model for all physics unproven'],
 ['Fair comparisons', 'Most claims of beating numerics used weak baselines'],
 ['AI weather', 'Operational at ECMWF; the clear success'],
 ['AI for engineering', 'Vendor claims, new datasets, few independent tests']],
 'Sources in Parts 2 to 14.')
essay('Why coupling is hard', 'COUPLING', [
 "Each kind of physics brings its own equations, discretization, mesh and natural time step, often its own code written by a different community. Coupling them raises three questions. When should the codes exchange information, and how often? How should data be transferred between meshes that do not match, while conserving what must be conserved? And how should the combined system be solved when the parts affect each other strongly?",
 "There are two classic answers to the last question. A monolithic solver writes all the physics as one large system and solves it together: robust, but every combination needs a new solver. A partitioned approach keeps separate solvers and iterates between them: modular and reuses existing codes, but can converge slowly or not at all when the coupling is strong.",
 "Machine learning adds a third option, a learned model of the whole coupled response, and brings its own questions: accuracy outside the training data, conservation, stability over long runs. Much of the research since 2024 is about where each approach is trustworthy."])

# Part 2
opener(2, 'Coupling', 'PARTI|TIONED', 'When solvers talk to each other.')
essay('The added mass', 'ADDED MASS', [
 "The classic difficulty arises when a light structure meets a heavy fluid, a heart valve in blood, a membrane in water. To accelerate the structure, the solver must also accelerate the fluid next to it: the fluid acts as extra mass. A partitioned scheme that passes the structure's motion to the fluid and the fluid's pressure back to the structure, the Dirichlet–Neumann iteration, amplifies errors when this added mass is large compared with the structure's own, and diverges.",
 "The instability was analyzed by Causin, Gerbeau and Nobile in 2005 and has shaped the field since: blood and arterial walls have nearly equal densities, which puts cardiovascular simulation squarely in the unstable regime. Strongly coupled schemes iterate within each time step until the exchange converges; loosely coupled ones exchange once per step and are cheaper, but are the ones that blow up.",
 "Work continues on schemes that are cheap and stable. A November 2025 " + a('paper by Renzi and Vergara', '2511.01035') + " proposes a modified Dirichlet–Neumann scheme with a parameter α; the standard scheme diverged at a solid-to-fluid density ratio of 1.1, while the modified one converged with tuned α, at a nearly constant 58–66 iterations per step across density ratios from 1.1 to 0.005. Its loosely coupled variant is “conditionally stable in large added mass regimes, under a constraint on a parameter α.”"])
table('Stabilizing a loosely coupled scheme', ['Solid / fluid density', 'Best α', 'Iterations per step'], [
 ['1.100', '0.1500', '58'], ['0.500', '0.1450', '60'], ['0.100', '0.1350', '65'], ['0.010', '0.1345', '65'], ['0.005', '0.1335', '66']],
 'Renzi and Vergara (2025). The standard Dirichlet–Neumann scheme (α = 1) diverged in the same setting. Choosing α by minimum residual reduced the average to 22.2 iterations per step.')
essay('Learning the interface', 'QUASI-NEWTON', [
 "The robust fix for partitioned coupling is to accelerate the iteration by learning, as it goes, how the interface responds. Aitken relaxation adjusts a single damping factor; interface quasi-Newton methods such as IQN-ILS build a low-rank approximation of the interface Jacobian from previous iterations, turning a fixed-point iteration into something close to Newton's method. They are the default in the " + a('preCICE', PRECICE2) + " coupling library.",
 "Recent work extends them in time. Waveform iteration exchanges whole time histories between solvers rather than single values, letting each use its own time step. A 2025 " + a('IJNME paper', '2502.03265') + " combines quasi-Newton acceleration with adaptive, different time steps in each solver; on a standard fluid–structure test it converged in 6 iterations at a tight tolerance where the unaccelerated scheme “did not converge within 10 iterations”.",
 "A " + a('preCICE implementation', '2511.07616') + " of black-box waveform iteration, with minimal changes to its interface, reports that it “significantly reduces numerical errors -- often by orders of magnitude”, while naive synchronization at the smallest time scale “typically achieves only linear convergence in time.” Our experiment in Part 15 reproduces the basic contrast between these methods."])

# Part 3
opener(3, 'Between the solvers', 'SPLIT|AND MAP', 'Errors that live at the seams.')
essay('Splitting error', 'SPLITTING', [
 "The simplest coupling splits time: advance one process, then the next, each using the other's latest result. This operator splitting is how many large codes couple physics, and it introduces an error of its own, separate from each process's discretization error. Lie splitting, one after the other, is first-order accurate; Strang splitting, which brackets one process with half steps of the other, is second-order.",
 "The error is not academic. A 2024 " + a('Geoscientific Model Development paper', '10.5194/gmd-17-1409-2024') + " built a framework to isolate splitting error in the atmosphere model of the US Energy Exascale Earth System Model, E3SM, and confirmed “that the original EAMv1 scheme artificially strengthens the effect of dry removal processes”: the order in which aerosol emission, removal and mixing were applied biased the physics.",
 "Multirate methods let fast and slow processes take different time steps. A 2025 " + a('paper on multirate Runge–Kutta', '2504.03257') + " notes that existing methods assume fast and slow variables “can be linearly separated”, an assumption that “is not always valid” in realistic applications, and proposes methods for nonlinear partitions. " + a('Space-time finite elements', '2307.12455') + " take the monolithic route to the same goal."])
essay('Moving data between meshes', 'MAPPING', [
 "Coupled codes rarely share a mesh, so every exchange interpolates. Earth-system modelers have benchmarked this carefully: a " + a('2022 benchmark', '10.3390/mca27020031') + " compared the regridding libraries of climate couplers, and a " + a('December 2025 rerun with preCICE', '2512.10724') + " found that its radial-basis-function mapping “yields significantly lower errors”, by two orders of magnitude on most test fields, while noting that it “naturally lacks ESM-specific solutions” such as their definition of conservative remapping.",
 "Accuracy and conservation pull apart. The MOOSE framework's " + a('2025 account of its data transfers', MOOSE_TRANSFERS) + " for nuclear reactors conserves integral quantities such as power by rescaling after interpolation, which assumes a linear relation between field and quantity, so “only a single correction step is performed”. A temperature-dependent heat capacity breaks that assumption.",
 "The same paper describes heat-pipe microreactor models with 101 coupled child applications, and notes that coupling a CFD code's heat flux to MOOSE's temperature “sometimes requires very frequent data transfers”. In multiphysics, the seam between codes is often where accuracy and performance are lost."])

# Part 4
opener(4, 'Solvers', 'SOLVERS', 'Preconditioners, matrices that are never built, and precision.')
essay('Block preconditioners', 'PRECONDITIONING', [
 "Monolithic solves produce large linear systems whose blocks correspond to the different physics. Good preconditioners exploit that structure, and the goal is robustness: iteration counts that do not grow with mesh size, time step or material parameters. For poroelasticity, the coupling of fluid flow and solid deformation in rock and tissue, " + a('2024 work', '10.1007/s40324-023-00336-2') + " analyses block-diagonal and block-triangular preconditioners that are robust in Biot's model's parameters, and a " + a('2025 paper', '2506.21361') + " gives bounds independent “of mesh size, time step, and locking parameters” without computing a Schur complement.",
 "For magnetohydrodynamics, " + a('space-time block preconditioning', '2309.00768') + " solves many time steps at once, claiming to be the first such approach for incompressible resistive MHD, with overhead over sequential time stepping “primarily in the range of 2x-5x” and iteration counts that stay flat, a trade that pays only with enough parallel hardware.",
 "Physics-based preconditioning and Jacobian-free Newton–Krylov methods, which never form the full Jacobian, remain the workhorses of frameworks such as MOOSE and PETSc for strongly coupled nonlinear problems."])
essay('Matrix-free and high order', 'MATRIX-FREE', [
 "On GPUs, storing a sparse matrix wastes bandwidth. High-order methods instead apply the operator on the fly from element data, reading far less memory per useful operation. The " + a('MFEM library', '2402.15940') + " and libCEED, developed with the US Exascale Computing Project's co-design center for high-order methods, and the " + a('deal.II library', '10.1515/jnma-2024-0137') + " made this the standard approach for exascale finite elements.",
 "Results show both the potential and the gap. A " + a('matrix-free multigrid for high-order discontinuous Galerkin methods', '2405.18982') + " reached “up to 39% of the peak performance on Nvidia A100 GPUs”, high for an unstructured solver. A March 2026 " + a('MFEM study', '2603.09038') + " programmed FP64 tensor cores directly for finite elements, claiming “up to 2× performance gains and up to 83% energy efficiency gains” on GH200 and GB200, and 90% strong scaling across nearly 10,000 GPUs.",
 "That last result arrives as GPU makers cut FP64 throughput in their newest AI chips: scientific computing's best hardware path is narrowing just as its software learns to use it."])
essay('Mixed precision', 'PRECISION', [
 "AI hardware rewards low precision, and scientific codes are beginning to use it. A " + a('2024 survey', '2412.19322') + " finds mixed precision “can achieve performance improvements of 8x compared to double-precision in extreme compute-intensive workloads”, yet remains “largely untapped in most scientific applications.”",
 "The obstacles are specific. Coupled problems mix scales whose magnitudes differ by many orders, so low-precision formats underflow or overflow; iterative solvers can stall when residuals fall below the precision of their arithmetic; and conservation checks need high precision even when the bulk of the work does not.",
 "The successful uses keep high precision where it matters: refinement loops that compute residuals in FP64 and corrections in lower precision, and the 2024 climate-emulator Gordon Bell work, which varied precision inside one solver “to adapt to different correlation strengths”."])

# Part 5
opener(5, 'Software', 'FRAME|WORKS', 'The codes that hold the codes together.')
essay('Frameworks', 'MOOSE', [
 "Idaho National Laboratory's MOOSE framework, now at " + a('version 4.0', MOOSE4) + ", is one of the most widely used open frameworks for coupled nonlinear physics, built on PETSc and libMesh, with a MultiApp system that runs subordinate applications, such as a CFD code inside a fuel-performance model, and transfers data between them.",
 "Its 2025 transfers paper is candid about limits: “Executing several MultiApps concurrently is not currently possible but is a topic of interest”, and a global check for ill-posed transfers does not scale beyond ten processes.",
 "The pattern is general. Monolithic frameworks such as MOOSE, FEniCS, deal.II and MFEM, and coupling libraries such as preCICE, whose " + a('documentation', PRECICE_LIT) + " still points to its v2 paper while version 3 has made partition-of-unity RBF mapping the default, are where most multiphysics capability lives, and their GPU ports determine what can run at exascale."])
essay('Portable performance', 'PORTABILITY', [
 "The exascale machines use different GPUs: AMD on Frontier and El Capitan, Intel on Aurora, NVIDIA on JUPITER and Alps. Libraries had to run well on all of them. PETSc's " + a('2025 account', '2406.08646') + " of its GPU developments, on-device matrix assembly, asynchronous execution and new communication, ends on “the tension between portable performance and other goals of numerical libraries.”",
 "Kokkos, a C++ performance-portability layer, became the common answer for many codes; a " + a('2024 study of plasma physics codes', '2411.05009') + " found that “Kokkos provided performance portability to the broadest range of hardware architectures from different vendors.”",
 "Multiphysics codes have it hardest: each component may use a different portability layer, and their data must meet in the same memory. A coupled simulation runs at the speed of its least portable part."])

# Part 6
opener(6, 'Exascale', 'EXA|SCALE', 'What the new machines did.')
table('The exascale machines', ['System', 'Site', 'HPL, exaflops', 'GPUs'], [
 ['El Capitan', 'Lawrence Livermore', '1.809', 'AMD MI300A'], ['Frontier', 'Oak Ridge', '1.353', 'AMD MI250X'],
 ['Aurora', 'Argonne', '1.012', 'Intel Data Center GPU Max'], ['JUPITER Booster', 'Jülich', '1.000', 'NVIDIA GH200']],
 'TOP500, November 2025. JUPITER Booster was described as the first exascale system outside the United States.')
essay('The Exascale Computing Project', 'ECP', [
 "The US Exascale Computing Project set its applications a target: a 50-fold improvement in a figure of merit over the machines that preceded exascale, such as Titan and Sequoia. Argonne's " + a('2025 description of Aurora', '2509.08207') + " reports ratios including 84 times for ExaSMR, a coupled Monte Carlo neutronics and CFD model of small modular reactors, 89 for the EXAALT molecular-dynamics project and 277 for the ExaSky cosmology code.",
 "Not everything reached the target: Nekbone, a proxy for the spectral-element CFD at the heart of several coupled reactor and combustion codes, reached 22.2 on Aurora. Communication-heavy solvers scale worse than particle and Monte Carlo methods on GPU machines, and multiphysics codes are full of such solvers.",
 "The project's lasting output is a software ecosystem, libraries, frameworks and portability layers, maintained beyond its end. Michael Heroux's " + a('account', '2311.06995') + " of how it was delivered is a record of that effort, and of how much of exascale was software rather than hardware."])

# Part 7
opener(7, 'Gordon Bell', 'PRIZE|WINNERS', 'Two prizes, two coupled problems.')
essay('A tsunami digital twin', 'DIGITAL TWIN', [
 "The 2025 Gordon Bell Prize went to a " + a('digital twin for tsunami early warning', '2504.16344') + " in the Cascadia subduction zone, by Stefan Henneking, Omar Ghattas and colleagues. It couples acoustic and gravity waves in the ocean to infer the seafloor motion of an earthquake, a billion unknown parameters, from pressure sensors, and forecasts the tsunami with uncertainty.",
 "Done directly, the authors write, “Computing the posterior mean alone would require 50 years on a 512 GPU machine.” They split the work: an offline phase runs one adjoint wave simulation per sensor with MFEM on all 43,520 GPUs of El Capitan at 92% weak parallel efficiency; the " + a('release', GB25_RELEASE) + " calls it “the largest-to-date unstructured mesh finite element (FE) simulation with 55.5 trillion degrees of freedom”.",
 "The online phase, when an earthquake happens, then takes “0.2 seconds on a modest GPU system, a ten-billion-fold speedup.” The trick depends on the problem being linear and the same at all times, which the " + a('method paper', '2501.14911') + " exploits; extending it to nonlinear coupled physics is open."])
essay('The Earth at 1.25 km', 'EARTH SYSTEM', [
 "The 2025 Gordon Bell Prize for climate modeling went to " + a('a run of the full Earth system at 1.25 km', '2511.02021') + ": the ICON model's atmosphere, ocean, land and carbon cycle coupled through the YAC coupler every ten minutes, with 336 million atmospheric columns on 90 levels and 238 million ocean cells on 72.",
 "The run split physics across hardware: atmosphere and land on the Hopper GPUs of NVIDIA's superchips, ocean, sea ice and ocean biogeochemistry on their Grace CPUs. It reached 145.7 simulated days per day on 20,480 superchips of JUPITER, 91.8 on 8,192 of Switzerland's Alps.",
 "The paper is frank about limits: the benchmark runs covered three simulated hours, excluding initialization and output; a global solver in the ocean “can become a bottleneck”; and strong scaling at lower resolution flattens. A year of climate takes days of the world's largest machines, which keeps such runs short."])
table('Global kilometer-scale models', ['Model', 'Resolution and machine', 'Simulated days per day'], [
 ['ICON full Earth system', '1.25 km, 20,480 JUPITER superchips', '145.7'], ['ICON full Earth system', '1.25 km, 8,192 Alps superchips', '91.8'],
 ['ICON full Earth system', '1.25 km, 2,048 JUPITER superchips', '32.7'], ['SCREAM atmosphere', '3.25 km, Frontier', '458'], ['NICAM atmosphere', '3.5 km, Fugaku', 'about 365']],
 'From the 2025 climate Gordon Bell paper\'s comparison. Resolutions differ, and the SCREAM and NICAM rows are atmosphere only.')
essay('Emulating climate', 'EMULATOR', [
 "The 2024 climate prize went to a different idea: a " + a('statistical emulator', '2408.04440') + " that learns the space-time statistics of climate model output so that new realizations can be generated without rerunning the model, saving petabytes of storage. It reached 0.976 exaflops on Frontier, using mixed-precision linear algebra.",
 "Together the two climate prizes mark the field's two directions: brute-force coupled simulation at unprecedented resolution, and statistical or learned models that stand in for it. The 2025 general prize, a linear inverse problem solved by precomputation, sits between them.",
 "None of these are routine production. Each is a demonstration at a scale few institutions can reach, which is what Gordon Bell prizes are for, and what makes the question of cheaper approximations, including machine-learned ones, urgent."])

# Part 8
opener(8, 'Applications', 'APPLI|CATIONS', 'Reactors, plasmas, hearts and batteries.')
essay('Reactors', 'NUCLEAR', [
 "Nuclear reactors are the model multiphysics problem: neutron transport sets the heat source, heat changes material temperatures and coolant density, which change neutron cross-sections. Argonne's Cardinal couples the OpenMC Monte Carlo code with the GPU spectral-element CFD code NekRS inside MOOSE. A " + a('2025 study of the Molten Salt Fast Reactor', '2507.04129') + ", where the fuel itself circulates, couples neutronics, turbulent flow and the transport of delayed-neutron precursors.",
 "Its limits are specific: “the current limitations in OpenMC do not allow the modification of delayed neutron source locations”, so the moving fuel's effect on precursors cannot be fully fed back. A " + a('2026 follow-up', '2602.18626') + " replaces Monte Carlo with a reduced-order fission-matrix method for speed.",
 "The pattern, a high-fidelity coupled model to establish truth and a reduced model to make it usable, recurs across applications."])
essay('Fusion', 'PLASMA', [
 "Fusion devices couple plasma physics, electromagnetics, heat and materials over time scales from microseconds to the life of a wall. Google DeepMind and collaborators' " + a('TORAX', '2406.06718') + " (2024) solves the coupled transport equations for heat, particles and current in a tokamak in JAX, making the simulator differentiable for control and optimization; it was verified against an established code.",
 "Commonwealth Fusion Systems is leading an " + a('AI-enabled digital twin', SPARC_TWIN) + " of its SPARC tokamak with US national laboratories and companies; its stated aim is to “connect plasma behavior with lifetime performance models of plasma-facing components.” It is a project, with results still to come.",
 "Fusion is where differentiable simulation, reduced models and machine learning meet most directly, because control decisions must be made faster than full simulations can run."])
essay('Hearts', 'CARDIAC', [
 "The heart couples electrophysiology, muscle mechanics and blood flow. A Politecnico di Milano group's " + a('whole-heart model', '10.1016/j.jcp.2024.112885') + " (2024) drives four-chamber electromechanics into blood-flow simulation, and for left bundle branch block can “predict a delay and an increasing wall shear stress in the left ventricle”.",
 "Cardiovascular simulation sits in the hardest coupling regime: blood and tissue have nearly equal densities, so added-mass effects are strong, which is why the stabilized schemes of Part 2 are motivated by haemodynamics.",
 "Patient-specific models remain research tools; validation against patients, at scale, is the barrier between them and clinical use."])
essay('Batteries and laser melting', 'MANUFACTURING', [
 "A lithium-ion cell couples electrochemistry, heat and mechanical stress. A " + a('2024 high-order model', '2403.16928') + " of all four finds that “Considering the multiphysics becomes more important as the applied current is increased”: at the fast-charging rates manufacturers want, simplified models fail.",
 "Laser powder-bed fusion, the main metal 3D-printing process, couples a moving laser, melting, flow in the melt pool, evaporation and solidification. A 2025 " + a('finite-volume model', '2509.22666') + " covers keyholes, melt pools and pore formation in one framework, and " + a('GPU thermal models', '10.1016/j.cma.2024.116977') + " use multilevel meshes to follow millions of laser time steps.",
 "In both, the industrial question is speed: whether a simulation can run inside a design loop or a control loop. That is where machine learning entered."])

exec(open(f'{ROOT}/scripts/gen27b.py').read())
exec(open(f'{ROOT}/scripts/gen27_test.py').read())
exec(open(f'{ROOT}/scripts/gen27_end.py').read())
