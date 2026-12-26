# References for article 7.07 (GPU security), run from gen92.py via exec().
# arXiv identifiers were checked against the arXiv API, DOIs against Crossref, and every other URL was fetched on
# December 26, 2026 (scripts/demo92_linkcheck.py). No exploit code, proof-of-concept repository or attack tooling is
# linked: papers are cited by their publisher or conference page, incidents by advisories, NVD and vendor posts.
TITLE = 'GPU security in 2026: what CPUs learned and GPUs skipped, memory-unsafe kernels, leftover memory, side channels, Rowhammer in GDDR, drivers and container toolkits, shared and confidential GPUs, and what it costs to catch up'
SUBTITLE = 'A defender\'s survey of the gap between the protections a modern CPU takes for granted and what a GPU provides: the CPU mitigation stack, the GPU execution and memory model, the 2015–2026 research on buffer overflows and code reuse inside kernels, uninitialized memory and registers, side and covert channels from browsers to NVLink, the 2025–2026 Rowhammer attacks that reach the host through GPU page tables, the drivers and toolkits that attackers actually exploit, MIG, MPS and confidential computing, measured costs of the missing defenses, and where hardware and policy are going'
DESC = 'Article 7.07 of bitfilter: GPU security, December 2026. CPU baseline (NX, ASLR, canaries, CET and GCS shadow stacks, BTI/IBT, PAC, MTE, CHERI, IOMMU, Spectre mitigations, TEEs); GPU execution and memory model; buffer overflows and ROP in CUDA, GHost in the Shell, sanitizers and hardware memory safety (GPUShield, LMI, GPUArmor, IMT, CHERI-SIMT); LeftoverLocals, uninitialized registers and allocator reuse; side and covert channels (GPU.zip, Hot Pixels, TunneLs, NVBleed); GPUHammer, GDDRHammer, GeForge, GPUBreach, GPUThor; driver and toolkit vulnerabilities, KEV and NVD analysis; MIG, MPS, confidential computing on Hopper, Blackwell and Rubin; model-weight security and chip governance; measurements on an Apple M4.'

def AX(i): return f'https://arxiv.org/abs/{i}'
def DOI(d): return f'https://doi.org/{d}'
def NVD(c): return f'https://nvd.nist.gov/vuln/detail/{c}'

# bitfilter (checked against scripts/articles.json titles on December 26, 2026)
BF_STACK = '/issues/0/articles/12/'        # 0.12 Stack buffer overflows in 2025 and 2026
BF_INFRA = '/issues/1/articles/12/'        # 1.12 Large-scale AI training and inference infrastructure
BF_CPU = '/issues/2/articles/01/'          # 2.01 CPUs for AI training and inference
BF_GPUCH = '/issues/2/articles/02/'        # 2.02 Challenges in GPU computing
BF_PHRACK = '/issues/2/articles/09/'       # 2.09 Phrack 73
BF_RDMA = '/issues/2/articles/10/'         # 2.10 RDMA, kernel bypass and KV-cache stores
BF_KVSEC = '/issues/3/articles/02/'        # 3.02 KV-cache security
BF_GPU = '/issues/3/articles/03/'          # 3.03 GPU programming pearls for AI
BF_CONT = '/issues/3/articles/06/'         # 3.06 Containers, microVMs and unikernels on GPU clouds
BF_RUST = '/issues/4/articles/01/'         # 4.01 Rust in depth
BF_ACCEL = '/issues/5/articles/06/'        # 5.06 AI accelerators, quantitatively
BF_CYBER = '/issues/6/articles/11/'        # 6.11 The state of cybersecurity at the end of 2026
BF_WASM = '/issues/7/articles/02/'         # 7.02 WebAssembly from the inside, 2026
BF_MATMUL = '/issues/7/articles/06/'       # 7.06 Matrix multiplication in 2026

# CPU baseline
SPECTRE = AX('1801.01203')
RETPOLINE = 'https://support.google.com/faqs/answer/7625886'
SHSTK = 'https://docs.kernel.org/arch/x86/shstk.html'
GCS = 'https://docs.kernel.org/arch/arm64/gcs.html'
PACMAN = DOI('10.1145/3470496.3527429')
TIKTAG = DOI('10.1109/sp61157.2025.00039')
MTE_ANDROID = 'https://source.android.com/docs/security/test/memory-safety/arm-mte'
APPLE_MIE = 'https://security.apple.com/blog/memory-integrity-enforcement/'
CHERI_ISA = 'https://www.cl.cam.ac.uk/techreports/UCAM-CL-TR-987.html'

