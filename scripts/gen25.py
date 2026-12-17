# Article 2.01: CPU architectures and optimizations for model training and inference, research since 2024.
import json, sys, os, importlib
sys.path.insert(0, os.path.dirname(__file__))
import helpers11 as h
importlib.reload(h)
from helpers11 import essay, image, table, lines, quote, shout, opener, sec, head
ROOT = '/Users/alek/apps/bitfilter-zine'
CD = json.load(open(f'{ROOT}/scripts/cpu_data.json'))

def a(text, ref):
    if ref.startswith('http'): url = ref
    elif ref.startswith('10.'): url = f'https://doi.org/{ref}'
    else: url = f'https://arxiv.org/abs/{ref}'
    return f'<a href="{url}">{text}</a>'
n0 = lambda x: f'{x:,}'
pc = lambda x: f'{100 * x:.0f}%'
AVX10 = 'https://cdrdv2-public.intel.com/849709/356368-003-intel-avx10-technical-paper.pdf'
ISE = 'https://cdrdv2-public.intel.com/922690/319433-062-architecture-instruction-set-extensions-programming-reference.pdf'
ACE = 'https://x86ecosystem.org/wp-content/uploads/2026/03/ACE-Whitepaper-v1.pdf'
ACE_CC = 'https://chipsandcheese.com/p/is-x86-ready-to-ace-it'
XEON6_BRIEF = 'https://www.intel.com/content/dam/www/central-libraries/us/en/documents/2025-02/xeon-6-granite-rapids-product-brief.pdf'
LUMEX = 'https://newsroom.arm.com/news/announcing-lumex-css-platform-ai-era'
ZEN5 = 'https://old.chipsandcheese.com/?p=35152'
GRACE = 'https://docs.nvidia.com/grace-perf-tuning-guide/index.html'
RISCV = 'https://riscv.org/blog/towards-an-integrated-matrix-extension-workload-analysis-of-cnn-inference-with-qemu-tcg-plugings/'
XEON6 = 'https://www.intel.com/content/www/us/en/newsroom/news/next-generation-ai-solutions-xeon-6-gaudi-3.html'
TURIN = 'https://ir.amd.com/news-events/press-releases/detail/1219/amd-launches-5th-gen-amd-epyc-cpus-maintaining-leadership-performance-and-features-for-the-modern-data-center'
GRAVITON4 = 'https://aws.amazon.com/blogs/aws/aws-graviton4-based-amazon-ec2-r8g-instances-best-price-performance-in-amazon-ec2'
GRAVITON5 = 'https://www.theregister.com/2025/12/04/amazon_graviton_5/'
VERA = 'http://nvidianews.nvidia.com/news/nvidia-unveils-vera-the-cpu-for-the-age-of-ai'
VENICE = 'https://www.storagereview.com/news/amd-6th-gen-epyc-venice-256-cores-1-6tb-s-and-the-first-pcie-gen-6-server-cpu'
MLPERF_CPU = 'https://www.intel.com/content/www/us/en/newsroom/news/data-center/intel-software-optimizations-boost-ai-inference-in-mlperf-v6-1.html'
M4MAX = 'https://www.apple.com/newsroom/2024/10/apple-introduces-m4-pro-and-m4-max/'
M3ULTRA = 'https://www.apple.com/newsroom/2025/03/apple-reveals-m3-ultra-taking-apple-silicon-to-a-new-extreme/'
NA24 = 'https://par.nsf.gov/servlets/purl/10576248'
LIA = '10.1145/3695053.3731092'
CXL_KV = 'https://mlforsystems.org/assets/papers/neurips2024/paper17.pdf'
C2C = 'https://developer.nvidia.com/blog/accelerate-large-scale-llm-inference-and-kv-cache-offload-with-cpu-gpu-memory-sharing'

