# References for article 7.06 (matrix multiplication: algorithms, hardware, theory), run from gen91.py via exec().
# arXiv identifiers were checked against the arXiv API, DOIs against Crossref, and every other URL was fetched on
# December 26, 2026 (scripts/demo91_linkcheck.py).
TITLE = 'Matrix multiplication in 2026: Strassen to ω = 9/4, bilinear rank and machine-found schemes, the laser method and its barriers, numerical stability, kernels on CPUs, GPUs and matrix units, low precision and FP64 emulation, and when faster algorithms pay'
SUBTITLE = 'A survey of the most studied computation in numerical computing: what is being counted, how Strassen-like algorithms work and where they come from, the asymptotic theory from Schönhage and Coppersmith–Winograd to the 2026 proofs that the exponent is exactly 9/4 for arithmetic circuits, the error analysis of fast algorithms, the communication bounds and kernel anatomy that make the cubic algorithm win on real machines, matrix units and tensor cores, block-scaled formats and integer emulation of double precision, and a guide to when anything other than a blocked n³ kernel is worth it'
DESC = 'Article 7.06 of bitfilter: matrix multiplication, December 2026. The bilinear model and the matrix multiplication tensor; Strassen and Winograd, small-format schemes (Laderman, AlphaTensor, flip graphs, the 4x4:48 rational scheme); border rank, Schönhage, the laser method, the race to 2.371 and its barriers; the 2026 upper and lower bounds that make ω = 9/4 for arithmetic circuits and the rectangular formula; error bounds and stability; roofline, Hong–Kung and communication lower bounds; Goto/BLIS kernels, CPU matrix units, GPU tensor cores, CUTLASS, Triton, split-K and Stream-K; low precision, block scaling, the Ozaki scheme; Strassen in practice; approximate multiplication; and a demonstration on an Apple M4.'

def AX(i): return f'https://arxiv.org/abs/{i}'
def DOI(d): return f'https://doi.org/{d}'
BLOG = 'https://blog.computationalcomplexity.org/'
OAIP = 'https://github.com/openai/math/blob/main/preprints/'

# bitfilter (checked against scripts/articles.json titles on December 26, 2026)
BF_CPU = '/issues/2/articles/01/'          # 2.01 CPUs for AI training and inference
BF_GPUCH = '/issues/2/articles/02/'        # 2.02 Challenges in GPU computing
BF_GPU = '/issues/3/articles/03/'          # 3.03 GPU programming pearls for AI
BF_INFRA = '/issues/1/articles/12/'        # 1.12 Large-scale AI training and inference infrastructure
BF_ACCEL = '/issues/5/articles/06/'        # 5.06 AI accelerators, quantitatively
BF_FORMAL = '/issues/6/articles/03/'       # 6.03 Formal methods for the age of generated code
BF_WASM = '/issues/7/articles/02/'         # 7.02 WebAssembly from the inside, 2026
BF_CC = '/issues/7/articles/03/'           # 7.03 Computational complexity after the 2026 proofs
BF_MATH = '/issues/5/articles/12/'         # 5.12 Human and AI proofs of the classic open problems
BF_LEAN = '/issues/1/articles/01/'         # 1.01 Formal theorem proving in Lean
BF_SMALL = '/issues/6/articles/02/'        # 6.02 Training small language models on a budget