# Memory safety inside GPU kernels
MIELE = DOI('10.1007/s11416-015-0251-1')
GUO24 = 'https://www.usenix.org/conference/usenixsecurity24/presentation/guo-yanan'
WOULDA = DOI('10.1145/3722041.3723099')
WARPGUARD = AX('2606.11871')
GHOST = DOI('10.1109/sp63933.2026.00047')
SANITIZER = 'https://docs.nvidia.com/compute-sanitizer/ComputeSanitizer/index.html'
CUCATCH = DOI('10.1145/3591225')
CUSAFE = 'https://cse.sustech.edu.cn/faculty/~zhangfw/paper/cusafe-usenixsecurity26.pdf'
GMSBENCH = AX('2609.08871')
GPUSHIELD = DOI('10.1145/3470496.3527420')
LMI = DOI('10.1109/hpca61900.2025.00122')
GPUARMOR = DOI('10.1145/3815783')
GPUARMOR_AX = AX('2502.17780')
IMT = DOI('10.1145/3579371.3589102')
CHERI_SIMT = DOI('10.1145/3760250.3762234')
CHERI_SIMT_TR = 'https://www.cl.cam.ac.uk/techreports/UCAM-CL-TR-997.html'
SIMTIGHT = 'https://github.com/CTSRD-CHERI/SIMTight'
CHERI_ACCEL = DOI('10.1145/3695053.3731062')
CHERI_DRIVERS = DOI('10.1145/3719027.3765036')
FUTHARK_BOUNDS = DOI('10.1007/s10766-021-00703-4')
GANARY = DOI('10.1145/3829441.3829463')

# Leftover memory
LEE14 = DOI('10.1109/sp.2014.9')
CUDALEAKS = DOI('10.1145/2801153')
ZHOU17 = DOI('10.1515/popets-2017-0016')
LEFTOVER_BLOG = 'https://blog.trailofbits.com/2024/01/16/leftoverlocals-listening-to-llm-responses-through-leaked-gpu-local-memory/'
LEFTOVER = AX('2401.16603')
LEFTOVER_CERT = 'https://kb.cert.org/vuls/id/446598'
WHISPER = DOI('10.1109/eurosp60621.2024.00026')
VLLM_CVE = NVD('CVE-2026-53923')

# Side and covert channels
COVERT17 = DOI('10.1145/3123939.3124538')
RENDERED = DOI('10.1145/3243734.3243831')
LEAKYDNN = DOI('10.1109/dsn48063.2020.00031')
DEEPSNIFFER = DOI('10.1145/3373376.3378460')
HERMES = 'https://www.usenix.org/conference/usenixsecurity21/presentation/zhu'
GPUZIP = DOI('10.1109/sp54263.2024.00084')
GPUZIP_SITE = 'https://www.hertzbleed.com/gpu.zip/'
HOTPIXELS = AX('2305.12784')
WEBGPUSPY = DOI('10.1145/3634737.3637648')
DRIVEBY = DOI('10.1145/3634737.3656283')
SMARTPHONE = DOI('10.1145/3503222.3507757')
TUNNELS = DOI('10.1145/3576915.3616672')
INVCMP = 'https://www.usenix.org/conference/usenixsecurity24/presentation/zhang-zhenkai'
SPYBOX = DOI('10.1145/3579371.3589080')
NVBLEED = DOI('10.1145/3830454.3832603')
LOCKEDDOWN = DOI('10.1109/eurosp53844.2022.00025')
TIMING_LLM = AX('2410.17175')
KVLEAK = DOI('10.14722/ndss.2025.241772')