essay('A note before we start', 'A NOTE', [
 "The accelerator took the headlines, but every AI system still runs on CPUs. They host the GPUs, tokenize the text, launch the kernels, load the data, run the agents' tools, and, on billions of laptops and phones, run the models themselves. Since 2024 the CPU has also changed more than at any time in a decade: matrix units on every major architecture, 512-bit vectors restored to x86, memory systems rebuilt around bandwidth, and coherent links that make a CPU's memory an extension of a GPU's.",
 "Software has changed as fast. llama.cpp and its quantization formats made local inference ordinary; lookup-table kernels and ternary models argued that CPUs can beat NPUs at low bit-widths; hybrid systems learned to keep a mixture-of-experts model's experts in CPU memory and compute them there. Research has measured where CPUs win, where they lose, and where they quietly starve the GPUs they serve.",
 "This article surveys that work as of November 2026: hardware, memory, kernels, hybrid systems and the CPU's role inside AI clusters. We also measured a laptop: its memory bandwidth, hand-written matrix-vector kernels at four precisions, its matrix unit, and a 9.7-billion-parameter model on its CPU and GPU."],
 "arXiv identifiers were checked against arXiv and DOIs against Crossref; vendor documents and engineering posts were fetched directly. Vendor performance figures are reported as claims. Figures are current to November 11, 2026.")

# Part 1
opener(1, 'The situation', 'THE|SITUA|TION', 'Bandwidth, matrices and the host.')
lines('Since 2024', [
 ('Jul 2024', 'T-MAC shows lookup tables beating multiplication for low-bit models on CPUs. AWS ships Graviton4.'),
 ('Sep 2024', 'Intel launches Xeon 6 with AMX and MRDIMM. A paper measures over 2 TFLOPS from the Apple M4\'s matrix unit.'),
 ('Oct 2024', 'AMD launches EPYC Turin with full 512-bit AVX-512. llama.cpp gains AMX support.'),
 ('Mar 2025', 'Intel\'s AVX10 revision drops the 256-bit-only option.'),
 ('Oct 2025', 'KTransformers at SOSP: DeepSeek-class experts computed on the CPU with AMX.'),
 ('Mar 2026', 'Intel archives its PyTorch extension; the CPU path is now stock PyTorch.'),
 ('Apr 2026', 'AMD and Intel publish ACE, a shared x86 matrix extension, without silicon.'),
 ('May 2026', 'NVIDIA unveils Vera, a CPU pitched at agents\' tools and sandboxes.'),
 ('Sep 2026', 'Intel\'s MLPerf CPU results rise 2.4 times on the same hardware, from software alone.')])
table('The board', ['Question', 'State in November 2026'], [
 ['Do CPUs have matrix units?', 'Intel AMX and Apple SME ship; ACE and RISC-V are specified or pending'],
 ['What limits CPU inference?', 'Memory bandwidth for generation; compute for prompts'],
 ['Best memory per socket', 'About 0.6–0.8 TB/s shipping; 1.2–1.6 TB/s announced'],
 ['Fewer bits, faster tokens?', 'Yes, until unpacking becomes the bottleneck'],
 ['Can CPUs beat NPUs?', 'At 1–2 bits with lookup tables, on some devices'],
 ['Hybrid CPU–GPU?', 'Experts on the CPU: large prompt gains, modest generation gains'],
 ['Training on CPUs?', 'Rare; mostly optimizer steps and expert fine-tuning'],
 ['CPU as bottleneck?', 'Up to 7.11 times slower first tokens when under-provisioned']],
 'Sources in Parts 2 to 13.')
essay('Why CPUs again', 'GENERALITY', [
 "Three things brought the CPU back into AI research. The first is memory. Generating a token reads every active weight once, so its speed is set by memory bandwidth, not arithmetic; CPUs attached to large, cheap memory can hold models that do not fit on a GPU, and their bandwidth has started to grow.",
 "The second is the mixture of experts. A model such as DeepSeek-V3 has 671 billion parameters but uses only 37 billion per token. Most of its weights sit idle most of the time, which makes cheap CPU memory, and CPU compute on the few experts each token needs, attractive.",
 "The third is the system around the model. Tokenization, scheduling, data loading and, for agents, the tools and sandboxes they call all run on CPUs. As GPUs got faster, these became the bottleneck. The CPU's job in AI is less often to be a slow accelerator and more often to keep the fast ones busy."])

