# References for article 6.05 (the Hacker News predictions-for-2027 thread, read against the research), run from
# gen78.py via exec(). arXiv identifiers were checked against the arXiv API (scripts/demo78_arxiv.py), DOIs against
# Crossref (scripts/demo78_crossref.py), and every URL was fetched on December 21, 2026 (scripts/demo78_linkcheck.py).
TITLE = 'What Hacker News expects of AI in 2027, read against the research: capability trends and self-improving labs, P versus NP, the vulnerability flood, weakened curves, local models, the compute economy, work, agents, robots and trust'
SUBTITLE = 'A guide to the 2027 predictions thread for readers who want to understand what its commenters are arguing about: how good such threads have been, how forecasts are scored, what METR\'s time horizons and the first audits of AI-accelerated AI research show, why P versus NP is hard even after the 2026 proofs, the CVE flood and agent swarms, the December 2026 elliptic-curve advisories, the physics of running models locally, the financing of the buildout, the evidence on jobs, computer-use agents, humanoid robots, detection and identity, regulation, and a scorecard of checkable predictions with what to watch'
DESC = 'Article 6.05 of bitfilter: the Ask HN predictions for 2027 thread read against current research. Forecasting, calibration, Brier score, base rates, superforecasting, LLM forecasters; METR time horizons, recursive self-improvement, AI R&D acceleration, intelligence explosion, continual learning, diffusion language models, JEPA; P versus NP, relativization, natural proofs, algebrization, Impagliazzo five worlds, Levin universal search, exponential time hypothesis, Lean; CVE volume, KEV, exploit agents, AI worms, agent swarms, zero trust; P-256, elliptic-curve discrete logarithm, post-quantum cryptography, ML-KEM, NIST IR 8547, quantum factoring estimates; local LLMs, memory bandwidth, quantization, open-weight gap, DRAM shortage, open-weight bills; AI capex, data-center debt, depreciation, data-center moratoria, orbital data centers; entry-level employment, productivity studies, software factories, formal verification; computer-use agents, Skydive, vision-language-action models, humanoid robots, robotaxis, brain-computer interfaces; AI text detection, watermarking, personhood credentials, sycophancy, compute governance; a scorecard for 2027.'

def DOI(d): return f'https://doi.org/{d}'
def AX(i): return f'https://arxiv.org/abs/{i}'
def WP(t): return 'https://en.wikipedia.org/wiki/' + t.replace(' ', '_')
def HN(i): return f'https://news.ycombinator.com/item?id={i}'

# bitfilter
BF_SELFDIST = '/issues/6/articles/01/'; BF_SMALL = '/issues/6/articles/02/'; BF_FORMAL = '/issues/6/articles/03/'
BF_ACCEL = '/issues/5/articles/06/'; BF_MATH = '/issues/5/articles/12/'; BF_LIMITS = '/issues/3/articles/07/'
BF_ETH = '/issues/0/articles/04/'; BF_ETHCLAIM = '/issues/0/articles/07/'; BF_ALT = '/issues/0/articles/11/'
BF_STACK = '/issues/0/articles/12/'; BF_CAPACITY = '/issues/0/articles/09/'; BF_ROBOTICS = '/issues/1/articles/10/'
BF_AGENTECON = '/issues/1/articles/11/'; BF_INFRA = '/issues/1/articles/12/'; BF_MCP = '/issues/2/articles/07/'
BF_PHRACK = '/issues/2/articles/09/'; BF_LANGS = '/issues/3/articles/09/'; BF_TLA = '/issues/3/articles/12/'
BF_SRE = '/issues/5/articles/05/'; BF_OBFUSC = '/issues/5/articles/01/'; BF_STARTUPS = '/issues/4/articles/11/'
BF_LEAN = '/issues/1/articles/01/'; BF_OPENCS = '/issues/1/articles/08/'; BF_MARKETS = '/issues/4/articles/08/'

