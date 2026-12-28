# References for article 7.08 (AI in the physical, Earth and engineering sciences), run from gen93.py via exec().
# arXiv identifiers checked against the arXiv API, DOIs against Crossref (titles compared), and every other URL fetched
# on December 28, 2026 by scripts/demo93_linkcheck.py. Scope: no biology, chemistry, medicine or neuroscience.
TITLE = 'Where AI can move the physical sciences: materials, fusion, particles, quantum matter, weather and climate, earthquakes and floods, the sky, simulation and chip design, what has been verified, what was overclaimed, and where the bottlenecks are'
SUBTITLE = 'A field guide for machine-learning engineers to the sciences of matter, energy, the Earth and the sky: how discovery works in each, where its binding constraint lies (data, simulation, experiment, validation or theory), what AI has demonstrably done, what did not survive scrutiny, why strong baselines and out-of-distribution tests decide most arguments, and how to choose a field; with a neural operator measured against a spectral solver and Kepler\'s law rediscovered, and mis-discovered, from the exoplanet catalog'
DESC = 'Article 7.08 of bitfilter: AI in the physical and Earth sciences for machine-learning engineers. How discovery works; DFT, GNoME and its critics, A-Lab, interatomic potentials and Matbench Discovery, LK-99; tokamak control and tearing modes; normalizing flows for lattice field theory; jet tagging, triggers, anomaly detection and simulation-based inference; neural quantum states and AlphaQubit; symbolic regression; GraphCast, GenCast, NeuralGCM, AIFS, WeatherBench 2, gray swans; PhaseNet, aftershock forecasting and its critique; flood forecasting; geospatial foundation models; exoplanets, lensing, gravitational waves with DINGO, Rubin; neural operators, PINNs and weak baselines; AlphaChip and its controversy; self-driving labs and AI-scientist agents; leakage and reproducibility; a decision framework.'

def AX(i): return f'https://arxiv.org/abs/{i}'
def DOI(d): return f'https://doi.org/{d}'

# bitfilter (checked against scripts/articles.json titles on December 28, 2026)
BF_TS = '/issues/0/articles/10/'        # 0.10 Foundation models for time series
BF_LEAN = '/issues/1/articles/01/'      # 1.01 Formal theorem proving in Lean
BF_ROBOT = '/issues/1/articles/10/'     # 1.10 Research challenges in robotics
BF_INFRA = '/issues/1/articles/12/'     # 1.12 Large-scale AI training and inference infrastructure
BF_MULTI = '/issues/2/articles/03/'     # 2.03 Multiphysics simulation
BF_CAUSAL = '/issues/3/articles/01/'    # 3.01 Causal inference in the age of AI
BF_LIMITS = '/issues/3/articles/07/'    # 3.07 Theoretical limits of large language models
BF_ACCEL = '/issues/5/articles/06/'     # 5.06 AI accelerators, quantitatively
BF_MATH = '/issues/5/articles/12/'      # 5.12 Human and AI proofs of the classic open problems
BF_JEPA = '/issues/6/articles/06/'      # 6.06 Models that do not generate
BF_AGENTS = '/issues/6/articles/09/'    # 6.09 Where long-running agents break
BF_COMPLEX = '/issues/7/articles/03/'   # 7.03 Computational complexity after the 2026 proofs
BF_STORE = '/issues/7/articles/05/'     # 7.05 Store less, compute the rest
BF_MATMUL = '/issues/7/articles/06/'    # 7.06 Matrix multiplication in 2026

