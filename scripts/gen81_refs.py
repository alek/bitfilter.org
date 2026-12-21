# References for article 6.08 (modular learning and model composition), run from gen81.py via exec().
# arXiv identifiers were checked against the arXiv API (scripts/demo81_abs.py), DOIs against Crossref
# (scripts/demo81_crossref.py), and every URL was fetched on December 21, 2026 (scripts/demo81_linkcheck.py).
TITLE = 'Modular learning and model composition: mixtures of experts, adapter libraries, weight-space merging, routers over models and the question of whether networks really come apart'
SUBTITLE = 'What it means for a network to have parts, and what the research of 2017–2026 shows about building, training, routing, merging and reusing them: conditional computation from adaptive mixtures of local experts to fine-grained sparse experts, the specialization myth, the serving bill, adapters and libraries of LoRAs, mode connectivity, task arithmetic, TIES and the limits of merging, cascades and routers over whole models, module networks and compositional generalization, emergent modularity, continual and decentralized training, and decision rules'
DESC = 'Article 6.08 of bitfilter: modular deep learning and model composition. Modularity, near-decomposability, systematicity, compositional generalization (SCAN, COGS, CFQ), mixture of experts (adaptive mixtures of local experts, hierarchical mixtures, sparsely-gated MoE, GShard, Switch Transformer, ST-MoE, expert choice routing, BASE and hash layers, DeepSeekMoE, fine-grained and shared experts, auxiliary-loss-free load balancing, Soft MoE, SMEAR, Lory, Mixture-of-Depths, PEER, MoEUT), sparse upcycling, Branch-Train-Merge, Branch-Train-MiX, DEMix, FlexOlmo, expert specialization, routing collapse, expert parallelism, MegaBlocks, adapters, LoRA, prefix tuning, AdapterFusion, MAD-X, LoraHub, Polytropon, Arrow, PHATGOOSE, MoLE, LoRA soups, Text-to-LoRA, S-LoRA, Punica, MoErging, linear mode connectivity, git re-basin, model soups, stochastic weight averaging, task arithmetic, task vectors, TIES-Merging, DARE, Fisher merging, RegMean, AdaMerging, evolutionary model merging, model merging scaling laws, FrugalGPT, RouteLLM, LLM routing, LLM-Blender, FuseLLM, CALM, model stitching, mixture-of-agents, neural module networks, recurrent independent mechanisms, routing networks, emergent modularity, clusterability, progressive networks, PackNet, DiPaCo, decentralized training.'

def AX(i): return f'https://arxiv.org/abs/{i}'
def DOI(d): return f'https://doi.org/{d}'
def WP(t): return 'https://en.wikipedia.org/wiki/' + t.replace(' ', '_')

# bitfilter
BF_MECH = '/issues/0/articles/03/'; BF_ALT = '/issues/0/articles/11/'; BF_DECISION = '/issues/1/articles/05/'
BF_AGENTECON = '/issues/1/articles/11/'; BF_SAE = '/issues/2/articles/05/'; BF_MECHINTRO = '/issues/2/articles/06/'
BF_LIMITS = '/issues/3/articles/07/'; BF_SELFDIST = '/issues/6/articles/01/'; BF_SMALL = '/issues/6/articles/02/'
BF_HN = '/issues/6/articles/05/'; BF_NOTGEN = '/issues/6/articles/06/'; BF_NEURIPS = '/issues/6/articles/07/'
BF_STORE = '/issues/0/articles/09/'; BF_WEIGHTS = '/issues/0/articles/05/'