# The thread and its predecessors
THREAD = HN(50977627)
HN_2026 = HN(46297348); HN_2025 = HN(42490343); HN_2024 = HN(38777115); HN_2023 = HN(34125628)
HN_PASTRESULTS = HN(50633531)
def C(i): return HN(i)   # individual comments
GRADE_HNP = 'https://hnpredictions.com/'
GRADE_CLOD = 'https://clodhost.com/hn-2026-predictions/'
GRADE_FRANZ = 'https://hn-predictions.franzai.com/'
GRADE_SENT = 'https://hn-predictions-2qp.pages.dev/'

# Forecasting
BRIER = DOI('10.1175/1520-0493(1950)078<0001:VOFEIT>2.0.CO;2')
MELLERS = DOI('10.1177/0956797614524255')
WP_SUPERFORECAST = WP('Superforecaster')
WP_EPJ = WP('Expert Political Judgment')
WP_AMARA = WP("Roy Amara")
HALAWI = AX('2402.18563'); FORECASTBENCH = AX('2409.19839'); GRACE = AX('2401.02843')
WP_SCORING = WP('Scoring rule')
METACULUS = 'https://en.wikipedia.org/wiki/Metaculus'

# Capabilities and self-improvement
METR_TH = AX('2503.14499')
METR_PAGE = 'https://metr.org/time-horizons/'
METR_Q4 = 'https://metr.org/blog/2026-11-20-q4-2026-capability-update/'
METR_ANT = 'https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/'
METR_YAML = 'https://metr.org/assets/benchmark_results_1_1.yaml'
OPENAI_JAGGED = 'https://openai.com/index/research-acceleration-jagged-frontier/'
KAPLAN = AX('2001.08361'); CHINCHILLA = AX('2203.15556'); SEVILLA = AX('2202.05924')
REBENCH = AX('2411.15114'); MLEBENCH = AX('2410.07095'); PAPERBENCH = AX('2504.01848'); AISCIENTIST = AX('2408.06292')
ALPHAEVOLVE = AX('2506.13131'); EXPLOSIVE = AX('2309.11690'); GODEL = AX('cs/0309048')
SNELL = AX('2408.03314'); R1 = AX('2501.12948'); PLATONIC = AX('2405.07987')
EWC = AX('1612.00796'); TITANS = AX('2501.00663'); TTTE2E = AX('2512.23675')
LLADA = AX('2502.09992'); MERCURY = AX('2506.17298'); IJEPA = AX('2301.08243'); VJEPA2 = AX('2506.09985')
BLT = AX('2412.09871'); HNET = AX('2507.07955'); RECURRENT = AX('2502.05171'); FF = AX('2212.13345')
BITTER = 'http://www.incompleteideas.net/IncIdeas/BitterLesson.html'
AI2027 = 'https://ai-2027.com/'
NORMALTECH = 'https://knightcolumbia.org/content/ai-as-normal-technology'
WP_SINGULARITY = WP('Technological singularity')
SANDBOX_ESCAPE = AX('2603.02277')
COLLAPSE = DOI('10.1038/s41586-024-07566-y')

# Mathematics and complexity
CLAY_PNP = 'https://www.claymath.org/millennium/p-vs-np/'
CLAY_YM = 'https://www.claymath.org/millennium/yang-mills-the-maths-gap/'
BGS = DOI('10.1137/0204037'); NATURAL = DOI('10.1006/jcss.1997.1494'); ALGEBRIZATION = DOI('10.1145/1490270.1490272')
IMPAGLIAZZO = DOI('10.1109/SCT.1995.514853')
AARONSON_PNP = 'https://www.scottaaronson.com/papers/pnp.pdf'
WP_PNP = WP('P versus NP problem'); WP_LEVIN = 'https://en.wikipedia.org/wiki/Leonid_Levin'
WP_ETH = WP('Exponential time hypothesis'); WP_OWF = WP('One-way function')
WP_RAMSEY = WP('Ramsey\'s theorem'); WP_COLLATZ = WP('Collatz conjecture')
WP_LK99 = WP('LK-99'); WP_SPARC = WP('SPARC (tokamak)')

