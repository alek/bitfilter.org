# References for article 6.02 (training small language models on a budget), run from gen74.py via exec().
# arXiv IDs checked against the arXiv API (metadata cached in scripts/demo74_cache/arxiv_meta.json, gitignored,
# by scripts/demo74_refs_fetch.py); web pages checked for a live response and read (December 20, 2026).
TITLE = 'Training small language models on a budget: scaling laws for overtraining, data, optimizers, low precision, low-bandwidth training, adaptation and decision rules'
SUBTITLE = 'A technical survey of how models from a hundred million to fifteen billion parameters are pretrained, adapted and post-trained for between a hundred and a hundred thousand dollars: compute and memory arithmetic, inference-aware scaling laws, data filtering and synthesis, small-model recipes and speedruns, Muon and FP8 and FP4, ZeRO and DiLoCo, continued pretraining, pruning and distillation, LoRA and its limits, cheap preference optimization and RL, merging, quantization-aware training, honest evaluation, and decision models for choosing among them'
DESC = 'Article 6.02 of bitfilter: training and adapting small and local language models on a budget. 6ND, MFU, bytes per parameter, rent or own, Chinchilla, Beyond Chinchilla-optimal, Train-to-Test scaling, data-constrained scaling, FineWeb-Edu, DCLM, DataDecide, deduplication, synthetic rephrasing, SmolLM2, MobileLLM, MiniCPM, WSD, OLMo 2, Pythia, cramming, modded-nanoGPT speedrun, nanochat, autoresearch, Muon, SOAP, schedule-free, FP8, NVFP4, MXFP4, ZeRO, FSDP, GaLore, DiLoCo, INTELLECT, DeMo, continued pretraining, Minitron, Sheared LLaMA, distillation scaling laws, LoRA, QLoRA, DoRA, LoRA without regret, LIMA, s1, LIMO, DPO, ORPO, KTO, SimPO, GRPO, TinyZero, one-shot RLVR, spurious rewards, TIES, DARE, evolutionary merging, QAT, BitNet, contamination, evaluation noise.'

def AX(i): return f'https://arxiv.org/abs/{i}'
GH = lambda r: f'https://github.com/{r}'

# bitfilter
BF_STORE = '/issues/0/articles/09/'; BF_ALT = '/issues/0/articles/11/'; BF_ECON = '/issues/1/articles/11/'
BF_INFRA = '/issues/1/articles/12/'; BF_CPU = '/issues/2/articles/01/'; BF_RDMA = '/issues/2/articles/10/'
BF_PEARLS = '/issues/3/articles/03/'; BF_LIMITS = '/issues/3/articles/07/'; BF_ACCEL = '/issues/5/articles/06/'
BF_SRE = '/issues/5/articles/05/'; BF_SEARCH = '/issues/5/articles/11/'; BF_SELFD = '/issues/6/articles/01/'
BF_TS = '/issues/0/articles/10/'