# Foundations
MDL = AX('2302.11529'); MOD_MIND = WP('Modularity of mind'); MOD_BIO = WP('Modularity (biology)')
FODOR_PYL = DOI('10.1016/0010-0277(88)90031-5'); SCAN = AX('1711.00350'); COGS = AX('2010.05465'); CFQ = AX('1912.09713')
HUPKES = AX('1908.08351'); LAKE_BARONI = DOI('10.1038/s41586-023-06668-3'); FAITH_FATE = AX('2305.18654')
KASHTAN = DOI('10.1073/pnas.0503610102'); CLUNE = AX('1207.2743'); YANG2019 = DOI('10.1038/s41593-018-0310-2')
DRISCOLL = DOI('10.1038/s41593-024-01668-6'); GOYAL_BENGIO = AX('2011.15091'); MITTAL = AX('2206.02713')
JARVIS = AX('2409.14981'); BOOPATHY = AX('2409.05780'); SCHUG = AX('2312.15001'); MORPH_BENCH = AX('2612.07431')

# Mixture of experts
JACOBS = DOI('10.1162/neco.1991.3.1.79'); HME = DOI('10.1162/neco.1994.6.2.181'); EIGEN = AX('1312.4314')
BENGIO_CC = AX('1308.3432'); SHAZEER = AX('1701.06538'); GSHARD = AX('2006.16668'); SWITCH = AX('2101.03961')
STMOE = AX('2202.08906'); EXPCHOICE = AX('2202.09368'); BASE = AX('2103.16716'); HASH = AX('2106.04426')
DSMOE = AX('2401.06066'); MIXTRAL = AX('2401.04088'); SOFTMOE = AX('2308.00951'); UPCYCLE = AX('2212.05055')
BTM = AX('2208.03306'); BTX = AX('2403.07816'); DSV3 = AX('2412.19437'); LOSSFREE = AX('2408.15664')
MEGABLOCKS = AX('2211.15841'); FINEGRAIN = AX('2402.07871'); UNIFIED = AX('2202.01169'); OLMOE = AX('2409.02060')
CHEN_MOE = AX('2208.02813'); MOD = AX('2404.02258'); MOE_SURVEY = AX('2407.06204'); DSPEED = AX('2201.05596')
SIGMA_MOE = AX('2310.10837'); MOEUT = AX('2405.16039'); PEER = AX('2407.04153'); LORY = AX('2405.03133')
SMEAR = AX('2306.03745'); MONET = AX('2412.04139'); DEMIX = AX('2108.05036'); FLEXOLMO = AX('2507.07024')
MOEFICATION = AX('2110.01786'); EMOE = AX('2310.10908')
MYTH = AX('2604.09780'); DOMAIN_EXP = AX('2604.05267'); SUPERPOS_MOE = AX('2510.23671'); RANK1 = AX('2612.23584')
SPAR = AX('2612.03136'); DILOCO_MOE = AX('2612.01273'); ROUTE_FLEX = AX('2612.28906'); REPAIR = AX('2612.12529')
LESION = AX('2611.31576'); COLLAPSE_DYN = AX('2610.39442'); ROUTERINTERP = AX('2610.11775'); SHARED_GEOM = AX('2609.02404')
SPARSE_GEOM = AX('2611.01602'); SSD_SERVE = AX('2612.15529'); ROUTE_PRIV = AX('2612.10721')

# Adapters and libraries
HOULSBY = AX('1902.00751'); LORA = AX('2106.09685'); PREFIX = AX('2101.00190'); PROMPT_TUNING = AX('2104.08691')
ADAPTERFUSION = AX('2005.00247'); MADX = AX('2005.00052'); ADAPTERHUB = AX('2007.07779'); XMOD = AX('2205.06266')
COMPOSABLE_SFT = AX('2110.07560'); LORAHUB = AX('2307.13269'); LORA_SOUPS = AX('2410.13025'); MOLE = AX('2404.13628')
ARROW = AX('2405.11157'); PHATGOOSE = AX('2402.05859'); EXPERT_LMS = AX('2302.03202'); POLYTROPON = AX('2202.13914')
SLORA = AX('2311.03285'); PUNICA = AX('2310.18547'); LORA_LESS = AX('2405.09673'); MOERGING = AX('2408.07057')
T2L = AX('2506.06105'); LORALIB = AX('2509.18137'); LORA_RANKS = AX('2611.06486')