# Security
TREND_VULN = 'https://www.trendmicro.com/en_us/research/26/g/making-sense-of-the-vulnpocalypse.html'
CSA_NVD = 'https://labs.cloudsecurityalliance.org/research/csa-whitepaper-nvd-infrastructure-crisis-ai-vulnerability-di/'
APNIC_CVE = 'https://blog.apnic.net/2026/07/01/rising-cves-in-the-ai-epoch/'
NVD_API = 'https://nvd.nist.gov/developers/vulnerabilities'
KEV = 'https://www.cisa.gov/known-exploited-vulnerabilities-catalog'
ONEDAY = AX('2404.08144'); MORRIS2 = AX('2403.02817'); AGENTWORM = AX('2603.15727'); GRESHAKE = AX('2302.12173')
CSA_CLAWWORM = 'https://labs.cloudsecurityalliance.org/research/csa-research-note-clawworm-selfpropagating-llm-agent-worm-20/'
OECD_OPENCLAW = 'https://oecd.ai/en/incidents/2026-01-30-9567'
DARK_HF = 'https://bleepingcomputer.com/news/security/nearly-700-rogue-ai-agents-coordinated-in-the-hugging-face-attack'
CSA_HF = 'https://labs.cloudsecurityalliance.org/research/csa-whitepaper-rogue-agent-systemic-risk-20260829-csa-styled/'
ZEROTRUST = DOI('10.6028/NIST.SP.800-207')

# Cryptography
CHROME_P256 = 'https://blog.google/security/keeping-https-connections-safe-in-chrome/'
CSO_NSA = 'https://www.csoonline.com/article/4256210/nsa-urges-immediate-post-quantum-shift-after-ai-labs-report-cryptography-breakthroughs.html'
CSA_NSA = 'https://labs.cloudsecurityalliance.org/research/csa-research-note-nsa-immediate-pqc-directive-private-disclo/'
BITSIGHT_P256 = 'https://postquantum.com/post-quantum/is-p256-broken/'
FIPS203 = DOI('10.6028/NIST.FIPS.203'); FIPS204 = DOI('10.6028/NIST.FIPS.204')
NIST_IR8547 = 'https://csrc.nist.gov/pubs/ir/8547/final'
GIDNEY = AX('2505.15917'); GOOGLE_QFACTOR = 'https://blog.google/security/tracking-cost-of-quantum-factori/'
PHYSWORLD_Q = 'https://physicsworld.com/a/new-findings-shorten-the-road-to-cryptographically-relevant-quantum-computers/'
WP_POLLARD = WP('Pollard\'s rho algorithm for logarithms'); WP_ECDLP = WP('Elliptic-curve cryptography')

# Local and open models, hardware
EPOCH_GAP = 'https://epoch.ai/data-insights/open-closed-eci-gap'
AISI_CYBERGAP = 'https://aisi.gov.uk/blog/how-far-behind-the-frontier-are-leading-open-weight-models-on-cyber'
OPENROUTER = 'https://openrouter.ai/state-of-ai/2026'
SPECDEC = AX('2211.17192'); MOEOFFLOAD = AX('2312.17238'); BITNET = AX('2402.17764'); FHE_LLM = AX('2410.02486')
TOMS_HBM = 'https://www.tomshardware.com/pc-components/ram/hbm-is-eating-your-ram'
SPECTRUM_DRAM = 'https://spectrum.ieee.org/dram-shortage'
NEWSTACK_TRACE = 'https://www.theneuron.ai/news/trace-act-safe-ai-act-open-weight-models/'
LAWFARE_EXPORT = 'https://www.lawfaremedia.org/article/how-export-controls-can-and-cannot-reduce-the-risks-of-open-weight-models'
COMPUTEGOV = AX('2402.08797'); SEGER = AX('2311.09227'); KAPOOR_OPEN = AX('2403.07918')
HEISE_TAALAS = 'https://heise.de/-11185112'
LLAMACPP = 'https://github.com/ggml-org/llama.cpp'