# Scaling laws
KAPLAN = AX('2001.08361'); CHINCHILLA = AX('2203.15556'); SARDANA = AX('2401.00448'); BESIROGLU = AX('2404.10102')
PORIAN = AX('2406.19146'); MUENNIGHOFF = AX('2305.16264'); GADRE = AX('2403.08540'); DENSING = AX('2412.04315')
PRECISION_SL = AX('2411.04330'); T2 = AX('2604.01411'); REPEAT = AX('2610.05126'); CBS = AX('2410.21676')
SMALLBATCH = AX('2507.07101'); HAGELE = AX('2405.18392'); RIVER = AX('2410.05192'); TSA = AX('2609.25482')
MUP = AX('2203.03466'); PALM = AX('2204.02311'); LLAMA3 = AX('2407.21783'); LLAMA2 = AX('2307.09288')
# Data
FINEWEB = AX('2406.17557'); FINEWEB_EDU = 'https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu'
DCLM = AX('2406.11794'); DEDUP = AX('2107.06499'); SEMDEDUP = AX('2303.09540'); PHI1 = AX('2306.11644')
PHI3 = AX('2404.14219'); PHI4 = AX('2412.08905'); NEMOCC = AX('2412.02595'); WRAP = AX('2401.16380')
DOREMI = AX('2305.10429'); REGMIX = AX('2407.01492'); DATADECIDE = AX('2504.11393'); BEYONDWEB = AX('2508.10975')
SYNTH_STUDY = AX('2604.13977'); WILD_AI = AX('2609.40295'); TOKFILTER = AX('2601.21571'); WEBGRAPH = AX('2606.11499')
# Small-model recipes
PYTHIA = AX('2304.01373'); OLMO = AX('2402.00838'); OLMO2 = AX('2501.00656'); TINYLLAMA = AX('2401.02385')
SMOLLM2 = AX('2502.02737'); SMOLLM3 = 'https://huggingface.co/blog/smollm3'; MOBILELLM = AX('2402.14905')
MOBILELLM_R1 = AX('2509.24945'); MOBILELLM_PRO = AX('2511.06719'); MINICPM = AX('2404.06395'); NANBEIGE = AX('2512.06266')
MNN_POCKET = AX('2611.12311'); GEMMA2 = AX('2408.00118'); GEMMA3 = AX('2503.19786'); QWEN25 = AX('2412.15115')
QWEN3 = AX('2505.09388'); CRAMMING = AX('2212.14034'); FROZEN_VOCAB = AX('2610.22428'); LACY = AX('2602.12005')
OLM = AX('2607.16669'); STACKING = AX('2405.15319')
SPEEDRUN = GH('KellerJordan/modded-nanogpt'); NANOCHAT = GH('karpathy/nanochat'); LLMC = GH('karpathy/llm.c')
AUTORESEARCH = GH('karpathy/autoresearch'); AUTOHPO = AX('2603.24647'); AUTOAGENTS = AX('2605.05724')
# Optimizers
MUON_BLOG = 'https://kellerjordan.github.io/posts/muon/'; MUON_SCALE = AX('2502.16982'); MUON_PRACT = AX('2505.02222')
KIMI_K2 = AX('2507.20534'); SPECTRAL = AX('2608.25990'); SWITCH = AX('2610.22650'); AFMUON = AX('2610.01395')
SHAMPOO = AX('1802.09568'); DSHAMPOO = AX('2309.06497'); SOAP = AX('2409.11321'); SFREE = AX('2405.15682')
ALGOPERF = AX('2306.07179'); FANTASTIC = AX('2509.02046'); OPTBENCH = AX('2509.01440'); LION = AX('2302.06675')
ADAMMINI = AX('2406.16793')
# Precision
FP8FMT = AX('2209.05433'); FP8LM = AX('2310.18313'); DSV3 = AX('2412.19437'); FP8TRILLION = AX('2409.12517')
MX = AX('2310.10537'); NVFP4 = AX('2509.25149'); QUARTET = AX('2505.14669'); MXFP4_NATIVE = AX('2605.09825')
UFP4 = AX('2606.20381'); NVFP4_OUTLIERS = AX('2602.02047'); FINER = AX('2601.19026'); MPLUSADAM = AX('2607.10611')
# Memory and parallelism
ZERO = AX('1910.02054'); ZERO_OFF = AX('2101.06840'); ZERO_INF = AX('2104.07857'); FSDP = AX('2304.11277')
RECOMP = AX('2205.05198'); CHECKPOINT = AX('1604.06174'); GALORE = AX('2403.03507'); ADAM8 = AX('2110.02861')
LIGER = AX('2410.10989'); TORCHTITAN = AX('2410.06511')
# Low-bandwidth training
DILOCO = AX('2311.08105'); OPENDILOCO = AX('2407.07852'); STREAMING = AX('2501.18512'); DILOCO_SL = AX('2503.09799')
MULOCO = AX('2505.23725'); DECOUPLED = AX('2604.21428'); SNOO = AX('2510.15830'); GPA = AX('2512.17131')
NANO_DILOCO = AX('2511.13761'); INTELLECT1 = AX('2412.01152'); INTELLECT2 = AX('2505.07291'); DEMO = AX('2411.19870')
SWARM = AX('2301.11913'); PETALS = AX('2209.01188'); PULSE = AX('2602.03839')
# Reuse: continued pretraining, pruning, distillation
DONTSTOP = AX('2004.10964'); REWARM = AX('2308.04014'); CPT_SIMPLE = AX('2403.08763'); REPLAY = AX('2508.01908')
PTPP = AX('2510.23198'); MINITRON = AX('2407.14679'); MINITRON2 = AX('2408.11796'); SHEARED = AX('2310.06694')
SHORTGPT = AX('2403.03853'); DEEPER = AX('2403.17887'); PRUNE_VS = AX('2606.14150'); WHERE_BEGIN = AX('2510.07227')
DISTILL_SL = AX('2502.08606'); SCALE_REASON = AX('2509.22193')
# Adaptation
LORA = AX('2106.09685'); QLORA = AX('2305.14314'); DORA = AX('2402.09353'); LORAPLUS = AX('2402.12354')
PISSA = AX('2404.02948'); RSLORA = AX('2312.03732'); VERA = AX('2310.11454'); LOFTQ = AX('2310.08659')
RELORA = AX('2307.05695'); LISA = AX('2403.17919'); INTRINSIC = AX('2012.13255'); LLLF = AX('2405.09673')
LORA_REGRET = 'https://thinkingmachines.ai/blog/lora/'; LORA_THEORY = AX('2605.19018'); PROCEDURAL = AX('2607.21612')
OAD = AX('2612.03595'); INTRUDER = AX('2607.23711'); LORA_SLOW = AX('2507.08833'); LORA_BITS = AX('2607.21351')
# Post-training
LIMA = AX('2305.11206'); S1 = AX('2501.19393'); LIMO = AX('2502.03387'); TULU3 = AX('2411.15124')
SELFINSTRUCT = AX('2212.10560'); ORCA = AX('2306.02707'); OPENTHOUGHTS = AX('2506.04178')
DPO = AX('2305.18290'); IPO = AX('2310.12036'); KTO = AX('2402.01306'); ORPO = AX('2403.07691'); SIMPO = AX('2405.14734')
ZEPHYR = AX('2310.16944'); GRPO = AX('2402.03300'); R1 = AX('2501.12948'); TINYZERO = GH('Jiayi-Pan/TinyZero')
SMALL_RL = AX('2503.16219'); SIMPLERL = AX('2503.18892'); ONESHOT = AX('2504.20571'); SPURIOUS = AX('2506.10947')
YUE = AX('2504.13837'); GRPO_SLM = AX('2609.39321'); SKYT1 = 'https://novasky-ai.github.io/posts/sky-t1/'
OPENR1 = GH('huggingface/open-r1')
# Merging
SOUPS = AX('2203.05482'); TASKARITH = AX('2212.04089'); TIES = AX('2306.01708'); DARE = AX('2311.03099')
EVOMERGE = AX('2403.13187'); MERGEKIT = AX('2403.13257'); MERGE_SL = AX('2509.24244'); MERGE_SURVEY = AX('2603.09938')
# Quantization for deployment
GPTQ = AX('2210.17323'); AWQ = AX('2306.00978'); QUAROT = AX('2404.00456'); SPINQUANT = AX('2405.16406')
LLMQAT = AX('2305.17888'); EQAT = AX('2407.11062'); BITNET = AX('2402.17764'); BITNET2B = AX('2504.12285')
QAD = AX('2601.20088'); ONLINEQAT = AX('2610.09346'); QAH = AX('2608.20953'); QINFLATE = AX('2606.25519')
# Evaluation, energy
CONTAM_SURVEY = AX('2406.04244'); GSM1K = AX('2405.00332'); CONTAM_GEN = AX('2601.04301'); VARIANCE = AX('2406.10229')
SIGNAL_NOISE = AX('2508.13144'); SOBER = AX('2504.07086'); LB_ILLUSION = AX('2504.20879'); SC_HURTS = AX('2611.11201')
STRUBELL = AX('1906.02243'); POWER_HUNGRY = AX('2311.16863'); OLMO_ENV = AX('2503.05804')
# Tools (open source, cited for what they implement)
MLX = GH('ml-explore/mlx'); TORCHTUNE = GH('pytorch/torchtune'); UNSLOTH = GH('unslothai/unsloth')
