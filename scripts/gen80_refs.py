# References for article 6.07 (NeurIPS 2026), run from gen80.py via exec(). arXiv identifiers were checked against the
# arXiv API (scripts/demo80_arxiv.py) and every URL was fetched on December 21, 2026 (scripts/demo80_linkcheck.py).
# NeurIPS papers link to their pages on the NeurIPS virtual site, which carry the abstract and the OpenReview link.
TITLE = 'NeurIPS 2026, read for newcomers: the three-city conference, the review flood, reasoning by reinforcement, agents, interpretability, flows and diffusion language models, world models, learning theory, science and the new science of evaluation'
SUBTITLE = 'A guided tour of the fortieth Conference on Neural Information Processing Systems, held in Sydney, Paris and Atlanta in December 2026: what the field is, how 30,709 submissions became 7,899 papers, what the award papers prove, and, topic by topic, the ideas and results of the orals and spotlights, each introduced from first principles and read with its caveats'
DESC = 'Article 6.07 of bitfilter: a survey of NeurIPS 2026 for newcomers and practitioners. Three host cities, submission growth, peer review at scale, LLM review policy, watermarks and hallucinated citations, AI-generated position papers, the AI-assisted reviewing experiment; best papers (fat-shattering and scale-sensitive learnability, approximate MDL, propagation of chaos, metric similarity analysis, Nemotron-Cascade, active occupancy modeling, MoveBench), test of time (equality of opportunity), Sejnowski-Hinton Prize (elastic weight consolidation); reinforcement learning with verifiable rewards, GRPO, cascaded RL, scaling laws, Muon, quantized reasoning; LLM agents, agent security, computer use evaluation; mechanistic interpretability, sparse autoencoders, activation monitors, unlearning; diffusion, flow matching, flow maps, drifting, diffusion language models; world models, vision-language-action models, robotics datasets; learning theory, online learning, calibration, uncertainty; AI for science, Earth embeddings, neuroscience, ecology; the Evaluations and Datasets track, leaderboards, benchmark health and the science of evaluation.'

def DOI(d): return f'https://doi.org/{d}'
def AX(i): return f'https://arxiv.org/abs/{i}'
def WP(t): return 'https://en.wikipedia.org/wiki/' + t.replace(' ', '_')
def V(i): return f'https://neurips.cc/virtual/2026/poster/{i}'
def VO(i): return f'https://neurips.cc/virtual/2026/oral/{i}'
def NP(text, i): return a(f'<em>{text}</em>', V(i))

# bitfilter
BF_SELFDIST = '/issues/6/articles/01/'; BF_SMALL = '/issues/6/articles/02/'; BF_FORMAL = '/issues/6/articles/03/'
BF_PRED = '/issues/6/articles/05/'; BF_ACCEL = '/issues/5/articles/06/'; BF_MATH = '/issues/5/articles/12/'
BF_LIMITS = '/issues/3/articles/07/'; BF_MECH = '/issues/0/articles/03/'; BF_SAE = '/issues/2/articles/05/'
BF_MECHINTRO = '/issues/2/articles/06/'; BF_WEIGHTS = '/issues/0/articles/05/'; BF_ALT = '/issues/0/articles/11/'
BF_TSFM = '/issues/0/articles/10/'; BF_TSTHEORY = '/issues/1/articles/07/'; BF_ROBOT = '/issues/1/articles/10/'
BF_CAUSAL = '/issues/3/articles/01/'; BF_DECISION = '/issues/1/articles/05/'; BF_AGENTECON = '/issues/1/articles/11/'
BF_MCP = '/issues/2/articles/07/'; BF_LEAN = '/issues/1/articles/01/'; BF_INFRA = '/issues/1/articles/12/'
BF_CAPACITY = '/issues/0/articles/09/'; BF_MULTIPHYS = '/issues/2/articles/03/'; BF_KVSEC = '/issues/3/articles/02/'