# Merging
SOUPS = AX('2203.05482'); REBASIN = AX('2209.04836'); LMC = AX('1912.05671'); GARIPOV = AX('1802.10026')
DRAXLER = AX('1803.00885'); ENTEZARI = AX('2110.06296'); TASK_ARITH = AX('2212.04089'); TIES = AX('2306.01708')
DARE = AX('2311.03099'); FISHER = AX('2111.09832'); REGMEAN = AX('2212.09849'); ADAMERGING = AX('2310.02575')
TANGENT = AX('2305.12827'); EVO_MERGE = AX('2403.13187'); MERGE_SCALE = AX('2410.03617'); MERGEKIT = AX('2403.13257')
ZIPIT = AX('2305.03053'); RATATOUILLE = AX('2212.10445'); WARM = AX('2401.12187'); WARP = AX('2406.16768')
BREADCRUMBS = AX('2312.06795'); TSV = AX('2412.00081'); MERGE_SURVEY = AX('2408.07666'); SWA = AX('1803.05407')
PATCHING = AX('2208.05592'); LOC_STITCH = AX('2408.13656'); EMR = AX('2405.17461'); TWIN = AX('2406.15479')
MERGE_REAL = AX('2409.18314'); MODEL_STOCK = AX('2403.19522')
EXCLUSIVE = AX('2612.30467'); MERGE_THESIS = AX('2605.01580'); MERGE_COLLAPSE = AX('2603.09463'); MERGE_LAWS = AX('2509.24244')
TV_GRAD = AX('2508.16082'); MORE_FAIL = AX('2505.21226'); LINEARIZE = AX('2611.25000'); THICKETS = AX('2611.11177')
ROTATE = AX('2612.13282')

# System-level composition
FRUGAL = AX('2305.05176'); ROUTELLM = AX('2406.18665'); BLENDER = AX('2306.02561'); FUSELLM = AX('2401.10491')
FUSECHAT = AX('2402.16107'); CALM = AX('2401.02412'); LENC = AX('1411.5908'); BANSAL_STITCH = AX('2106.07682')
MOA = AX('2406.04692'); SELF_MOA = AX('2502.00674'); MORE_AGENTS = AX('2402.05120'); MAS_FAIL = AX('2503.13657')
ROUTERBENCH = AX('2403.12031'); HYBRID = AX('2404.14618'); AUTOMIX = AX('2310.12963'); BENCH_ROUTING = AX('2309.15789')
COLLM = AX('2403.03870'); PROXY = AX('2401.08565'); ROUTING_HARD = AX('2612.26120'); ROUTING_TASKTYPE = AX('2608.23023')
ESCALATION = AX('2610.07354'); ROUTEFM = AX('2609.37362'); ROUTE_LEAK = AX('2610.09981')

# Module networks, emergent modularity, continual and decentralized
NMN = AX('1511.02799'); N2NMN = AX('1704.05526'); RIM = AX('1909.10893'); MOD_META = AX('1806.10166')
ROUTING_NETS = AX('1711.01239'); ROUTING_CHALLENGES = AX('1904.12774'); FILAN = AX('2103.03386'); CSORDAS = AX('2010.02066')
HOD = AX('2110.08058'); BIMT = AX('2305.08746'); EMERGENT_MOD = AX('2305.18390'); CROSS_CLUSTER = AX('2502.02470')
LLM_BRAIN = AX('2608.13567'); CIRCUITS = 'https://distill.pub/2020/circuits/zoom-in/'
PROGNETS = AX('1606.04671'); PACKNET = AX('1711.05769'); PATHNET = AX('1701.08734'); LIFELONG_MOE = AX('2305.12281')
EWC = AX('1612.00796'); EXPERT_GATE = AX('1611.06194'); SUPSUP = AX('2006.14769'); OLORA = AX('2310.14152')
DILOCO = AX('2311.08105'); DIPACO = AX('2403.10616'); GIT_THETA = AX('2306.04529'); RAFFEL = DOI('10.1145/3545111')
MOECOLLAB = AX('2503.12592'); PATHWAYS = AX('2203.12533')
