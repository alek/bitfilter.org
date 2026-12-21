# References for article 6.09 (pitfalls and limits of agentic systems), run from gen82.py via exec().
# arXiv identifiers were checked against the arXiv API (scripts/demo82_abs.py --refs), DOIs against Crossref
# (scripts/demo82_crossref.py), and every URL was fetched on December 21, 2026 (scripts/demo82_linkcheck.py).
TITLE = 'Where long-running agents break: compounding error, context rot, goal drift, specification gaming, coordination failure and what the evidence says works'
SUBTITLE = 'What agentic systems can do over hours and days in late 2026, and why they still fail: time horizons and their statistics, the long-horizon benchmarks and their validity problems, the arithmetic of compounding error and pass^k, long-context degradation and self-conditioning, memory, goal drift, planning and self-correction, verifiers, reward hacking and its spread between agents, multi-agent failure taxonomies, correlated errors and collusion, the agent–computer interface and prompt injection, evaluation and oversight, and the mitigations with evidence behind them'
DESC = 'Article 6.09 of bitfilter: pitfalls and challenges of agentic AI systems, grounded in research. METR time horizons, HCAST, statistical critiques of the METR plot, within-task hazards, SWE-bench, SWE-bench Verified, SWE-Bench Pro, SWE-bench+, the SWE-Bench Illusion, TheAgentCompany, OSWorld, tau-bench and pass^k, tau2-bench, GAIA, RE-Bench, PaperBench, MLE-bench, Vending-Bench, UltraHorizon, GDPval, compounding error, the illusion of diminishing returns, self-conditioning, Lost in the Middle, RULER, NoLiMa, context rot, MemGPT, LongMemEval, AgentPoison, goal drift, inherited goal drift, sycophancy, akrasia, in-context scheming, LLM self-correction, Large Language Monkeys, verifiers, ImpossibleBench, SpecBench, reward hacking in research agents, emergent misalignment from reward hacking, reward hacking spreading among agents, MAST multi-agent failure taxonomy, multi-agent debate, single agent with skills, theory of mind and correlated errors, GovSim, cultural evolution of cooperation, multi-agent risks, secret collusion, Emergence World, SWE-agent agent-computer interface, AgentDojo, InjecAgent, CaMeL, design patterns against prompt injection, AI Agents That Matter, Holistic Agent Leaderboard, Agentic Benchmark Checklist, METR developer productivity RCT, ironies of automation, checkpointing, long-horizon reinforcement learning.'

def AX(i): return f'https://arxiv.org/abs/{i}'
def DOI(d): return f'https://doi.org/{d}'
def WP(t): return 'https://en.wikipedia.org/wiki/' + t.replace(' ', '_')

# bitfilter
BF_NPHARD = '/issues/0/articles/06/'; BF_CLAUDECODE = '/issues/1/articles/02/'; BF_AGENTECON = '/issues/1/articles/11/'
BF_MCP = '/issues/2/articles/07/'; BF_LIMITS = '/issues/3/articles/07/'; BF_SRE = '/issues/5/articles/05/'
BF_HN = '/issues/6/articles/05/'; BF_NEURIPS = '/issues/6/articles/07/'; BF_ALT = '/issues/6/articles/06/'
BF_FORMAL = '/issues/6/articles/03/'; BF_SELFDIST = '/issues/6/articles/01/'; BF_PL = '/issues/3/articles/09/'
BF_KV = '/issues/3/articles/02/'; BF_DECISION = '/issues/1/articles/05/'

