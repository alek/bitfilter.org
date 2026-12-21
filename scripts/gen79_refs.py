# References for article 6.06 (alternative models: JEPA, Jev and what else to watch), run from gen79.py via exec().
# arXiv identifiers were checked against the arXiv API (scripts/demo79_abs.py), DOIs against Crossref
# (scripts/demo79_crossref.py), and every URL was fetched on December 21, 2026 (scripts/demo79_linkcheck.py).
TITLE = 'Models that do not generate: joint-embedding predictive architectures, typed judgment models and the other alternatives to next-token prediction'
SUBTITLE = 'What JEPA and Jev each refuse to produce, and what they get in exchange: energy-based models and LeCun\'s argument, the joint-embedding lineage and its collapse problem, I-JEPA, V-JEPA and V-JEPA 2, planning in latent space, the theory and critiques of latent prediction, JEPA for language, calibrated decisions over declared answer sets and the independent evidence on Jev, with energy-based transformers, world models, diffusion language models, recursive reasoners, associative memory, predictive coding, program synthesis and object-centric learning'
DESC = 'Article 6.06 of bitfilter: alternative model paradigms beyond autoregressive generation. Joint-Embedding Predictive Architecture (JEPA), energy-based models, LeCun A Path Towards Autonomous Machine Intelligence, I-JEPA, V-JEPA, V-JEPA 2, V-JEPA 2-AC, V-JEPA 2.1, MC-JEPA, A-JEPA, Point-JEPA, LLM-JEPA, VL-JEPA, LeJEPA, SIGReg, LeWorldModel, H-JEPA, DINO-WM, PLDM, BYOL, SimSiam, VICReg, Barlow Twins, DINOv2, MAE, representation collapse, implicit bias of latent prediction, AMI Labs; Jev, TypeSafe, System One models, typed decision models, calibration, proper scoring rules, reward models, verifiers, cross-encoders, LLM-as-judge, independent evaluations; energy-based transformers, DreamerV3, Genie, diffusion language models LLaDA Mercury, Titans, HRM, TRM, Byte Latent Transformer, Large Concept Models, Coconut, Kolmogorov-Arnold networks, liquid networks, Hopfield networks, predictive coding, active inference, DreamCoder, neurosymbolic AI, causal representation learning, slot attention.'

def AX(i): return f'https://arxiv.org/abs/{i}'
def DOI(d): return f'https://doi.org/{d}'
def WP(t): return 'https://en.wikipedia.org/wiki/' + t.replace(' ', '_')
def TS(p): return f'https://docs.typesafe.ai/{p}'

# bitfilter
BF_ALT = '/issues/0/articles/11/'; BF_DECISION = '/issues/1/articles/05/'; BF_LIMITS = '/issues/3/articles/07/'
BF_SELFDIST = '/issues/6/articles/01/'; BF_SMALL = '/issues/6/articles/02/'; BF_FORMAL = '/issues/6/articles/03/'
BF_HN = '/issues/6/articles/05/'; BF_ROBOTICS = '/issues/1/articles/10/'; BF_TS = '/issues/0/articles/10/'
BF_CAUSAL = '/issues/3/articles/01/'; BF_PL = '/issues/3/articles/09/'; BF_MECH = '/issues/0/articles/03/'
BF_MATH = '/issues/5/articles/12/'; BF_LEAN = '/issues/1/articles/01/'

# LeCun's program, energy-based models
PATH_AMI = 'https://openreview.net/forum?id=BZ5a1r-kVsf'
EBM_TUTORIAL = 'http://yann.lecun.com/exdb/publis/pdf/lecun-06.pdf'
LVEBM = AX('2306.02572'); SAI = AX('2602.23643')
HINTON_CD = DOI('10.1162/089976602760128018')
HOPFIELD82 = DOI('10.1073/pnas.79.8.2554')
BITTER = 'http://www.incompleteideas.net/IncIdeas/BitterLesson.html'
AMI_TC = 'https://techcrunch.com/2026/03/09/yann-lecuns-ami-labs-raises-1-03-billion-to-build-world-models/'
AMI_TC_WHO = 'https://www.techcrunch.com/2026/01/23/whos-behind-ami-labs-yann-lecuns-world-model-startup/'
AMI_SA = 'https://siliconangle.com/2026/03/10/yann-lecuns-new-startup-ami-labs-raises-1-03b-train-world-models/'