# Part 2
opener(2, 'Matrix units', 'MATRIX|UNITS', 'Every architecture grows a multiplier.')
essay('Tiles on x86', 'AMX', [
 "Intel's Advanced Matrix Extensions, AMX, add eight tile registers of up to 1 KB each and a unit that multiplies them. They arrived with Sapphire Rapids in 2023; Intel's product brief for Xeon 6 claims " + a('up to 2,048 operations per cycle per core', XEON6_BRIEF) + " in INT8 and 1,024 in BF16 or FP16, which on a two-socket system adds up to hundreds of teraflops of theoretical peak.",
 "Measured throughput is lower but large. The ISCA 2025 " + a('LIA paper', LIA) + " reports AMX matrix multiplication at about 20 TFLOPS on Sapphire Rapids and 40 TFLOPS on Granite Rapids, “comparable to some recent GPUs”. The SGLang integration of KTransformers reports 21.3 TFLOPS sustained on one Xeon socket, 3.9 times PyTorch's native path.",
 "The roadmap keeps moving. Intel's " + a('instruction-set reference', ISE) + " of June 2026 lists FP16 tiles on Granite Rapids and FP8 on Diamond Rapids, and records two planned AMX features removed before shipping. Matrix units have become a standard part of the x86 core, but their details are still in flux."])
essay('Outer products on Arm', 'SME', [
 "Arm's answer is the Scalable Matrix Extension, SME, which computes outer products into a large array register. Apple's M4, in 2024, was the first shipping chip with it, and a September 2024 paper, " + a('“Hello SME!”', '2409.18779') + ", measured it: about 2,009 GFLOPS in FP32 on the performance cluster's unit, over 2.3 TFLOPS with the efficiency cluster's added, against 656 GFLOPS from NEON vector code on all ten cores.",
 "The unit is shared by a cluster of cores, not one per core, and it is FP32-centric: INT8 runs only twice as fast as FP32. Entering and leaving its streaming mode is costly, so short bursts of matrix work lose most of the gain. A " + a('December 2025 study', '2512.21473') + " of the M4 Pro reached up to 94% of the measured peak with its own kernels, 1.23 times Apple's Accelerate library on average for LLM shapes.",
 "Arm's own cores followed. Its " + a('Lumex platform', LUMEX) + " of September 2025 brought SME2 to Arm-designed CPU clusters for phones, with claims of up to five times the AI performance. On Apple silicon, local LLMs still mostly run on the GPU: the CPU's matrix unit is fast at small dense work, not at streaming gigabytes of weights."])
essay('One x86, one standard', 'ACE AND AVX10', [
 "x86 spent the decade divided over vector width. Intel's AVX10 originally allowed processors to support only 256-bit vectors; its " + a('March 2025 revision', AVX10) + " removed “references to 256-bit maximum vector register size”, restoring 512 bits as the common target. AMD's Zen 5 had already brought " + a('full-width 512-bit datapaths', ZEN5) + ", with little frequency penalty in measurement.",
 "In April 2026 the two companies, through the x86 Ecosystem Advisory Group, published " + a('ACE', ACE) + ", the AI Compute Extensions: an outer-product matrix extension under the AMX framework, with native FP8 and OCP microscaling formats, claiming “a 16× compute density win over an equivalent AVX10 multiply-accumulate operation”.",
 "No chip implements it yet. Chips and Cheese's " + a('analysis', ACE_CC) + " estimates how many multiply-accumulates per cycle each design's caches could feed, but notes that “No ACE hardware implementations exist to date”. The direction is clear: one matrix interface for x86, aimed at the low-precision formats GPUs already use."])