# Part 1: discovery and its economics
BLOOM = DOI('10.1257/aer.20180338'); PARK = DOI('10.1038/s41586-022-05543-x'); FORTUNATO = DOI('10.1126/science.aao0185')
WANG23 = DOI('10.1038/s41586-023-06221-2'); KRENN = DOI('10.1038/s42254-022-00518-3'); MESSERI = DOI('10.1038/s41586-024-07146-0')
TSHITOYAN = DOI('10.1038/s41586-019-1335-8'); HAO = AX('2412.07727')
# Part 2: materials (inorganic, solid state)
KOHNSHAM = DOI('10.1103/PhysRev.140.A1133'); MP = DOI('10.1063/1.4812323'); BARTEL = DOI('10.1038/s41524-020-00362-y')
GNOME = DOI('10.1038/s41586-023-06735-9'); CHEETHAM = DOI('10.1021/acs.chemmater.4c00643'); ALAB = DOI('10.1038/s41586-023-06734-w')
LEEMAN = DOI('10.1103/PRXEnergy.3.011002'); MATBENCH = AX('2308.14920'); MACE = AX('2206.07697'); MACEMP = AX('2401.00096')
CHGNET = DOI('10.1038/s42256-023-00716-3'); M3GNET = DOI('10.1038/s43588-022-00349-3'); OMAT = AX('2410.12771')
MATTERGEN = DOI('10.1038/s41586-025-08628-5'); LEMAT = AX('2512.04562'); HALLUC = AX('2611.21489')
LK99 = AX('2307.12008'); LK99_NEWS = DOI('10.1038/d41586-023-02585-7')
TONER = AX('2412.17866'); MIT_STATEMENT = 'https://economics.mit.edu/news/assuring-accurate-research-record'
MACLEOD = DOI('10.1126/sciadv.aaz8867')
# Part 3: physics
DEGRAVE = DOI('10.1038/s41586-021-04301-9'); SEO24 = DOI('10.1038/s41586-024-07024-9'); KATES = DOI('10.1038/s41586-019-1116-4')
ALBERGO = AX('1904.12072'); PARTICLENET = AX('1902.08570'); HLS4ML = AX('1804.06913'); LHCO = AX('2101.08320')
RADOVIC = DOI('10.1038/s41586-018-0361-2'); SBI = DOI('10.1073/pnas.1912789117')
CARLEO = DOI('10.1126/science.aag2302'); ALPHAQUBIT = DOI('10.1038/s41586-024-08148-8')
AIFEYNMAN = DOI('10.1126/sciadv.aay2631'); PYSR = AX('2305.01582'); SRBENCH = AX('2107.14351')
# Part 4: weather and climate
GRAPHCAST = DOI('10.1126/science.adi2336'); GENCAST = DOI('10.1038/s41586-024-08252-9'); NEURALGCM = DOI('10.1038/s41586-024-07744-y')
PANGU = DOI('10.1038/s41586-023-06185-3'); FOURCAST = AX('2202.11214'); AURORA = DOI('10.1038/s41586-025-09005-y')
AIFS = AX('2406.01465'); WB2 = AX('2308.15560'); ERA5 = DOI('10.1002/qj.3803'); GRAYSWAN = AX('2410.14932')
ACE2 = AX('2411.11268'); EXTREMEPHYS = AX('2611.35005'); BOUALLEGUE = DOI('10.1175/BAMS-D-23-0162.1')
WB_SITE = 'https://sites.research.google/weatherbench/'
# Part 5: Earth and sky
PHASENET = DOI('10.1093/gji/ggy423'); EQT = DOI('10.1038/s41467-020-17591-w'); MOUSAVI = DOI('10.1146/annurev-earth-071822-100323')
DEVRIES = DOI('10.1038/s41586-018-0438-y'); MIGNAN = DOI('10.1038/s41586-019-1582-8')
NEARING = DOI('10.1038/s41586-024-07145-1'); KRATZERT = DOI('10.5194/hess-23-5089-2019')
PRITHVI = AX('2310.18660'); ALPHAEARTH = AX('2507.22291'); ROLF = AX('2402.01444'); PLOTON = DOI('10.1038/s41467-020-18321-y')
SHALLUE = DOI('10.3847/1538-3881/aa9e09'); HEZAVEH = DOI('10.1038/nature23463'); LSST = DOI('10.3847/1538-4357/ab042c')
CAMELS = DOI('10.3847/1538-4357/abf7ba'); DINGO = AX('2106.12594'); DINGO_BNS = DOI('10.1038/s41586-025-08593-z')
MPP = AX('2310.02994'); ASTROCLIP = AX('2310.03024')
EXOARCHIVE = 'https://exoplanetarchive.ipac.caltech.edu/'; PSCOMP = 'https://exoplanetarchive.ipac.caltech.edu/docs/pscp_about.html'
# Part 7: simulation and engineering
FNO = AX('2010.08895'); DEEPONET = DOI('10.1038/s42256-021-00302-5'); PINN = DOI('10.1016/j.jcp.2018.10.045')
KRISHNA = AX('2109.01050'); GRADPATH = AX('2001.04536'); MCGREIVY = DOI('10.1038/s42256-024-00897-5')
KOCHKOV = DOI('10.1073/pnas.2101784118'); PDEBENCH = AX('2210.07182'); THEWELL = AX('2412.00568')
ALPHACHIP = DOI('10.1038/s41586-021-03544-w'); ALPHACHIP_ADD = DOI('10.1038/s41586-024-08032-5'); CHENG = AX('2302.11014')
ROLNICK = DOI('10.1145/3485128')
# Part 8: automation, agents, reproducibility
AISCI = AX('2408.06292'); AISCI2 = AX('2504.08066'); BEEL = AX('2502.14297'); NOTBUILT = AX('2605.08956'); PITFALLS = AX('2509.08713')
ALPHAEVOLVE = AX('2506.13131'); SCIAGENT = AX('2410.05080'); SNOEK = AX('1206.2944'); FRAZIER = AX('1807.02811')
KAPOOR = DOI('10.1016/j.patter.2023.100804'); REFORMS = DOI('10.1126/sciadv.adk3452'); RANDSPLIT = AX('2612.02131')
