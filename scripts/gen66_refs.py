# References for article 5.06 (AI accelerators, quantitatively), run from gen66.py via exec().
# DOIs checked against Crossref, arXiv IDs against arXiv, web pages for a live page (December 17, 2026).
# Specifications come from vendor documentation and papers; performance claims are reported as claims.
TITLE = 'AI accelerators, quantitatively: GPUs, TPUs, systolic arrays, dataflow, wafer-scale and SRAM machines, hyperscaler silicon and hardware outside the US'
SUBTITLE = 'A computer-architecture survey of the chips that run machine learning in 2026, in the manner of Hennessy and Patterson: systolic arrays and dataflow taxonomies, the TPU line from v1 to Ironwood, NVIDIA and AMD GPUs as measured by microbenchmarks, chiplets, Gaudi, Trainium, MTIA and Maia, Cerebras, Groq, SambaNova, Graphcore and Tenstorrent, analog, in-memory and photonic computing, Huawei Ascend and the Chinese, Japanese, Korean and European chips, export-control metrics, rooflines, decode throughput, power, density, cost and the software that decides which chip wins'
DESC = 'Article 5.06 of bitfilter: AI accelerators compared quantitatively. Kung\'s systolic arrays, Eyeriss and the dataflow taxonomy, Timeloop, Accelergy, MAESTRO, SCALE-Sim and Gemmini, the DianNao family, TPU v1, v2/v3, v4i and its ten lessons, TPU v4 and optical circuit switches, v5p, Trillium and Ironwood, NVIDIA Volta to Blackwell through microbenchmarks, tensor cores, TMA and NVLink, AMD MI300 chiplets, MI300A, MI355X, Intel Ponte Vecchio and Gaudi 3, AWS Trainium, Meta MTIA, Microsoft Maia, Cerebras wafer-scale engines, the Groq tensor streaming processor, SambaNova SN40L, Graphcore IPU, Tenstorrent, Esperanto, FuriosaAI RNGD, IBM analog and NorthPole, photonic accelerators, Huawei Ascend and CloudMatrix384, Kunlun, Hanguang, Biren, MN-Core, A64FX, export-control TPP and performance density, roofline and ridge points, a decode model, Amdahl\'s law for vector units, Horowitz energies, TCO, MLPerf, microscaling formats and the software stack.'

# Internal
BF_INFRA = '/issues/1/articles/12/'; BF_GPU = '/issues/2/articles/02/'; BF_GENRET = '/issues/2/articles/08/'
BF_RDMA = '/issues/2/articles/10/'; BF_KVSEC = '/issues/3/articles/02/'; BF_PEARLS = '/issues/3/articles/03/'
BF_CONT = '/issues/3/articles/06/'; BF_LIMITS = '/issues/3/articles/07/'; BF_SRE = '/issues/5/articles/05/'

# Method and limits
HP_GOLDEN = '10.1145/3282307'; ROOFLINE = '10.1145/1498765.1498785'; DARK = '10.1145/2000064.2000108'
HOROWITZ = '10.1109/ISSCC.2014.6757323'; ROOM_TOP = '10.1126/science.aam9744'; MEMWALL = '2403.14123'
MEMGAP = '2503.08311'; LOTTERY = '2009.06489'

# Systolic arrays and dataflow
KUNG = '10.1109/MC.1982.1653825'; EYERISS = '10.1109/ISCA.2016.40'; EYERISS_JSSC = '10.1109/JSSC.2016.2616357'
EYERISS2 = '1807.07928'; SZE = '10.1109/JPROC.2017.2761740'; TIMELOOP = '10.1109/ISPASS.2019.00042'
ACCELERGY = '10.1109/ICCAD45719.2019.8942149'; MAESTRO = '10.1145/3352460.3358252'; GEMMINI = '10.1109/DAC18074.2021.9586216'
SCALESIM = '1811.02883'; DIANNAO = '10.1145/2541940.2541967'; DADIANNAO = '10.1109/MICRO.2014.58'
SHIDIANNAO = '10.1145/2749469.2750389'
TIMELOOP_GH = 'https://github.com/NVlabs/timeloop'; MAESTRO_GH = 'https://github.com/maestro-project/maestro'
SCALESIM_GH = 'https://github.com/ARM-software/SCALE-Sim'; GEMMINI_GH = 'https://github.com/ucb-bar/gemmini'

# Google TPU
TPU1 = '10.1145/3079856.3080246'; TPU23 = '10.1145/3360307'; TPU_TEN = '10.1109/ISCA52012.2021.00010'
TPU4 = '10.1145/3579371.3589350'; IRONWOOD_HC = '10.1109/HCS66204.2025.11154400'; APOLLO = '2208.10041'
JUPITER_NET = '10.1145/3544216.3544265'
TPU_V5P = 'https://cloud.google.com/tpu/docs/v5p'; TPU_V5E = 'https://cloud.google.com/tpu/docs/v5e'
TPU_V6E = 'https://cloud.google.com/tpu/docs/v6e'; TPU_7X = 'https://cloud.google.com/tpu/docs/tpu7x'
TPU_ARCH = 'https://cloud.google.com/tpu/docs/system-architecture-tpu-vm'