table('Matrix throughput on CPUs', ['System', 'Throughput', 'Basis'], [
 ['2 × Xeon Max 9468, AMX BF16', '206.4 TFLOPS', 'theoretical'], ['2 × Xeon Max 9468, AVX-512 BF16', '25.6 TFLOPS', 'theoretical'],
 ['Sapphire Rapids, AMX', 'about 20 TFLOPS', 'measured (LIA)'], ['Granite Rapids, AMX', 'about 40 TFLOPS', 'measured (LIA)'],
 ['Apple M4, SME FP32, both clusters', 'about 2.37 TFLOPS', 'measured'], ['Apple M4, SME INT8, performance cluster', 'about 4.0 TOPS', 'measured'],
 ['Apple M4, NEON FP32, all 10 cores', '0.66 TFLOPS', 'measured']],
 'Sources: Na et al. (IISWC 2024); LIA (ISCA 2025); “Hello SME!” (2024). Theoretical peaks assume every core issues matrix instructions every cycle.')
essay('The open ISA', 'RISC-V', [
 "RISC-V has a ratified vector extension but no ratified matrix extension. Its standards body has " + a('task groups', RISCV) + " for an attached matrix extension aimed at AI, separate matrix registers, and an integrated one that reuses vector registers, primarily for HPC; a third, vector-matrix charter was on the agenda in February 2026.",
 "Server-class evidence is thin. The " + a('V-Seek project', '2503.17422') + " ran reasoning models on a 64-core Sophon SG2042, reaching 4.32 tokens per second on an 8B distilled model, up to 2.9 times its baseline. The gap to x86 and Arm servers is large, and most of it is in memory systems and software, not instructions.",
 "The fragmentation is the real story. AMX tiles, SME's array, ACE's palette and RISC-V's proposals each need their own kernels. No portable programming model covers them, and that, more than peak throughput, decides how much of the hardware software actually uses."])

# Part 3
opener(3, 'Server CPUs', 'SERVER|CHIPS', 'More cores, more channels, more claims.')
table('Server CPUs since 2024', ['CPU', 'Cores', 'Memory per socket', 'AI features'], [
 ['Intel Xeon 6900P (Sep 2024)', 'up to 128', '12 × DDR5-6400 or MRDIMM-8800', 'AMX BF16/INT8/FP16, AVX-512'],
 ['AMD EPYC 9005 Turin (Oct 2024)', '128 Zen 5 / 192 Zen 5c', '12 × DDR5-6000 to 6400', 'full 512-bit AVX-512'],
 ['NVIDIA Grace (GH200, GB200)', '72', 'LPDDR5X, up to 512 GB/s', 'SVE2; 900 GB/s link to GPU'],
 ['AWS Graviton4 (Jul 2024)', '96', '12 × DDR5-5600', 'SVE2'],
 ['AWS Graviton5 (Dec 2025)', '192', 'DDR5 up to 7200', 'Neoverse V3'],
 ['NVIDIA Vera (announced May 2026)', '88', 'LPDDR5X, up to 1.2 TB/s', '1.8 TB/s link to GPU'],
 ['AMD EPYC Venice (announced Jul 2026)', 'up to 256', '16 × MRDIMM-12800, 1.6 TB/s (claim)', 'Zen 6']],
 'Sources: Intel, AMD, NVIDIA and AWS announcements and documentation; StorageReview for Venice. Announced parts are claims.')
essay('What the vendors say', 'CLAIMS', [
 "Every launch since 2024 has led with AI. Intel's " + a('Xeon 6 announcement', XEON6) + " claimed twice the AI performance of its predecessor and that 73% of GPU-accelerated servers use Xeon as their host CPU. AMD's " + a('Turin launch', TURIN) + " claimed 1.9 times the throughput on Llama 3.1 8B against the competition and offered a high-frequency part designed specifically to host GPUs.",
 "Arm-based CPUs entered the same contest. AWS's " + a('Graviton4', GRAVITON4) + " instances claim 75% more memory bandwidth than the previous generation; " + a('Graviton5', GRAVITON5) + " has 192 cores. NVIDIA's " + a('Vera', VERA) + ", unveiled in May 2026, claims “1.8x faster task completion than x86 CPUs” for agentic AI, reinforcement learning and data processing, and NVIDIA explicitly targets “agent tool use and sandbox execution”.",
 "None of these claims comes with comparable test conditions. The marketing tells us what the vendors think matters: memory bandwidth, coupling to GPUs, and the agentic workloads that keep CPUs busy while accelerators wait."])
