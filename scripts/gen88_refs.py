# References for article 7.03 (computational complexity after the 2026 proofs), run from gen88.py via exec().
# arXiv identifiers were checked against the arXiv API, DOIs against Crossref, and every other URL was fetched on
# December 24, 2026 (scripts/demo88_linkcheck.py).
TITLE = 'Computational complexity after the 2026 proofs: what the year settled, what still stands — P versus NP, Boolean circuit lower bounds, time versus space, derandomization, one-way functions, the last fine-grained hypothesis, quantum classes — and what it means in practice'
SUBTITLE = 'A survey of the open problems of complexity theory at the end of a year in which machine-written proofs settled VP versus VNP, the Unique Games Conjecture and the matrix multiplication exponent and refuted the exponential time hypothesis: the breakthroughs of 2015–2026 explained, what each did and did not touch, the problems that remain and why they are hard, and what any of it changes for SAT solvers, cryptography, optimization and verification'
DESC = 'Article 7.03 of bitfilter: the state of computational complexity theory in December 2026. The tools of lower bounds (diagonalization, restrictions, the polynomial method, the algorithmic method) and the three barriers; the human breakthroughs of 2015–2025 with their proof ideas (Babai on graph isomorphism, Huang on sensitivity, MIP* = RE, Kelley–Meka, sunflowers, Williams on ACC and on square-root space, Cook–Mertz tree evaluation, Limaye–Srinivasan–Tavenas, Chen–Tell, Liu–Pass and Hirahara on meta-complexity, Raz–Tal, Tang, Jain–Lin–Sahai, CLS = PPAD ∩ PLS, the 2-to-2 theorem); the 2026 results and their status (VP ≠ VNP, ω = 9/4 with a matching algebraic lower bound, a superlinear Boolean circuit lower bound for element distinctness, the Unique Games theorem, L = RL = BPL, NL = UL, the refutations of ETH, SETH, 3SUM, APSP and the Set Cover Conjecture, graph isomorphism in deterministic n^O(log n), group isomorphism, Aaronson–Ambainis, QMA versus QCMA); the open problems that remain (P versus NP, NP versus coNP and proof complexity, general Boolean circuit lower bounds, P versus PSPACE, BPP versus P, one-way functions and MCSP, the Orthogonal Vectors hypothesis, BQP versus PH, quantum PCP, PPAD); implications for SAT solving, cryptography, linear programming, algorithm engineering and verification; how machine-written proofs are vetted; and experiments on pigeonhole and Tseitin formulas with CDCL solvers and a numerical check of Huang\'s sensitivity proof.'

def AX(i): return f'https://arxiv.org/abs/{i}'
def DOI(d): return f'https://doi.org/{d}'
BLOG = 'https://blog.computationalcomplexity.org/'
OAIP = 'https://github.com/openai/math/blob/main/preprints/'

# bitfilter (checked against scripts/articles.json, December 24, 2026)
BF_ETH = '/issues/0/articles/04/'        # 0.04 3-SAT and the exponential time hypothesis
BF_NPAGENTS = '/issues/0/articles/06/'   # 0.06 NP-hard problems in AI agents
BF_ETHCLAIM = '/issues/0/articles/07/'   # 0.07 A claimed refutation of the exponential time hypothesis
BF_LEAN = '/issues/1/articles/01/'       # 1.01 Formal theorem proving in Lean
BF_SEARCH = '/issues/1/articles/06/'     # 1.06 New bounds for search algorithms
BF_UNSOLVED = '/issues/1/articles/08/'   # 1.08 Unsolved problems in computer science
BF_LIMITS = '/issues/3/articles/07/'     # 3.07 Theoretical limits of large language models
BF_TLA = '/issues/3/articles/12/'        # 3.12 TLA+, seL4 and AI-written proofs
BF_PUZZLES = '/issues/4/articles/12/'    # 4.12 Computational puzzles after Conway and Knuth
BF_MATH = '/issues/5/articles/12/'       # 5.12 Human and AI proofs of the classic open problems
BF_FORMAL = '/issues/6/articles/03/'     # 6.03 Formal methods for the age of generated code
BF_HN = '/issues/6/articles/05/'         # 6.05 What Hacker News expects of AI in 2027
BF_SEC = '/issues/6/articles/11/'        # 6.11 The state of cybersecurity at the end of 2026