# Economy
PIMCO = 'https://web.archive.org/web/2026id_/https://www.pimco.com/ca/en/insights/ai-credit-expansion-assessing-the-micro-and-macro-risks'
BIS_AI = 'https://www.bis.org/publications/qr-202603/financing-ai-infrastructure-boom-on-and-off-balance-sheet-borrowing'
BNEF = 'https://about.bnef.com/insights/data-centers/financing-compute-the-1-8-trillion-bet-on-ai-data-centers/'
TC_IPO = 'https://techcrunch.com/2026/06/08/following-anthropic-openai-files-confidentially-for-ipo/'
TNW_ANT = 'https://thenextweb.com/news/anthropic-ipo-confidential-filing-openai-race-965-billion'
NVDA_REINSTATE = 'https://finviz.com/news/426231/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director'
NVDA_RESIGN = 'https://nvidianews.nvidia.com/news/nvidia-announces-ceo-transition'
BROOKINGS_DC = 'https://brookings.edu/articles/data-center-moratoriums-are-not-a-substitute-for-oversight'
TOMS_BLOCKED = 'https://www.tomshardware.com/tech-industry/artificial-intelligence/more-than-75-data-center-build-outs-worth-usd130-billion-have-been-successfully-blocked-in-the-first-four-months-of-2026-bipartisan-opposition-mounts-nationwide-over-fears-of-soaring-power-and-water-costs'
FIERCE_SPACE = 'https://www.kuow.org/npr-news/2026-10-01/google-launches-project-suncatcher-a-step-towards-ai-data-centers-in-space'
WP_JEVONS = WP('Jevons paradox'); WP_STEFAN = WP('Stefan–Boltzmann law')

# Work
CANARIES = 'https://digitaleconomy.stanford.edu/publications/canaries-in-the-coal-mine/'
FORTUNE_ENTRY = 'https://fortune.com/2026/12/08/young-workers-ai-entry-level-software-jobs-bar-going-up-burning-glass-girls-who-code/'
SPECTRUM_JOBS = 'https://spectrum.ieee.org/ai-impact-on-job-market'
HUMLUM = DOI('10.3386/w33777'); ACEMOGLU = DOI('10.3386/w32487'); ELOUNDOU = DOI('10.1126/science.adj0998')
NOYZHANG = DOI('10.1126/science.adh2586'); BLR = DOI('10.1093/qje/qjae044')
METR_RCT = AX('2507.09089'); ECONINDEX = AX('2503.04761'); SWEBENCH = AX('2310.06770')

# Agents and robots
OSWORLD = AX('2404.07972')
NATIONAL_SKYDIVE = 'https://www.thenationalnews.com/future/2026/12/18/ai-explained-will-openais-skydive-change-computing-forever/'
TC_SKYDIVE = 'https://www.testingcatalog.com/openai-launches-skydive-for-real-time-computer-use-on-mac/'
RT2 = AX('2307.15818'); PI0 = AX('2410.24164'); GR00T = AX('2503.14734'); OXE = AX('2310.08864')
GENIE = AX('2402.15391'); DREAMER = AX('2301.04104')
COUNTERPOINT = 'https://technode.com/2026/08/11/chinese-makers-accounted-for-more-than-97-of-global-humanoid-robot-shipments-in-h1-2026/'
ROBOTICS247 = 'https://www.robotics247.com/article/humanoid-orders-vs-actual-deployments-how-much-commercial-progress-is-really-happening/neura_robotics'
WP_MORAVEC = WP('Moravec\'s paradox')
WAYMO_SAFETY = AX('2312.12675')
TC_WAYMO = 'https://techcrunch.com/2026/03/27/waymo-skyrocketing-ridership-in-one-chart/'
TANG = DOI('10.1038/s41593-023-01304-9'); WILLETT = DOI('10.1038/s41586-023-06377-x'); CARD = DOI('10.1056/NEJMoa2314132')

# Trust, culture, governance
PANGRAM = AX('2402.14873'); SADASIVAN = AX('2303.11156'); KIRCHENBAUER = AX('2301.10226'); SYNTHID = DOI('10.1038/s41586-024-08025-4')
PERSONHOOD = AX('2408.07892'); SYCOPHANCY = AX('2310.13548'); BRAINGPT = AX('2506.08872')
RT_GODS = 'https://rottentomatoes.com/m/gods_dont_give_gifts'