# Foundations and the bilinear model
STRASSEN69 = DOI('10.1007/BF02165411')
WINOGRAD71 = DOI('10.1016/0024-3795(71)90009-7')
HOPCROFT_KERR = DOI('10.1137/0120004')
LADERMAN = DOI('10.1090/S0002-9904-1976-13988-2')
PAN78 = DOI('10.1109/SFCS.1978.34')
PAN84 = DOI('10.1137/1026076')
BINI79 = DOI('10.1016/0020-0190(79)90113-3')
BINI80 = DOI('10.1007/BF02575865')
SCHONHAGE = DOI('10.1137/0210032')
STRASSEN73 = DOI('10.1515/crll.1973.264.184')
STRASSEN86 = DOI('10.1109/SFCS.1986.52')
STRASSEN87 = DOI('10.1515/crll.1987.375-376.406')
STRASSEN88 = DOI('10.1515/crll.1988.384.102')
CW90 = DOI('10.1016/S0747-7171(08)80013-2')
COPPERSMITH82 = DOI('10.1137/0211037')
DAVIE_STOTHERS = DOI('10.1017/S0308210511001648')
VW12 = DOI('10.1145/2213977.2214056')
LEGALL14 = AX('1401.7714')
AVW_LASER = AX('2010.05846')
DWZ = AX('2210.10173')
VXXZ = AX('2307.07970')
ADVXXZ = AX('2404.16349')
DUPONT = AX('2608.16884')
AFL = AX('1411.5414')
AVW_LIMITS = AX('1810.08671')
AVW_FURTHER = AX('1712.07246')
CU03 = AX('math/0307321')
CKSU05 = AX('math/0511460')
ELLENBERG = AX('1605.09223')
BCCG = AX('1605.06702')
LEGALL_URRUTIA = AX('1708.05622')
CVZ = DOI('10.1090/jams/996')
QUANTA24 = 'https://www.quantamagazine.org/new-breakthrough-brings-matrix-multiplication-closer-to-ideal-20240307/'

# Lower bounds
BLASER99 = DOI('10.1109/SFFCS.1999.814576')
BLASER03 = DOI('10.1016/S0885-064X(02)00007-9')
LANDSBERG_OTTAVIANI = AX('1112.6007')
LANDSBERG_MICHALEK = AX('1608.07486')
LOVITZ = AX('2610.08504')
RAZ03 = DOI('10.1137/S0097539702402147')
GPT6_LB = AX('2609.14393')

# Small formats and machine search
ALPHATENSOR = DOI('10.1038/s41586-022-05172-4')
ALPHATENSOR_GH = 'https://github.com/google-deepmind/alphatensor'
FLIPS = AX('2212.01175')
FLIPS_SYM = AX('2502.04514')
FLIPS_GH = 'https://github.com/jakobmoosbauer/flips'
HEULE = AX('1903.11391')
ALPHAEVOLVE = AX('2506.13131')
DPS48 = AX('2506.13242')
DPS48_ACC = AX('2603.18699')
PERMINOV = AX('2603.02398')
PERMINOV_TERN = AX('2511.20317')
PERMINOV58 = AX('2512.21980')
PERMINOV_GH = 'https://github.com/dronperminov/FastMatrixMultiplication'
FMM = 'https://fmm.univ-lille.fr/'
FMM444 = 'https://fmm.univ-lille.fr/4x4x4.html'
SMIRNOV = DOI('10.1134/S0965542513120129')

# 2026 results (OpenAI preprints, human expositions)
OMEGA94_UP = OAIP + 'Matrix-Multiplication-Nine-Fourths-October-2-2026/paper.pdf'
OMEGA2258 = OAIP + 'Complex-Matrix-Multiplication-Below-2.258-and-Rectangular-Bounds-September-24-2026/Complex-Matrix-Multiplication-Below-2.258-and-Rectangular-Bounds-September-24-2026.pdf'
STAGGERED = OAIP + 'Staggered-extraction-for-exact-matrix-multiplication-over-every-field-September-24-2026/Staggered-extraction-for-exact-matrix-multiplication-over-every-field-September-24-2026.pdf'
OMEGA94_TIGHT = OAIP + 'The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/README.md'
OMEGA94_TIGHT_PDF = OAIP + 'The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf'
TENSOR_GEOM = OAIP + 'Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf'
LEAN_SCOPE = 'https://github.com/openai/math/blob/main/lean/docs/107.md'
OMEGA94_EXPO = AX('2611.09716')
AVZ = AX('2610.30054')
LU = AX('2610.18914')
ZHOU_SPEC = AX('2611.38525')
OMEGA_REFLECT = BLOG + '2026/11/reflections-on-lower-bound-on-matrix.html'
OMEGA_PLAUSIBLE = BLOG + '2026/10/when-is-it-plausible-that-result-is.html'
WEIS = 'https://github.com/danielweis/list-distinctness-circuits'
AVW_3SUM = AX('2610.06783')