# NVIDIA
VOLTA_D = '1804.06826'; TURING_D = '1903.07486'; AMPERE_D = '2208.11174'; HOPPER_D = '2402.13499'; BW_D = '2512.02189'
VOLTA_M = '10.1109/MM.2018.022071134'; A100_M = '10.1109/MM.2021.3061394'; H100_M = '10.1109/MM.2023.3256796'
BW_HC = '10.1109/HCS61935.2024.10665247'; NVLINK_EVAL = '1903.04611'; SPARSE24 = '2104.08378'
H100 = 'https://www.nvidia.com/en-us/data-center/h100/'; H200 = 'https://www.nvidia.com/en-us/data-center/h200/'
GB200 = 'https://www.nvidia.com/en-us/data-center/gb200-nvl72/'; GB300 = 'https://www.nvidia.com/en-us/data-center/gb300-nvl72/'
HOPPER_BLOG = 'https://developer.nvidia.com/blog/nvidia-hopper-architecture-in-depth/'
LPX = 'https://developer.nvidia.com/blog/inside-nvidia-groq-3-lpx-the-low-latency-inference-accelerator-for-the-nvidia-vera-rubin-platform/'
CUTLASS = 'https://github.com/NVIDIA/cutlass'

# AMD and Intel
MI300_ISSCC = '10.1109/ISSCC49657.2024.10454441'; MI300_ISCA = '10.1109/ISCA59077.2024.00068'; MI300X_M = '10.1109/MM.2025.3552324'
AMD_CHIPLET = '10.1109/ISCA52012.2021.00014'; FRONTIER = '10.1145/3581784.3607089'; MI300X_PERF = '2510.27583'
MI300X = 'https://www.amd.com/en/products/accelerators/instinct/mi300/mi300x.html'
MI355X = 'https://www.amd.com/en/products/accelerators/instinct/mi350/mi355x.html'
CDNA3_WP = 'https://www.amd.com/content/dam/amd/en/documents/instinct-tech-docs/white-papers/amd-cdna-3-white-paper.pdf'
CDNA4_WP = 'https://www.amd.com/content/dam/amd/en/documents/instinct-tech-docs/white-papers/amd-cdna-4-architecture-whitepaper.pdf'
CC_MI300X = 'https://chipsandcheese.com/p/testing-amds-giant-mi300x'; CC_CDNA3 = 'https://chipsandcheese.com/p/amds-cdna-3-compute-architecture'
META_AMD = '2610.22230'; ROCM = 'https://github.com/ROCm/ROCm'
PVC_HC = '10.1109/HCS55958.2022.9895631'; GAUDI3_WP = 'https://cdrdv2-public.intel.com/817486/gaudi-3-ai-accelerator-white-paper.pdf'
GAUDI_BENCH = '2309.16976'; GAUDI_FP8 = '2503.09975'

# Hyperscalers
TRN1 = 'https://awsdocs-neuron.readthedocs-hosted.com/en/latest/about-neuron/arch/neuron-hardware/trainium.html'
TRN2 = 'https://awsdocs-neuron.readthedocs-hosted.com/en/latest/about-neuron/arch/neuron-hardware/trainium2.html'
TRN3 = 'https://awsdocs-neuron.readthedocs-hosted.com/en/latest/about-neuron/arch/neuron-hardware/trainium3.html'
INF2 = 'https://awsdocs-neuron.readthedocs-hosted.com/en/latest/about-neuron/arch/neuron-hardware/inferentia2.html'
HLAT = '2404.10630'
MTIA1 = '10.1145/3579371.3589348'; MTIA300 = '10.1109/ISCA66397.2026.00085'
MTIA_BLOG = 'https://ai.meta.com/blog/next-generation-meta-training-inference-accelerator-AI-MTIA/'
MAIA100 = '10.1109/HCS61935.2024.10665248'; MAIA200 = 'https://blogs.microsoft.com/blog/2026/01/26/maia-200-the-ai-accelerator-built-for-inference/'
DOJO_HC = '10.1109/HCS55958.2022.9895625'; TTPOE = '10.1109/HCS61935.2024.10664947'