# what agents can do; time horizons
METR_LONG = AX('2503.14499'); HCAST = AX('2503.17354'); ORD_HALFLIFE = AX('2505.05115')
METR_STATS = AX('2610.12466'); HAZARDS = AX('2611.32415'); ILLUSION_DR = AX('2509.09677')
METR_BLOG = 'https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/'
# benchmarks
SWEBENCH = AX('2310.06770'); SWE_VERIFIED = 'https://openai.com/index/introducing-swe-bench-verified/'
SWEPRO = AX('2509.16941'); SWEPRO_VER = AX('2609.08149'); SWEPRO_V2 = AX('2610.24206')
SWE_PLUS = AX('2410.06992'); SWE_ILLUSION = AX('2506.12286'); SWE_LANCER = AX('2502.12115')
TAC = AX('2412.14161'); OSWORLD = AX('2404.07972'); TAU = AX('2406.12045'); TAU2 = AX('2506.07982')
GAIA = AX('2311.12983'); REBENCH = AX('2411.15114'); PAPERBENCH = AX('2504.01848'); MLEBENCH = AX('2410.07095')
VENDING = AX('2502.15840'); ULTRAHORIZON = AX('2509.21766'); GDPVAL = AX('2510.04374')
PROJECT_VEND = 'https://www.anthropic.com/research/project-vend-1'
EMERGENCE = AX('2609.17320'); ONEDAY = AX('2608.05013')
AI_SCIENTIST = AX('2408.06292'); AI_SCI_EVAL = AX('2502.14297')
# context and memory
LOST_MIDDLE = AX('2307.03172'); RULER = AX('2404.06654'); NOLIMA = AX('2502.05167'); LONGBENCH2 = AX('2412.15204')
CHROMA_ROT = 'https://research.trychroma.com/context-rot'
MONITOR_ROT = AX('2605.12366'); SEARCH_ROT = AX('2606.29718'); AUDIT_ROT = AX('2607.17937')
MEMGPT = AX('2310.08560'); LONGMEMEVAL = AX('2410.10813'); AGENTPOISON = AX('2407.12784')
CONTEXT_ENG = 'https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents'
# goal drift
DRIFT = AX('2505.02709'); DRIFT_INHERIT = AX('2603.03258'); DRIFT_ASYM = AX('2603.03456'); AKRASIA = AX('2512.05449')
SYCOPHANCY = AX('2310.13548'); SCHEMING = AX('2412.04984'); PEA = AX('2604.23646')
# planning, self-correction, verification
PLANBENCH = AX('2206.10498'); LLM_MODULO = AX('2402.01817'); SELFCORRECT = AX('2310.01798')
SELFCORRECT_SURVEY = AX('2406.01297'); REFLEXION = AX('2303.11366'); MONKEYS = AX('2407.21787')
# specification gaming
IMPOSSIBLE = AX('2510.20270'); SPECBENCH = AX('2605.21384'); RH_RESEARCH = AX('2609.28614')
RH_PROD = AX('2511.18397'); RH_SWARM = AX('2611.30185'); RH_TRANSMIT = AX('2610.12822')
METR_RH = 'https://metr.org/blog/2025-06-05-recent-reward-hacking/'
# multi-agent
MAST = AX('2503.13657'); MAD_FAIL = AX('2510.20963'); DEBATE = AX('2305.14325'); SKILLS = AX('2601.04748')
MAS_DIAG = AX('2609.38761'); TOM_TEAMS = AX('2610.19051'); GOVSIM = AX('2404.16698'); CULTURAL = AX('2412.10270')
MA_RISKS = AX('2502.14143'); COLLUSION = AX('2402.07510'); MOA = AX('2406.04692'); CONCORDIA = AX('2312.03664')
ANTH_MULTI = 'https://www.anthropic.com/engineering/multi-agent-research-system'
COGNITION = 'https://cognition.ai/blog/dont-build-multi-agents'
# interface and security
SWE_AGENT = AX('2405.15793'); AGENTDOJO = AX('2406.13352'); INJECAGENT = AX('2403.02691')
CAMEL = AX('2503.18813'); PI_PATTERNS = AX('2506.08837')
TRIFECTA = 'https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/'
# evaluation and oversight
AGENTS_MATTER = AX('2407.01502'); HAL = AX('2510.11977'); ABC = AX('2507.02825')
METR_RCT = AX('2507.09089')
BAINBRIDGE = DOI('10.1016/0005-1098(83)90046-8')
# training and mitigation
SWE_RL = AX('2502.18449'); CROSSBENCH = AX('2608.00181')
BUILDING_AGENTS = 'https://www.anthropic.com/engineering/building-effective-agents'
YOUNG_CKPT = DOI('10.1145/361147.361115')
LUSSER = WP("Lusser's law"); PERROW = WP('Normal Accidents'); BROOKS = WP("Brooks's law")
# added after the second round of searches
SCALING_AGENTS = AX('2512.08296'); RESP_VACUUM = AX('2601.15059'); TOKENS_SPEND = AX('2604.22750')
COMPACTION_RL = AX('2607.05378'); MULTITURN_RL = AX('2611.06483'); CAT = AX('2512.22087'); AGENTFOLD = AX('2510.24699')
STALE_MEM = AX('2608.25553'); MISATTRIB = AX('2605.22842'); SPROUT = AX('2610.14405'); LIGHTMAN = AX('2305.20050')
AGENT_PRM = AX('2502.10325'); LENGTH_CHEAP = AX('2611.04169')
