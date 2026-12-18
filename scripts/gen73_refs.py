# References for article 6.01 (self-distillation), run from gen73.py via exec().
# arXiv IDs checked against the arXiv API (metadata cached in scripts/demo73_cache/arxiv_meta.json, gitignored);
# DOIs against Crossref; web pages for a live response (December 18, 2026).
TITLE = 'Self-distillation in language-model post-training: from born-again networks to on-policy self-teaching with privileged context, and where it fails'
SUBTITLE = 'An introduction to post-training (supervised fine-tuning, RLHF, preference optimization, reinforcement learning with verifiable rewards and distillation), the older ideas behind models that teach themselves, and a survey of the 2026 wave of on-policy self-distillation: what it is, what it was claimed to do, the audits that followed, continual learning, diversity, calibration, model collapse and the open problems'
DESC = 'Article 6.01 of bitfilter: a survey of self-distillation for large language models. Post-training, SFT, RLHF, PPO, DPO, Constitutional AI, RLVR, GRPO, DeepSeek-R1, DAPO, Dr. GRPO, knowledge distillation, sequence-level KD, GKD, MiniLLM, on-policy distillation, born-again networks, Be Your Own Teacher, noisy student, DINO, Mobahi, Allen-Zhu and Li, STaR, ReST, self-rewarding models, context distillation, System 2 distillation, SCoRe, sharpening, OPSD, SDFT, SDPO, privileged information, CRISP, simple self-distillation for code, SD-Zero, thinking collapse, reasoning arbitrage, RL\'s razor, grafting, pass@k, model collapse.'

def AX(i): return f'https://arxiv.org/abs/{i}'

# bitfilter
BF_ALT = '/issues/0/articles/11/'; BF_INFRA = '/issues/1/articles/12/'; BF_GENRET = '/issues/2/articles/08/'
BF_LIMITS = '/issues/3/articles/07/'; BF_PL = '/issues/3/articles/09/'; BF_EPI = '/issues/4/articles/02/'
BF_MEM = '/issues/4/articles/03/'; BF_ACCEL = '/issues/5/articles/06/'; BF_POSTMETA = '/issues/5/articles/09/'
BF_MATH = '/issues/5/articles/12/'; BF_KV = '/issues/2/articles/10/'

# Post-training
INSTRUCTGPT = AX('2203.02155'); PPO = AX('1707.06347'); DPO = AX('2305.18290'); CAI = AX('2212.08073')
RLAIF = AX('2309.00267'); GRPO = AX('2402.03300'); R1 = AX('2501.12948'); DAPO = AX('2503.14476')
DRGRPO = AX('2503.20783'); TTC = AX('2408.03314'); QWEN3 = AX('2505.09388')
# Distillation
HINTON = AX('1503.02531'); SEQKD = AX('1606.07947'); GKD = AX('2306.13649'); MINILLM = AX('2306.08543')
TM_OPD = 'https://thinkingmachines.ai/blog/on-policy-distillation/'
# Classic self-distillation
BAN = AX('1805.04770'); BYOT = AX('1905.08094'); MOBAHI = AX('2002.05715'); AZL = AX('2012.09816')
NOISY = AX('1911.04252'); DINO = AX('2104.14294'); BYOL = AX('2006.07733')
# LLM self-improvement before 2026
STAR = AX('2203.14465'); REST = AX('2308.08998'); RESTEM = AX('2312.06585'); SELFINSTRUCT = AX('2212.10560')
SELFREWARD = AX('2401.10020'); RFT = AX('2308.01825'); EXIT = AX('1705.08439'); ASKELL = AX('2112.00861')
SNELL_CTX = AX('2209.15189'); SYS2 = AX('2407.06023'); SCORE = AX('2409.12917')
SHARPEN = AX('2412.01951'); GAP = AX('2412.02674'); YUE = AX('2504.13837'); RAZOR = AX('2509.04259')
POWER_SAMPLING = AX('2510.14901'); NPR = AX('2512.07461')
SHUMAILOV = '10.1038/s41586-024-07566-y'; GERST = AX('2404.01413')
# Diffusion
CONSIST = AX('2303.01469'); PROGRESSIVE = AX('2202.00512'); DMD = AX('2311.18828')
# The 2026 wave
OPSD = AX('2601.18734'); OPSD_CODE = 'https://github.com/siyan-zhao/OPSD'
SDFT = AX('2601.19897'); SDPO = AX('2601.20802'); PIDISTILL = AX('2602.04942')
TRAJ_DLLM = AX('2602.12262'); CRISP = AX('2603.05433'); PACED = AX('2603.11178'); REOPOLD = AX('2603.11137')
KIM_DEGRADE = AX('2603.24472'); MTPD = AX('2603.23911'); OPD_SURVEY = AX('2604.00626')
SSD = AX('2604.01193'); SSD_CODE = 'https://github.com/apple/ml-ssd'; SRPO = AX('2604.02288'); RLSD = AX('2604.03128')
SDZERO = AX('2604.12002'); SDZERO_CODE = 'https://github.com/princeton-pli/Self-Distillation-Zero'
PIPLAY = AX('2604.14054'); RECOVERY = AX('2604.15794'); CALIB = AX('2604.16830'); MSD = AX('2605.02971')
POWER = AX('2605.04542'); HINDSIGHT = AX('2605.06188'); UNMASK = AX('2605.10889'); MANYFACES = AX('2605.11182')
OPSA = AX('2605.15239'); MIXSD = AX('2605.16865'); OVERVIEW = AX('2605.18141'); PREDLAW = AX('2605.30070')
SDPG = AX('2606.04036'); DIVERSITY = AX('2606.26091'); PURIFIED = AX('2607.02234'); KAUR = AX('2607.05184')
COLLAPSE_DIAG = AX('2607.10805'); PSOPSD = AX('2608.01589'); UOPSD = AX('2608.06296'); CLIPPING = AX('2609.38995')
UEMURA = AX('2610.05200'); GRAFT = AX('2610.05872'); DRIFT = AX('2610.07842'); DOES_SD = AX('2610.18613')
DOES_SD_CODE = 'https://github.com/sleepypandu/does-sd-improve-reasoning'
REALITY = AX('2610.19789'); REALITY_PAGE = 'https://aim-uofa.github.io/Self-Distillation-AgentRL/'
PI_PREDICT = AX('2610.22512'); ASD = AX('2610.38732'); RESMEM = AX('2611.00450'); AUDIT = AX('2611.16064')
CPSD = AX('2611.31932'); LOOPED = AX('2611.32452'); JOSHI = AX('2611.34579'); UNVERIFIED = AX('2611.35936')
SWITCHES = AX('2611.38946'); SWITCHES_CODE = 'https://github.com/qiangqiang-he/thinking-switches'
AUTOMAT = AX('2612.17319'); SKIPSTOP = AX('2612.25461'); TOSS = AX('2612.25962')