# joint-embedding lineage
SIMCLR = AX('2002.05709'); MOCO = AX('1911.05722'); BYOL = AX('2006.07733'); SIMSIAM = AX('2011.10566')
BARLOW = AX('2103.03230'); VICREG = AX('2105.04906'); DINO = AX('2104.14294'); DINOV2 = AX('2304.07193')
DINOV3 = AX('2508.10104'); MAE = AX('2111.06377'); DATA2VEC = AX('2202.03555'); DIMCOLLAPSE = AX('2110.09348')
TIAN_NOCONTRAST = AX('2102.06810'); COOKBOOK = AX('2304.12210'); SPECTRAL = AX('2205.11508')
RECON_UNINF = AX('2402.11337')

# JEPA family
IJEPA = AX('2301.08243'); VJEPA = AX('2404.08471'); VJEPA2 = AX('2506.09985'); VJEPA21 = AX('2603.14482')
MCJEPA = AX('2307.12698'); AJEPA = AX('2311.15830'); POINTJEPA = AX('2404.16432'); GRAPHJEPA = AX('2309.16014')
LLMJEPA = AX('2509.14252'); STP = AX('2602.22617'); VLJEPA = AX('2512.10942'); DLLMJEPA = AX('2606.00091')
JEPA_PARADOX = AX('2607.23531'); LEJEPA = AX('2511.08544'); LEWM = AX('2603.19312'); POLARREG = AX('2611.31216')
IMPOSSIBLE = AX('2612.26987'); JEPA_DENSITY = AX('2510.05949'); PLATONIC_JEPA = AX('2610.39302'); PLATONIC = AX('2405.07987')
LITTWIN = AX('2407.03475'); SLOWFEAT = AX('2211.10831'); RECON_CULPRIT = AX('2603.14131'); MASK_UNRECOV = AX('2609.32481')
MED_BIAS = AX('2610.13237'); TS_JEPA = AX('2609.31680'); EHR_JEPA = AX('2610.29528'); CJEPA = AX('2410.19560')
VJEPA_VAR = AX('2601.14354'); SIGREG_FE = AX('2607.13612')
DINOWM = AX('2411.04983'); PLDM = AX('2502.14819'); JEPAWMS = AX('2512.24497'); HWM = AX('2604.03208'); HJEPA = AX('2610.06805')
PLAN_LIMITS = AX('2609.39235'); STUCK = AX('2611.25415'); ROBOJEPA = AX('2610.10515')
INTPHYS = AX('2502.11831'); INTPHYS2 = AX('2506.09849'); PHYSICSIQ = AX('2501.09038'); SORA_VJEPA = AX('2407.10311')
CAUSAL_JEPA = AX('2602.11389'); SLOT_JEPA = AX('2610.28074')