# Foundations
COOK71 = DOI('10.1145/800157.805047')
BGS = DOI('10.1137/0204037')
RR = DOI('10.1006/jcss.1997.1494')
AW = DOI('10.1145/1490270.1490272')
IMP_WORLDS = DOI('10.1109/SCT.1995.514853')
HPV = DOI('10.1145/322003.322015')
VALIANT_PERM = DOI('10.1016/0304-3975(79)90044-6')
VALIANT_VP = DOI('10.1145/800135.804419')
STRASSEN = DOI('10.1007/BF02165411')
GCT = DOI('10.1137/S009753970038715X')
COOK_RECKHOW = DOI('10.2307/2273702')
HAKEN = DOI('10.1016/0304-3975(85)90144-6')
URQUHART = DOI('10.1145/7531.8928')
BSW = DOI('10.1145/375827.375835')
ATSERIAS_MULLER = DOI('10.1145/3409472')
NW = DOI('10.1016/S0022-0000(05)80043-1')
IW = DOI('10.1145/258533.258590')
KI = DOI('10.1007/s00037-004-0182-6')
IP_ETH = DOI('10.1006/jcss.2000.1727')
IPZ = DOI('10.1006/jcss.2001.1774')
CYGAN = DOI('10.1145/2925416')
PPSZ = DOI('10.1145/1066100.1066101')
BIASED_PPSZ = DOI('10.1145/3313276.3316359')
WILLIAMS_OV = DOI('10.1016/j.tcs.2005.09.023')
VWW_SUBCUBIC = DOI('10.1145/3186893')
PATRASCU = DOI('10.1145/1806689.1806772')
WILLIAMS_EXH = DOI('10.1137/10080703X')
DINUR = DOI('10.1145/1236457.1236459')
HASTAD = DOI('10.1145/502090.502098')
KHOT02 = DOI('10.1145/509907.510017')
GW = DOI('10.1145/227683.227684')
RAGHAVENDRA = DOI('10.1145/1374376.1374414')
ABS = DOI('10.1145/2775105')
DGP = DOI('10.1137/070699652')
CDT = DOI('10.1145/1516512.1516516')
SHOR = DOI('10.1137/S0097539795293172')
REGEV_LWE = DOI('10.1145/1568318.1568324')
REGEV_FACTOR = AX('2308.06572')
ARUTE = DOI('10.1038/s41586-019-1666-5')
AA_BOSON = DOI('10.4086/toc.2013.v009a004')
SPIELMAN_TENG = DOI('10.1145/990308.990310')
SANTOS = DOI('10.4007/annals.2012.176.1.7')
KKO_TSP = AX('2007.01409')

# Human breakthroughs, 2015–2025
BABAI = AX('1512.03547')
HUANG = AX('1907.00847')
MIPRE = AX('2001.04383')
KELLEY_MEKA = AX('2302.05537')
ALWZ = AX('1908.08483')
WILLIAMS_ACC = DOI('10.1145/2559903')
MURRAY_WILLIAMS = DOI('10.1145/3188745.3188910')
WILLIAMS_SQRT = AX('2502.17779')
COOK_MERTZ = DOI('10.1145/3618260.3649664')
CATALYTIC = DOI('10.1145/2591796.2591874')
LST = DOI('10.1109/focs52979.2021.00083')
CHEN_TELL = DOI('10.1109/focs52979.2021.00021')
LIU_PASS = AX('2009.11514')
HIRAHARA_OWF = DOI('10.1145/3564246.3585130')
HIRAHARA_PARTIAL = DOI('10.1109/focs54457.2022.00095')
HIRAHARA_ILANGO = DOI('10.1109/focs63196.2025.00087')
RAZ_TAL = DOI('10.1145/3530258')
TANG = AX('1807.04271')
JLS = AX('2008.09317')
CLS = AX('2011.01929')
KMS = DOI('10.1109/focs.2018.00062')