# The conference: official pages and the NeurIPS blog
NEURIPS = 'https://neurips.cc/Conferences/2026'
BLOG = 'https://blog.neurips.cc/'
B = 'https://blog.neurips.cc/2026/'
B_MAIN = B + '12/04/reflections-on-the-neurips-2026-main-track-review-process/'
B_ED = B + '12/04/reflections-on-the-neurips-2026-evaluations-datasets-track/'
B_PPT = B + '12/04/reflections-on-the-neurips-2026-position-paper-track/'
B_PPT_AI = B + '06/02/ai-generated-papers-in-the-neurips-2026-position-paper-track/'
B_AWARDS = B + '12/08/neurips-2026-best-paper-awards/'
B_TOT = B + '12/12/neurips-2026-test-of-time-paper-award/'
B_SH = B + '12/07/announcing-the-2026-sejnowski-hinton-prize/'
B_SPEAKERS = B + '10/25/neurips-2026-invited-speaker-topics/'
B_SITES = B + '08/27/navigating-neurips-2026-a-breakdown-of-the-multi-site-registration-process/'
B_WORKSHOPS = B + '08/10/announcing-the-neurips-2026-workshops/'
B_JOURNAL = B + '10/15/announcing-the-neurips-2026-journal-track/'
B_TYPES = B + '04/16/a-choice-of-contribution-types-at-neurips-2026/'
B_ACPILOT = B + '03/23/refining-the-review-cycle-neurips-2026-area-chair-pilot/'
B_EDINTRO = B + '03/23/introducing-the-evaluations-datasets-track-at-neurips-2026/'
B_MLRC = B + '05/04/mlrc-2026-reproducibility-as-an-official-track-at-neurips/'
B_MLRC_ACC = B + '11/04/mlrc-2026-announcing-the-accepted-papers/'
B_PAT = B + '04/21/neurips-supports-authors-with-googles-paper-assistant-tool-pat/'
B_TUTORIALS = B + '09/29/neurips-2026-tutorial-announcement/'
B_COMPETITIONS = B + '07/28/neurips-2026-competitions-announced/'
B_OPENREVIEW = B + '12/15/our-continued-support-for-openreview/'
CSCONF = 'https://csconfstats.xoveexu.com/conferences/neurips/'
VDATA = 'https://neurips.cc/static/virtual/data/neurips-2026-orals-posters.json'
CROISSANT = 'https://mlcommons.org/working-groups/data/croissant/'

# Peer review research
CONSIST21 = AX('2306.03262'); CONSIST14 = AX('2109.09774'); RAMP = AX('2601.14402'); SCORES_AREA = AX('2607.27209')
FUNNEL = AX('2611.01076'); ISOTONIC = AX('2601.15249')

# Background: reasoning, RL, scaling, optimization
PPO = AX('1707.06347'); INSTRUCTGPT = AX('2203.02155'); DPO = AX('2305.18290'); GRPO = AX('2402.03300'); R1 = AX('2501.12948')
KAPLAN = AX('2001.08361'); CHINCHILLA = AX('2203.15556'); MUON = AX('2502.16982'); SNELL = AX('2408.03314'); ALPHAEVOLVE = AX('2506.13131')
POISON = AX('2510.07192')
# Background: generative models
DDPM = AX('2006.11239'); SCORESDE = AX('2011.13456'); FM = AX('2210.02747'); RECTFLOW = AX('2209.03003'); CM = AX('2303.01469')
FLOWMAP = AX('2505.18825'); LLADA = AX('2502.09992'); MDLM = AX('2406.07524')
# Background: interpretability, representations
SAE_CUNNINGHAM = AX('2309.08600'); CKA = AX('1905.00414'); RSA = DOI('10.3389/neuro.06.004.2008')
SALMON_WP = WP('Atlantic salmon') ; SALMON = 'https://www.wired.com/2009/09/fmrisalmon/'
# Background: theory
MEANFIELD_MMN = AX('1804.06561'); MEANFIELD_CB = AX('1805.09545'); MEANFIELD_RV = AX('1805.00915')
FATSHATTER = DOI('10.1145/263867.263927'); WP_MDL = WP('Minimum description length'); WP_PAC = WP('Probably approximately correct learning')
WP_VC = WP('Vapnik–Chervonenkis dimension')
# Background: fairness and continual learning (prizes)
HARDT = AX('1610.02413'); EWC = AX('1612.00796')
# Background: world models and robots
GENIE = AX('2402.15391'); DREAMER = AX('2301.04104'); VJEPA2 = AX('2506.09985'); PI0 = AX('2410.24164'); OPENVLA = AX('2406.09246'); RT2 = AX('2307.15818')
# Background: evaluation
PRECIPICE = AX('2108.13264'); LEAKAGE = AX('2207.07048'); MIRAGE = AX('2304.15004'); ARENA = AX('2403.04132'); ILLUSION = AX('2504.20879')
# Background: science
GRAPHCAST = AX('2212.12794'); MACE = AX('2206.07697'); OCCUPANCY = DOI('10.1890/0012-9658(2002)083[2248:ESORWD]2.0.CO;2')