# Jev and the judgment-model lineage
TS_LLMS = TS('llms.txt'); TS_SYSONE = TS('concepts/system-one'); TS_PRIMER = TS('introduction/machine-learning-primer')
TS_BUILD = TS('concepts/how-to-build-with-system-one'); TS_CONF = TS('confidence'); TS_PRIM = TS('primitives')
TS_MODELS = TS('models'); TS_JAG = TS('model-jaggedness'); TS_CHANGELOG = TS('changelog')
TS_CONSIST = TS('cookbooks/consistency_choice_cookbook'); TS_PARALLEL = TS('cookbooks/parallel_questions')
TS_MANIFESTO = 'https://typesafe.ai/manifesto'
GUO = AX('1706.04599'); KADAVATH = AX('2207.05221'); YIN_NLI = AX('1909.00161'); MONOBERT = AX('1901.04085')
INSTRUCTGPT = AX('2203.02155'); COBBE = AX('2110.14168'); LIGHTMAN = AX('2305.20050'); GENRM = AX('2408.15240')
MTBENCH = AX('2306.05685'); JUDGEBENCH = AX('2410.12784'); OUTLINES = AX('2307.09702'); KALAI = AX('2311.14648')
RLCR = AX('2507.16806'); BOOCH = AX('2010.06002'); CONSCIOUSNESS_PRIOR = AX('1709.08568')
GNEITING = DOI('10.1198/016214506000001437'); BRIER = DOI('10.1175/1520-0493(1950)078<0001:VOFEIT>2.0.CO;2')
KAHNEMAN03 = DOI('10.1257/000282803322655392'); EVANS_STANOVICH = DOI('10.1177/1745691612460685')
MELNIKOFF = DOI('10.1016/j.tics.2018.02.001')
JEV_BENCH37 = AX('2609.37647'); JEV_AUDIT = AX('2609.32160'); JEV_COHERENCE = AX('2609.33209'); JEV_JUDGES = AX('2611.00505')
JEV_ACL = AX('2611.20191'); JEV_POLSCI = AX('2610.06625'); JEV_PHISH = AX('2611.23683'); JEV_ADV = AX('2610.17820')
JEV_ARITH = AX('2609.39496'); JEV_MULTI = AX('2610.29217'); JEV_HEADS = AX('2611.15592'); JEV_NDM = AX('2610.25553')
JEV_RULES = AX('2611.39712'); JEV_LEVER = AX('2611.27016'); JEV_GENDER = AX('2610.39747'); JEV_LOCAL = AX('2612.22646')
JEV_RUBRIX = AX('2610.34875'); JEV_TOM = AX('2610.18610'); JEV_CULTURE = AX('2609.36399')

# what else to watch
EBT = AX('2507.02092'); DREAMERV3 = AX('2301.04104'); HA_WM = AX('1803.10122'); GENIE = AX('2402.15391'); COSMOS = AX('2501.03575')
GENIE3 = 'https://deepmind.google/discover/blog/genie-3-a-new-frontier-for-world-models/'
LLADA = AX('2502.09992'); MERCURY = AX('2506.17298'); DREAM7B = AX('2508.15487'); DIFF_DATA = AX('2507.15857'); BLOCKDIFF = AX('2503.09573')
MAMBA = AX('2312.00752'); TTT = AX('2407.04620'); TITANS = AX('2501.00663')
HRM = AX('2506.21734'); TRM = AX('2510.04871'); ARC_HRM = 'https://arcprize.org/blog/hrm-analysis'; ARC2 = AX('2505.11831'); CHOLLET = AX('1911.01547')
COCONUT = AX('2412.06769'); LCM = AX('2412.08821'); BLT = AX('2412.09871')
KAN = AX('2404.19756'); KAN_FAIR = AX('2407.16674'); LTC = AX('2006.04439'); CFC = AX('2106.13898'); LFM2 = AX('2511.23404')
HOPFIELD_ALL = AX('2008.02217'); DENSE_AM = AX('1606.01164'); ENERGY_TF = AX('2302.07253')
RAO_BALLARD = DOI('10.1038/4580'); PC_REVIEW = AX('2107.12979'); SONG_PC = DOI('10.1038/s41593-023-01514-1')
FRISTON = DOI('10.1038/nrn2787'); BRUINEBERG = DOI('10.1017/S0140525X21002351'); FF = AX('2212.13345')
DREAMCODER = AX('2006.08381'); ALPHAGEOMETRY = DOI('10.1038/s41586-023-06747-5'); NESY = AX('2012.05876')
CRL = AX('2102.11107'); LOCATELLO = AX('1811.12359'); SLOTATT = AX('2006.15055'); DINOSAUR = AX('2209.14860'); GLOM = AX('2102.12627')