# 2026: complexity results and their expositions
FORTNOW_LIST = 'https://github.com/fortnow/ai-papers/blob/main/2026-results.md'
YEAR_REVIEW = BLOG + '2026/12/2026-complexity-year-in-review.html'
VPVNP_ANTH = 'https://github.com/anthropics/formal-math/blob/main/vp-vnp/README.md'
VPVNP_OAI = OAIP + 'VP-and-VNP-are-different-November-23-2026/README.md'
VPVNP_POST = BLOG + '2026/11/vp-vnp.html'
OMEGA94_UP = OAIP + 'Matrix-Multiplication-Nine-Fourths-October-2-2026/paper.pdf'
OMEGA94_EXPO = AX('2611.09716')
OMEGA94_TIGHT = OAIP + 'The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/README.md'
OMEGA_REFLECT = BLOG + '2026/11/reflections-on-lower-bound-on-matrix.html'
OMEGA_PLAUSIBLE = BLOG + '2026/10/when-is-it-plausible-that-result-is.html'
WEIS = 'https://github.com/danielweis/list-distinctness-circuits'
TENSOR_GEOM = OAIP + 'Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf'
UGT = OAIP + 'The-Unique-Games-Theorem-September-23-2026/paper.pdf'
UGT_EXPO = 'https://github.com/fortnow/proof-explainer/blob/main/expositions/unique-games-theorem-expository.pdf'
UGT_TALK = 'https://scottaaronson.blog/?p=10232'
FMW = AX('2610.12378')
LRL = OAIP + 'Exact-Derandomization-of-Logarithmic-Space-L-equals-RL-equals-BPL-September-23-2026/paper.pdf'
LRL_EXPO = 'https://github.com/fortnow/proof-explainer/blob/main/expositions/L-equals-RL-equals-BPL-expository.pdf'
OPEN_NO_MORE = BLOG + '2026/10/open-no-more.html'
CX_LEAN = BLOG + '2026/10/complexity-and-lean.html'
WHYREAD = BLOG + '2026/11/why-read-proofs-anymore.html'
ETH_OAI = OAIP + 'The-Exponential-Time-Hypothesis-is-False-October-25-2026/paper.pdf'
ETH_ANTH = 'https://github.com/anthropics/formal-math/tree/main/eth'
ETH_ODONNELL = 'https://web.archive.org/web/20261029041818/https://www.cs.cmu.edu/~odonnell/some_eth_false_exposition.pdf'
ETH_POST = BLOG + '2026/10/the-exponential-time-refutation.html'
ETH_DISC = 'https://ethdiscussion.blog/'
ETH_QUANTA = 'https://www.quantamagazine.org/disproof-of-a-flagship-hypothesis-leaves-computer-scientists-reeling-20261221/'
CROSSOVER = AX('2610.41622')
OHMY = BLOG + '2026/11/3sum-and-apsp-and-eth-oh-my.html'
OPTILAND = BLOG + '2026/11/another-step-towards-optiland.html'
UNEASY = BLOG + '2026/12/uneasy-lies-head-that-wears-crown.html'
AVW = AX('2610.06783')
SETCOVER = AX('2612.05587')
SETCOVER2 = AX('2612.05927')
AFTER_ETH_PARAM = AX('2612.03668')
AFTER_ETH_SPARS = AX('2612.10660')
HITTING = AX('2611.00994')
NFA = AX('2612.28350')
CHUKHIN = AX('2611.06231')
GOLOWICH = AX('2609.07136')
GI_DET = AX('2611.01399')
GROUPISO = AX('2611.18084')
MEIBURG = AX('2610.10514')
MATCHINGS = AX('2610.26803')
THREEBODY = AX('2612.22767')
SEPWORDS = AX('2612.21244')
AA_PROOF = AX('2611.09773')
AA_EXPO = AX('2611.11626')
AA_SHORT = AX('2611.12795')
TALAGRAND = AX('2612.10644')
QMA_QCMA = AX('2511.09551')
QMA_QUANTA = 'https://www.quantamagazine.org/researchers-reveal-the-power-of-quantum-proofs-20260706/'
UNITARY = AX('2610.03705')
UNITARY_QUANTA = 'https://www.quantamagazine.org/a-new-complexity-theory-for-the-quantum-age-20260217/'
BQP_IP = AX('2609.25680')
MIP_BQP = AX('2604.11952')
QLTC = AX('2609.20780')
SUN_VIDICK = AX('2606.09588')
KARP_LIPTON = AX('2611.16096')
METACOMPLEXITY = AX('2611.25046')
RATIONAL = AX('2601.08727')
CORRELATION = AX('2609.28839')
STRONGLY_LP = OAIP + 'Strongly-polynomial-linear-programming-November-24-2026/paper.pdf'
HIRSCH_FAIL = OAIP + 'Superpolynomial-graph-diameter-of-simple-polytopes-November-24-2026/paper.pdf'
SUBSETSUM = OAIP + 'Subset-Sum-in-Time-2-power-0-49n-October-4-2026/subset-sum.pdf'
SENS_BS = OAIP + 'A-superquadratic-separation-between-sensitivity-and-block-sensitivity-September-25-2026/paper.pdf'
SUNFLOWER = OAIP + 'An-exponential-bound-for-sunflowers-November-24-2026/paper.pdf'
KALAI_SUN = 'https://gilkalai.wordpress.com/2026/12/09/the-sunflower-conjecture-matrix-multiplication-factoring-large-girth-graphs-and-a-million-other-things/'
AP_QUASI = OAIP + 'Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/paper.pdf'
EDIT_DIST = OAIP + 'An-Almost-Linear-Approximation-Scheme-for-Edit-Distance-September-24-2026/paper.pdf'
OAI_OVERVIEW = 'https://github.com/openai/math/blob/main/overview.pdf'
LANCE_TCS = 'https://lance.fortnow.com/openai-math-tcs.htm'
GASARCH_BOOK = BLOG + '2026/12/updates-needed-on-demaine-gasarch.html'
HARDNESS_BOOK = 'https://hardness.mit.edu/'
STOC_RULES = BLOG + '2026/09/the-new-stoc-rules-for-ai-era.html'
STOC27_CFP = 'https://acm-stoc.org/stoc2027/stoc2027-cfp.html'
SA_EVERYCALL = 'https://scottaaronson.blog/?p=10387'
SA_ECDL = 'https://scottaaronson.blog/?p=10496'
CRYPTO_PRIMER = BLOG + '2026/12/cryptography-primer.html'
NSA_PQC = 'https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/'
JOINT_STATEMENT = 'https://openai.com/index/joint-statement-recent-advances-cryptography/'
CLAUDE_POLICY = 'https://claude.com/changelog/cyber-safeguards-cryptanalysis'
RH_LEAN = 'https://math.mit.edu/~drew/grh/'
FORTNOW_CACM = 'https://cacm.acm.org/research/fifty-years-of-p-vs-np-and-the-possibility-of-the-impossible/'
CLAY = 'https://www.claymath.org/millennium-problems/'
FORTNOW_DIAG = DOI('10.1137/10080703X')