essay('The only CPU in MLPerf', 'BENCHMARKS', [
 "Independent benchmarks barely cover CPUs. Intel says that in MLPerf Inference v6.1 “Intel Xeon remains the only standalone server CPU represented” among submissions, and its " + a('results', MLPERF_CPU) + " are instructive: on Llama 3.1 8B in the server scenario, a Xeon 6980P went from 471.54 to 1,139.51 tokens per second between rounds, 2.4 times, on the same hardware.",
 "That jump is the general lesson of CPU inference since 2024. Most of the gains came from software: kernels that use AMX, quantized formats, better threading and memory placement. The hardware changed slowly; the code that runs on it changed fast.",
 "The absence of AMD, Arm and Grace submissions means vendor claims cannot be compared independently. For CPU inference, the field relies on academic characterizations and on its own measurements."])

# Part 4
opener(4, 'The memory wall', 'THE MEMORY|WALL', 'Arithmetic is cheap; bytes are not.')
essay('Bound by bandwidth', 'ROOFLINE', [
 "Generating one token with a dense model performs about two arithmetic operations per weight, and in BF16 each weight is two bytes: about one operation per byte read. A two-socket Xeon Max can do 206.4 trillion BF16 operations per second against 588 GB/s of HBM bandwidth, a ratio of about 350 operations per byte. Generation therefore uses well under 1% of the matrix units, a point the " + a('roofline survey', '2402.16363') + " of LLM inference makes for all hardware.",
 "Prompt processing is different: each weight read is reused across hundreds or thousands of prompt tokens, so it is compute-bound, and matrix units pay off there. Every CPU study since 2024 shows the same asymmetry. Prefill gains of 6 to 20 times are common; decode gains rarely exceed 2 to 4.",
 "So the decisive specification of a CPU for generation is its memory bandwidth, and the most effective software technique is reading fewer bytes per token: quantization, sparsity, mixture-of-experts routing. The matrix unit matters for prompts, batches and training."])
image('Memory per socket', 'bandwidth', 480, 'Peak memory bandwidth per CPU socket in GB/s (vertical, 0 to 1,600). Filled bars, shipping: AMD EPYC 9005 at DDR5-6000 (576), Apple M4 Max (546), Graviton4 (537.6, derived), Grace (512), Xeon 6900P with MRDIMM-8800 (844.8, derived), Xeon Max HBM (588, measured table value). Outlined bars, announced: NVIDIA Vera (1,200) and AMD EPYC Venice (1,600).', 'threshold')
essay('HBM on a CPU', 'XEON MAX', [
 "The cleanest experiment came from Intel's Xeon Max, which put 64 GB of HBM on each CPU package. Na and colleagues' " + a('IISWC 2024 study', NA24) + " measured LLM inference on two of them against Ice Lake servers: 3.2 to 6.3 times the token throughput, with prefill gains coming from AMX and decode gains, in their words, made possible “by the higher memory bandwidth provided by HBM.”",
 "Against GPUs the result split cleanly by model size. For models that fit in GPU memory, the GPU won: on OPT-13B an H100 delivered 3.7 times the CPU's throughput. For models that did not fit, OPT-66B and Llama 2 70B, “the CPU outperforms GPUs in both latency and throughput”, because the GPUs had to stream weights over PCIe.",
 "Memory configuration mattered too: splitting each socket into four NUMA domains made inference slower. HBM on CPUs was not continued in the roadmaps that followed; the industry chose wider DDR channels and multiplexed DIMMs instead."])