# Dataflow, wafer-scale, SRAM, RISC-V
CEREBRAS_M = '10.1109/MM.2023.3256384'; CEREBRAS_HC23 = '10.1109/HCS59251.2023.10254700'; CEREBRAS_HC24 = '10.1109/HCS61935.2024.10664673'
CEREBRAS_LLM = '2409.00287'; STENCIL = '2010.03660'; CEREBRAS_CHIP = 'https://www.cerebras.ai/chip'
CEREBRAS_CS3 = 'https://www.cerebras.ai/blog/cerebras-cs-3-vs-nvidia-b200-2024-ai-accelerators-compared'
GROQ20 = '10.1109/ISCA45697.2020.00023'; GROQ22 = '10.1145/3470496.3527405'; GROQ_PLATFORM = 'https://groq.com/platform'
PLASTICINE = '10.1145/3079856.3080256'; SN40L = '2405.07518'; SN40L_HC = '10.1109/HCS61935.2024.10664717'
IPU_D = '1912.03413'; TT_HC = '10.1109/HCS61935.2024.10664810'; TT_EVAL = '10.1109/HIPCW66559.2025.00025'
TT_HPEC = '10.1109/HPEC72120.2026.11802099'; TTMETAL = 'https://github.com/tenstorrent/tt-metal'
ESPERANTO = '10.1109/MM.2022.3140674'; SNITCH = '2002.10143'
RNGD_M = '10.1109/MM.2025.3551880'; RNGD_ISSCC = '10.1109/ISSCC49661.2025.10904727'; RNGD = 'https://furiosa.ai/rngd'
REBELLIONS = 'https://rebellions.ai/'; ETCHED = 'https://www.etched.com/'

# Beyond digital CMOS
ANALOG = '10.1038/s41586-023-06337-5'; PCM64 = '10.1038/s41928-023-01010-1'; NORTHPOLE = '10.1109/ISSCC49657.2024.10454451'
PHOTON_LM = '10.1038/s41586-025-08854-x'; PHOTON_LI = '10.1038/s41586-025-08786-6'
PASSAGE = 'https://lightmatter.co/products/passage/'; DMATRIX = 'https://www.d-matrix.ai/'

# Outside the US
ASCEND_HPCA = '10.1109/HPCA51647.2021.00071'; DAVINCI_HC = '10.1109/HOTCHIPS.2019.8875654'; CLOUDMATRIX = '2506.12708'
HUAWEI_KEY = 'https://www.huawei.com/en/news/2025/9/hc-xu-keynote-speech'
KUNLUN_HC = '10.1109/HCS49909.2020.9220641'; KUNLUN_ISSCC = '10.1109/ISSCC42613.2021.9366056'; HANGUANG = '10.1109/HCS49909.2020.9220619'
BR100 = '10.1109/HCS55958.2022.9895604'; CAMBRICON = 'https://www.cambricon.com/'; MTHREADS = 'https://www.mthreads.com/'
BIREN = 'https://www.birentech.com/'; STEP3 = '2507.19427'
MNCORE2 = '10.1109/HCS61935.2024.10664802'; PFN_CHIPS = 'https://www.preferred.jp/en/business/chips'; A64FX = '10.1109/SC41405.2020.00051'
EPI = 'https://www.european-processor-initiative.eu/'; SIPEARL = 'https://sipearl.com/'
FR2022 = 'https://www.federalregister.gov/documents/2022/10/13/2022-21658/implementation-of-additional-export-controls-certain-advanced-computing-and-semiconductor-manufacturing'
FR2023 = 'https://www.federalregister.gov/documents/2023/10/25/2023-23055/implementation-of-additional-export-controls-certain-advanced-computing-items-supercomputer-and-semiconductor'

# Measurement, cost, software
TOP500 = 'https://www.top500.org/lists/top500/2026/11/'; GREEN500 = 'https://www.top500.org/lists/green500/2026/11/'
EPOCH_HW = 'https://epoch.ai/data/machine-learning-hardware'; EPOCH_PRICE = 'https://epoch.ai/blog/trends-in-gpu-price-performance'
EPOCH_EFF = 'https://epoch.ai/data-insights/ml-hardware-energy-efficiency'
SEMI_TCO = 'https://newsletter.semianalysis.com/p/h100-vs-gb200-nvl72-training-benchmarks'
CHIPLET_ACT = '2203.12268'; LLMCOMPASS = '2312.03134'
MLPERF_T = '1910.01500'; MLPERF_I = '1911.02549'
MLC_TRAIN = 'https://mlcommons.org/benchmarks/training/'; MLC_INF = 'https://mlcommons.org/benchmarks/inference-datacenter/'
MX = '2310.10537'; FP8 = '2209.05433'; OCP_MX = 'https://www.opencompute.org/documents/ocp-microscaling-formats-mx-v1-0-spec-final-pdf'
TRITON = '10.1145/3315508.3329973'; TVM = '1802.04799'; MLIR = '2002.11054'
TRITON_GH = 'https://github.com/triton-lang/triton'; XLA = 'https://github.com/openxla/xla'
UALINK = 'https://ualinkconsortium.org/'; UEC = 'https://www.ultraethernet.org/'