# Numerics
HIGHAM90 = DOI('10.1145/98267.98290')
HIGHAM3M = DOI('10.1137/0613043')
DDHK = AX('math/0603207')
BBDLS = AX('1507.00687')
BLAS_GRADE = AX('2609.12307')
TRI_INV = AX('2611.31030')
DEEPSEEK_V3 = AX('2412.19437')

# Communication
HONG_KUNG = DOI('10.1145/800076.802486')
ITT = DOI('10.1016/j.jpdc.2004.03.021')
BDHS_LA = AX('0905.2485')
BDHS_FAST = DOI('10.1145/2395116.2395121')
CAPS = AX('1202.3173')
SOLOMONIK = DOI('10.1007/978-3-642-23397-5_10')
SUMMA = DOI('10.1002/(SICI)1096-9128(199704)9:4<255::AID-CPE250>3.0.CO;2-2')
COSMA = AX('1908.09606')
MEGATRON = AX('1909.08053')
FRIGO = DOI('10.1109/SFFCS.1999.814600')

# Kernels and hardware
GOTO = DOI('10.1145/1356052.1356053')
BLIS = DOI('10.1145/2764454')
BLIS_ANALYTIC = DOI('10.1145/2925987')
BLIS_GH = 'https://github.com/flame/blis'
OPENBLAS_GH = 'https://github.com/OpenMathLib/OpenBLAS'
ROOFLINE = DOI('10.1145/1498765.1498785')
HOROWITZ = DOI('10.1109/ISSCC.2014.6757323')
JENA_SME = 'https://scalable.uni-jena.de/opt/sme/'
SME_DEMYST = AX('2512.21473')
APPLE_HPC = AX('2502.05317')
M4_SME_GH = 'https://github.com/tzakharko/m4-sme-exploration'
CORSIX_AMX = 'https://github.com/corsix/amx'
TPU17 = AX('1704.04760')
CUTLASS_GH = 'https://github.com/NVIDIA/cutlass'
PTX = 'https://docs.nvidia.com/cuda/parallel-thread-execution/'
HOPPER_BLOG = 'https://developer.nvidia.com/blog/nvidia-hopper-architecture-in-depth/'
TRITON = DOI('10.1145/3315508.3329973')
TRITON_TUT = 'https://triton-lang.org/main/getting-started/tutorials/03-matrix-multiplication.html'
THUNDERKITTENS = AX('2410.20399')
DEEPGEMM_GH = 'https://github.com/deepseek-ai/DeepGEMM'
STREAMK = AX('2301.03598')
STRASSEN_RELOADED = DOI('10.1109/SC.2016.58')
BENSON_BALLARD = AX('1409.2908')

# Low precision, sparsity, emulation
FP8 = AX('2209.05433')
MX = AX('2310.10537')
NVFP4_BLOG = 'https://developer.nvidia.com/blog/introducing-nvfp4-for-efficient-and-accurate-low-precision-inference/'
SPARSE24 = AX('2104.08378')
MEGABLOCKS = AX('2211.15841')
OZAKI12 = DOI('10.1007/s11075-011-9478-1')
OZAKI2 = AX('2504.08009')
UCHINO = AX('2508.03984')
MUKUNOKI = AX('2508.00441')
ADP = AX('2511.13778')
OZAKI2_FP8 = AX('2603.10634')
HOEFLER_OZ = AX('2609.37693')
CUBLAS_EMU = 'https://developer.nvidia.com/blog/unlocking-tensor-core-performance-with-floating-point-emulation-in-cublas/'
CUBLAS_EMU2 = 'https://developer.nvidia.com/blog/faster-scientific-simulations-with-new-fp64-algorithms-in-nvidia-cublas/'

# Approximate and multiplication-free
DKM = DOI('10.1137/S0097539704442684')
MADDNESS = AX('2106.10860')
MATMULFREE = AX('2406.02528')
BITNET = AX('2402.17764')
GALACTIC = 'https://en.wikipedia.org/wiki/Galactic_algorithm'
WIKI_MM = 'https://en.wikipedia.org/wiki/Computational_complexity_of_matrix_multiplication'