# Rowhammer and faults
GPWN = DOI('10.1109/sp.2018.00022')
TBD = AX('1906.01017')
GPUHAMMER = 'https://www.usenix.org/conference/usenixsecurity25/presentation/lin-shaopeng'
GPUHAMMER_AX = AX('2507.08166')
GPUHAMMER_NEWS = 'https://thehackernews.com/2025/07/gpuhammer-new-rowhammer-attack-variant.html'
AMD_GPUHAMMER = 'https://www.amd.com/en/resources/product-security/bulletin/amd-sb-7049.html'
GDDRHAMMER = DOI('10.1109/sp63933.2026.00228')
GEFORGE = DOI('10.1109/sp63933.2026.00230')
GPUBREACH = AX('2605.03812')
GPUBREACH_DOI = DOI('10.1109/sp63933.2026.00177')
GPUTHOR = AX('2609.16546')
GPUTHOR_DOI = DOI('10.1145/3830454.3846620')
GPUTHOR_NEWS = 'https://thehackernews.com/2026/08/gputhor-rowhammer-defeats-ecc-on-nvidia.html'

# Drivers, firmware, toolkits, browsers
MALI_RECORD = 'https://therecord.media/arm-qualcomm-warn-gpu-drivers-exploited'
TRIANGULATION = 'https://media.ccc.de/v/37c3-11859-operation_triangulation_what_you_get_when_attack_iphones_of_researchers'
OPEN_KMOD = 'https://github.com/NVIDIA/open-gpu-kernel-modules'
WIZ_0132 = 'https://www.wiz.io/blog/wiz-research-critical-nvidia-ai-vulnerability'
WIZ_SCAPE = 'https://www.wiz.io/blog/nvidia-ai-vulnerability-cve-2025-23266-nvidiascape'
CVE_0132 = NVD('CVE-2024-0132')
CVE_23266 = NVD('CVE-2025-23266')
CVE_DCGM = NVD('CVE-2026-47483')
REMOTEFX = 'https://support.microsoft.com/en-us/topic/kb4570006-update-to-disable-and-remove-the-remotefx-vgpu-component-in-windows-bbdf1531-7188-2bf4-0de6-641de79f09d2'
CVE_REMOTEFX = NVD('CVE-2020-1040')
WEBGPU_REPORT = 'https://chromium.googlesource.com/chromium/src.git/+/HEAD/docs/security/research/graphics/webgpu_technical_report.md'
WEBGPU_SPEC = 'https://www.w3.org/TR/webgpu/'
CVE_DAWN = NVD('CVE-2026-5281')
KEV = 'https://www.cisa.gov/known-exploited-vulnerabilities-catalog'
NVD_API = 'https://nvd.nist.gov/developers/vulnerabilities'

# Sharing and confidential computing
MPS = 'https://docs.nvidia.com/deploy/mps/when-to-use-mps.html'
MIG = 'https://docs.nvidia.com/datacenter/tesla/mig-user-guide/introduction.html'
GUARDIAN = DOI('10.1145/3652892.3700768')
GRAVITON = 'https://www.usenix.org/conference/osdi18/presentation/volos'
HIX = DOI('10.1145/3297858.3304021')
TELEKINE = 'https://www.usenix.org/conference/nsdi20/presentation/hunt'
STRONGBOX = DOI('10.1145/3548606.3560627')
CAGE = DOI('10.14722/ndss.2024.24763')
HONEYCOMB = 'https://www.usenix.org/conference/osdi23/presentation/mai'
H100_CC = 'https://developer.nvidia.com/blog/confidential-computing-on-h100-gpus-for-secure-and-trustworthy-ai/'
CC_BENCH = AX('2409.03992')
CC_LOOK = AX('2507.02770')
NV_CC = 'https://www.nvidia.com/en-us/data-center/solutions/confidential-computing/'
VB_RUBIN = 'https://venturebeat.com/security/nvidia-rubin-rack-scale-encryption-enterprise-ai-security'
CALIPTRA = 'https://github.com/chipsalliance/Caliptra'

# Policy
RAND_SL = 'https://www.rand.org/pubs/research_reports/RRA2849-1.html'
CSA_AC = 'https://www.atlanticcouncil.org/blogs/geotech-cues/how-the-chip-security-act-could-usher-in-an-era-of-trusted-trade-with-us-partners/'
LAWFARE_TRACK = 'https://www.lawfaremedia.org/article/what-ai-chip-tracking-can-(and-cannot)-do'
NV_NOBACKDOOR = 'https://blogs.nvidia.com/blog/no-backdoors-no-kill-switches-no-spyware/'