essay('Wider channels', 'MRDIMM', [
 "Multiplexed-rank DIMMs, MRDIMMs, put a buffer on the module that interleaves two ranks, doubling the transfer rate of a standard channel. Xeon 6 supports MRDIMM-8800 on twelve channels, about 845 GB/s per socket by arithmetic, and Intel claims more than 25% more bandwidth than ordinary DIMMs. AMD's " + a('Venice', VENICE) + " is announced with sixteen channels of MRDIMM-12800 and a claimed 1.6 TB/s per socket.",
 "Arm designs took the other route, soldered LPDDR5X. NVIDIA's " + a('Grace', GRACE) + " reaches up to 512 GB/s per CPU and Vera a claimed 1.2 TB/s. Apple's laptops sit in the same range: the " + a('M4 Max', M4MAX) + " has up to 546 GB/s of unified memory, and Apple says the " + a('M3 Ultra', M3ULTRA) + ", with over 800 GB/s and up to 512 GB, can run models with over 600 billion parameters.",
 "A simple bound follows. A 70-billion-parameter model at four bits is about 35 GB, so a socket with 600 GB/s cannot generate more than about 17 tokens per second for one user, whatever its cores. Batching more users raises total throughput, but not that ceiling."])

# Part 5
opener(5, 'Beyond the socket', 'CXL AND|COHERENCE', 'Memory that is neither local nor remote.')
essay('Memory over CXL', 'CXL', [
 "Compute Express Link lets a server attach memory over PCIe-class links, with coherence. For AI it offers capacity: room for KV caches, embedding tables and offloaded weights. A " + a('NeurIPS 2024 workshop paper', CXL_KV) + " found that CXL-attached memory “performs comparably to CPU-GPU interconnect” for moving KV cache, allowing 30% larger batches than recomputing it.",
 "Bandwidth is the catch. A " + a('2024 guide to coherent heterogeneous systems', '2411.02814') + " measured pinned copies to a GPU at 51.7 GiB/s from ordinary DIMMs and 18.4 GiB/s from a CXL expander, and vLLM serving a 70B model with weights offloaded at 66.72 tokens per second from DIMMs, 25.0 from CXL, and 795.03 on a GH200 with its coherent link.",
 "Research responds by moving compute to the memory. " + a('TRACE', '2509.03377') + " compresses weights and KV cache losslessly inside the CXL device; " + a('CENT', '2502.07578') + ", at ASPLOS 2025, built a GPU-free system of CXL memory with processing-in-memory and reports 2.3 times the throughput and 5.2 times the tokens per dollar of GPUs at similar power."])
essay('Coherent superchips', 'GRACE', [
 "NVIDIA's Grace–Hopper and Grace–Blackwell superchips join a CPU and GPU with NVLink-C2C, “a 900 GB/s, memory-coherent interconnect that delivers 7x the bandwidth of PCIe Gen 5”, as NVIDIA's " + a('engineering blog', C2C) + " describes it. A Llama 3 70B model in FP16 does not fit in a GH200's 96 GB of GPU memory, but runs when it spills into the CPU's 480 GB.",
 "Software designed for PCIe wastes this. " + a('SuperOffload', '2509.21271') + " re-examined training offload for superchips and reports up to 2.5 times the throughput of existing offloading systems, 25-billion-parameter training on one superchip, and an Adam optimizer written for Grace's vector units running over three times faster than PyTorch's CPU version.",
 "Researchers at ETH Zürich and CSCS " + a('characterized data movement', '2408.11556') + " on GH200 nodes of the Alps supercomputer and found placement across CPU memory, GPU memory and neighboring superchips matters a great deal. Coherence makes CPU memory addressable; it does not make it equal."])

exec(open(f'{ROOT}/scripts/gen25b.py').read())
exec(open(f'{ROOT}/scripts/gen25_test.py').read())
exec(open(f'{ROOT}/scripts/gen25_end.py').read())
