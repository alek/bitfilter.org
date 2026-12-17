# Article 2.02: state-of-the-art challenges in GPU computing, research since 2025.
import json, sys, os, importlib
sys.path.insert(0, os.path.dirname(__file__))
import helpers11 as h
importlib.reload(h)
from helpers11 import essay, image, table, lines, quote, shout, opener, sec, head
ROOT = '/Users/alek/apps/bitfilter-zine'
GD = json.load(open(f'{ROOT}/scripts/gpu_data.json'))

def a(text, ref):
    if ref.startswith('http'): url = ref
    elif ref.startswith('10.'): url = f'https://doi.org/{ref}'
    else: url = f'https://arxiv.org/abs/{ref}'
    return f'<a href="{url}">{text}</a>'
n0 = lambda x: f'{x:,}'
pc = lambda x: f'{100 * x:.0f}%'
BW_ARCH = 'https://www.nvidia.com/en-us/data-center/technologies/blackwell-architecture/'
HGX = 'https://www.nvidia.com/en-us/data-center/hgx/'
BU = 'https://developer.nvidia.com/blog/inside-nvidia-blackwell-ultra-the-chip-powering-the-ai-factory-era/'
RUBIN = 'https://developer.nvidia.com/blog/inside-the-nvidia-rubin-platform-six-new-chips-one-ai-supercomputer/'
LPX = 'https://developer.nvidia.com/blog/inside-nvidia-groq-3-lpx-the-low-latency-inference-accelerator-for-the-nvidia-vera-rubin-platform/'
HVDC = 'https://developer.nvidia.com/blog/nvidia-800-v-hvdc-architecture-will-power-the-next-generation-of-ai-factories/'
CC_B200 = 'https://chipsandcheese.com/p/nvidias-b200-keeping-the-cuda-juggernaut'
MI355X = 'https://www.amd.com/en/products/accelerators/instinct/mi350/mi355x.html'
MI300X = 'https://www.amd.com/en/products/accelerators/instinct/mi300/mi300x.html'
HELIOS = 'https://www.amd.com/en/products/rackscale-solutions/helios.html'
FUSION = 'https://nvidianews.nvidia.com/news/nvidia-nvlink-fusion-semi-custom-ai-infrastructure-partner-ecosystem'
UALINK = 'https://ualinkconsortium.org/wp-content/uploads/2025/04/UALink-1.0-Specification-PR_FINAL.pdf'
IRONWOOD = 'https://blog.google/products/google-cloud/ironwood-tpu-age-of-inference/'
NVFP4 = 'https://developer.nvidia.com/blog/introducing-nvfp4-for-efficient-and-accurate-low-precision-inference/'
DGX_GB200 = 'https://docs.nvidia.com/dgx/dgxgb200-user-guide/hardware.html'
TOP500 = 'https://top500.org/lists/top500/2026/06/'
GREEN500 = 'https://top500.org/lists/green500/2026/06/'
NV_Q1 = 'https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-first-quarter-fiscal-2026'
TRAINIUM = 'https://aws.amazon.com/ai/machine-learning/trainium/'
CEREBRAS = 'https://www.cerebras.ai/chip'

essay('A note before we start', 'A NOTE', [
 "The GPU is now the most important computer in the world economy, and since 2025 it has changed shape. NVIDIA's Blackwell joined two dies into one GPU and added a new kind of memory for its tensor cores; its successor traded away most of its double-precision arithmetic for four-bit formats; racks of 72 GPUs became the unit of design and are heading for a megawatt each. AMD answered with its own four-bit machines and an open interconnect; Google, Amazon and Huawei built pods of hundreds or thousands of their own chips.",
 "The software changed as much. The fastest kernels are now written in new Python-embedded languages, compilers struggle to express what the hardware needs, language models write kernels whose claimed speedups often evaporate under scrutiny, and the industry discovered that its inference servers did not give the same answer twice.",
 "One phrase from the FlashAttention-4 paper captures the period: asymmetric hardware scaling. Each generation doubles tensor-core arithmetic while memory bandwidth, special-function units and everything else grow more slowly, so the bottleneck keeps moving. This article surveys the challenges that follow, as of November 2026, and tests three of them with small numerical experiments."],
 "arXiv identifiers were checked against arXiv; vendor pages, specifications and engineering posts were fetched directly. Vendor specifications and performance figures are claims; announced products may change. Figures are current to November 11, 2026.")

# Part 1
opener(1, 'The situation', 'THE|SITUA|TION', 'Doubling the multipliers, not the rest.')
lines('Since 2025', [
 ('Mar 2025', 'NVIDIA announces Blackwell Ultra and co-packaged optics. Sakana AI retracts its claim of 100-fold faster AI-written kernels.'),
 ('Apr 2025', 'UALink 1.0 published. Google announces Ironwood pods of 9,216 TPUs. The US requires licenses for H20 exports to China.'),
 ('Jun 2025', 'AMD launches MI355X with MXFP4. NVIDIA introduces NVFP4. Huawei describes its 384-chip CloudMatrix.'),
 ('Aug 2025', 'Blackwell Ultra details: 50% more four-bit compute, FP64 almost gone.'),
 ('Sep 2025', 'Thinking Machines shows how to make LLM inference deterministic. NVIDIA pretrains a 12B model in four bits.'),
 ('Dec 2025', 'CUDA 13.1 introduces CUDA Tile, a programming layer above threads.'),
 ('Jan 2026', 'NVIDIA details Rubin: HBM4 at 22 TB/s, double precision emulated.'),
 ('Mar 2026', 'FlashAttention-4 reaches 1,613 TFLOPS on B200, 71% of peak.'),
 ('Jun 2026', 'KernelBench-Verified finds the best model\'s kernels slower than PyTorch on average.')])
table('The board', ['Question', 'State in November 2026'], [
 ['Peak four-bit compute per GPU', '10–15 PFLOPS shipping; 35–50 announced'],
 ['Memory bandwidth per GPU', '8 TB/s shipping; 22–23 TB/s announced'],
 ['Scale-up domain', '72 GPUs per rack shipping; 576 announced'],
 ['Rack power', 'About 120 kW; 1 MW racks planned for 2027'],
 ['Four-bit formats', 'Two incompatible ones; pretraining shown at 12B'],
 ['Kernel languages', 'A dozen, none portable at peak'],
 ['AI-written kernels', 'Verified speedups below 1× on average'],
 ['Deterministic inference', 'Possible, at a 34–62% cost']],
 'Sources in Parts 2 to 13.')
essay('Asymmetry', 'ASYMMETRY', [
 "A GPU is a balance of parts: tensor cores that multiply matrices, memory that feeds them, special-function units that compute exponentials, caches, schedulers, and links to other GPUs. Each generation since 2022 has grown the tensor cores fastest, because matrix multiplication is most of the work in AI and low-precision formats multiply its throughput cheaply.",
 "The rest has not kept pace. An analysis in IEEE Micro found that peak server FLOPS grew 3.0 times every two years over two decades, while memory bandwidth grew 1.6 times and interconnect bandwidth 1.4 times. Within one chip, FlashAttention-4's authors found the exponential units and shared memory on Blackwell had barely changed while tensor throughput doubled.",
 "Almost every challenge in this article follows from that asymmetry: kernels must be redesigned around whichever unit is now the bottleneck; numerics must squeeze more out of fewer bits; systems must move data less and overlap it more; and the software that once hid the hardware's details now has to expose them."])

# Part 2
opener(2, 'New chips', 'NEW|SILICON', 'Two dies, four bits, a megawatt rack.')
essay('Blackwell', 'BLACKWELL', [
 "NVIDIA's " + a('Blackwell', BW_ARCH) + " GPU is “two reticle-limited dies connected by a 10 terabytes per second (TB/s) chip-to-chip interconnect”, 208 billion transistors acting as one device. Its tensor cores gained a dedicated tensor memory, TMEM, of 256 KB per streaming multiprocessor, and a mode in which two multiprocessors cooperate on one matrix multiplication. Its formats reach down to FP4 with hardware scaling of small blocks.",
 "Independent measurement found the seams. Chips and Cheese's " + a('B200 analysis', CC_B200) + " counted 148 enabled multiprocessors and a 126 MB L2 cache split between the dies, with bandwidth of 21 TB/s to the local half and 16.8 TB/s across. It found that the B200 has “higher VRAM latency than the MI300X, as well as the older H100 and A100”, though it concluded that NVIDIA “has made the chiplet jump without any major performance concessions”.",
 "A University of Delaware " + a('microbenchmark study', '2512.02189') + " measured tensor instructions completing a dependent chain in about 11–13 cycles, against 32–128 for Hopper's, and sustained FP8 throughput at 96% of peak. Its memory benchmark reached only about 52% of the rated 8 TB/s, a result its methodology may explain, but one that illustrates how far the arithmetic has outrun the memory."])
essay('Trading precision', 'BLACKWELL ULTRA', [
 "Blackwell Ultra, the B300, is the clearest statement of priorities. NVIDIA's " + a('engineering post', BU) + " lists 15 PFLOPS of dense NVFP4, 50% more than Blackwell, 288 GB of HBM3E, and twice the throughput of the exponential units used in attention. Memory bandwidth stays at 8 TB/s.",
 "The silicon came from elsewhere. NVIDIA's " + a('HGX tables', HGX) + " give an eight-GPU B300 board 10 TFLOPS of FP64, against 296 for the B200 board, and 3 POPS of INT8 against 72. Double precision, the format of scientific computing, went from about 37 TFLOPS per GPU to about 1.25. For Rubin, NVIDIA describes FP64 matrix throughput as “emulated”.",
 "AMD made the opposite choice. Its " + a('MI355X', MI355X) + " keeps 78.6 TFLOPS of FP64 alongside 10.1 PFLOPS of MXFP4, 288 GB of HBM3E at 8 TB/s and a 1,400 W power budget. The chips have diverged on what a GPU is for: one is an AI engine that can do some science, the other a scientific accelerator that also does AI."])
table('Per GPU, peak and dense', ['GPU', 'Year', 'BF16 TFLOPS', 'FP4 TFLOPS', 'HBM', 'Bandwidth', 'Power'], [
 ['A100', '2020', '312', '–', '80 GB', '2.0 TB/s', '400 W'], ['H100 SXM', '2022', '990', '–', '80 GB', '3.35 TB/s', '700 W'],
 ['MI300X', '2023', '1,307', '–', '192 GB', '5.3 TB/s', '750 W'], ['B200 (GB200)', '2024', '2,500', '10,000', '186 GB', '8 TB/s', '1,200 W'],
 ['B300 (GB300)', '2025', 'about 2,500', '15,000', '288 GB', '8 TB/s', '1,400 W'], ['MI355X', '2025', '2,500', '10,100', '288 GB', '8 TB/s', '1,400 W'],
 ['Rubin (announced)', '2026', '–', '35,000 training', '288 GB', '22 TB/s', '–'], ['MI455X (announced)', '2026', '–', '40,000', '432 GB', '23.3 TB/s', '–']],
 'Vendor peak figures, dense (half the sparse figures vendors often quote); B200 and B300 per GPU from NVIDIA\'s GB200 and GB300 specifications and posts. Announced parts are claims.')
essay('What is announced', 'RUBIN AND MI400', [
 "NVIDIA's " + a('Rubin platform', RUBIN) + ", detailed in January 2026, claims 336 billion transistors on two compute dies, 288 GB of HBM4 at up to 22 TB/s, 35 PFLOPS of NVFP4 for training and 50 for inference, and NVLink at 3.6 TB/s per GPU. In March 2026 NVIDIA added a seventh chip, the " + a('Groq 3 LPX', LPX) + ", an inference accelerator with 500 MB of on-chip SRAM per chip and 256 chips per rack, to run the feed-forward layers of decoding.",
 "AMD's " + a('Helios rack', HELIOS) + " claims 72 MI455X GPUs with 432 GB of HBM4 each at 23.3 TB/s, 2.9 exaflops of FP4 and 260 TB/s of scale-up bandwidth. Both companies now design racks, not chips: the rack's power, cooling and interconnect constrain the chip as much as the reverse.",
 "Announcements have changed before shipping. NVIDIA announced Rubin CPX in September 2025, a GPU with GDDR7 instead of HBM for processing long prompts; its January 2026 Rubin overview does not mention it, and the LPX took the role of a specialized second chip. Specialization within the rack is the trend; which specializations last is not settled."])

# Part 3
opener(3, 'The memory wall', 'THE MEMORY|WALL', 'Thousands of operations per byte.')
essay('Arithmetic outruns memory', 'MEMORY WALL', [
 "The " + a('“AI and Memory Wall”', '2403.14123') + " analysis states the trend plainly: “Over the past 20 years, peak server hardware FLOPS has been scaling at 3.0x/2yrs”, while DRAM and interconnect bandwidth “only scaled at 1.6 and 1.4 times every 2 years, respectively.” Each generation needs more arithmetic per byte fetched to use its compute.",
 "The ratio is now extreme. A B200 has about 313 BF16 operations per byte of HBM bandwidth, and at FP4 about 1,250; Blackwell Ultra raised FP4 compute by half at the same bandwidth, about 1,875. Generating a token for one user does about one operation per byte. Even HBM4's jump to 22 TB/s leaves four-bit arithmetic thousands of operations per byte ahead.",
 "Large batches do not fully rescue the GPU. A 2025 study, " + a('“Mind the Memory Gap”', '2503.08311') + ", found that “large-batch inference remains memory-bound, with most GPU compute capabilities underutilized due to DRAM bandwidth saturation”, because the KV cache, unlike the weights, grows with every request in the batch."])
image('Operations per byte', 'ratio', 480, 'Peak dense BF16 operations per byte of memory bandwidth (vertical, 0 to 2,000) by GPU (horizontal: A100, H100, MI300X, B200, MI355X, B300), shown as filled bars, and FP4 operations per byte for the four-bit GPUs shown as outlined bars above them (B200 1,250; MI355X 1,263; B300 1,875). One token for one user needs about one operation per byte.', 'threshold')
essay('Capacity and latency', 'HBM', [
 "Memory capacity grew fastest: 80 GB on H100, 141 on H200, 186–192 on B200, 288 on B300 and MI355X, a claimed 432 on MI455X. Capacity decides how many users' KV caches fit, and so the batch size, and so how close the GPU gets to its compute.",
 "Latency went the other way. Chips and Cheese measured higher memory latency on B200 than on H100, A100 or MI300X: two dies, a split cache and more stacks add distance. For the many small, dependent steps of decoding, latency matters as much as bandwidth.",
 "DeepSeek's " + a('reflection on V3', '2505.09343') + " names “constraints in memory capacity, computational efficiency, and interconnection bandwidth” as the limits of scaling and describes its multi-head latent attention as a response. Model architecture is now designed against the memory wall as deliberately as chips are."])
essay('Splitting the work in silicon', 'SPECIALIZATION', [
 "Since prompt processing is compute-bound and generation memory-bound, the two can run on different hardware. " + a('Splitwise', '2311.18677') + " showed this in software in 2024. NVIDIA's announcements turned it into silicon: first CPX, with cheaper GDDR7 for compute-heavy prompts, then the Groq-designed LPX, with SRAM bandwidth of 150 TB/s per chip, for the memory-bound feed-forward work of decoding.",
 "NVIDIA claims the combination delivers up to 35 times higher tokens per second per megawatt at 400 tokens per second per user than its GB200 rack. Like all such claims, it describes a chosen operating point.",
 "On-chip SRAM is the oldest answer to the memory wall and is returning at scale: Groq's chips, Cerebras's wafer-scale engine, and the large L2 caches of GPUs themselves. The cost is capacity: 500 MB per chip holds a fraction of a model, so SRAM machines need many chips and fast links between them."])

# Part 4
opener(4, 'Scale-up', 'SCALE|UP', 'How many chips can act as one?')
essay('The rack as the unit', 'NVLINK', [
 "A scale-up domain is a set of accelerators connected closely enough to share memory semantics and to split one model's layers among them. NVLink 5 gives each Blackwell GPU 1.8 TB/s and joins 72 of them in a rack with 130 TB/s in total; Rubin's NVLink 6 doubles the per-GPU rate. NVIDIA has announced racks of 144 and 576 GPUs to follow.",
 "The rest of the industry is building alternatives. " + a('UALink 1.0', UALINK) + ", published in April 2025 by a consortium of over 85 members, specifies 200 Gb/s lanes and pods of up to 1,024 accelerators. AMD's Helios claims 72 GPUs at 260 TB/s. NVIDIA's own " + a('NVLink Fusion', FUSION) + " offers its interconnect to other companies' CPUs and accelerators.",
 "Larger domains change what is possible. A 72-GPU domain can serve a trillion-parameter mixture of experts with expert parallelism over fast links; an 8-GPU server cannot. They also concentrate failure: one rack is now one machine, and a fault in it affects all 72 GPUs."])
table('Scale-up domains', ['System', 'Accelerators', 'Bandwidth'], [
 ['HGX B200 / B300 server', '8', '1.8 TB/s per GPU'], ['GB200 / GB300 NVL72 rack', '72', '130 TB/s total'], ['Vera Rubin NVL72 (announced)', '72', '260 TB/s total'],
 ['AMD Helios (announced)', '72', '260 TB/s total'], ['Groq 3 LPX rack (announced)', '256', '640 TB/s total'], ['Huawei CloudMatrix384', '384', 'Unified Bus'],
 ['UALink 1.0 specification', 'up to 1,024', '200 Gb/s per lane'], ['Google Ironwood pod', '9,216', '1.2 TB/s per chip']],
 'Sources: NVIDIA, AMD and Google product pages and posts; UALink Consortium; Huawei CloudMatrix paper. Announced systems are claims.')
essay('Other routes', 'POD SCALE', [
 "Google's " + a('Ironwood', IRONWOOD) + " TPU, announced in April 2025, takes scale-up furthest: pods of 9,216 chips joined by its inter-chip interconnect, with a claimed 42.5 exaflops of FP8 and nearly 10 MW of power per pod. Each chip has 192 GB of HBM at 7.37 TB/s.",
 "Huawei's " + a('CloudMatrix384', '2506.12708') + " shows the same idea under export controls: 384 Ascend 910 chips and 192 Kunpeng CPUs on one Unified Bus. Serving DeepSeek-R1 in INT8, its authors report 6,688 prefill tokens and 1,943 decode tokens per second per chip, with under 50 ms per output token. Weaker chips, more of them, and a bigger domain.",
 "The trade-off for everyone is copper against optics. Copper links are efficient but reach only a rack; optical links reach further but cost power. NVIDIA's co-packaged optics switches, announced in 2025, serve the network between racks; optics inside the scale-up domain is still on roadmaps."])

# Part 5
opener(5, 'Four bits', 'FOUR|BITS', 'Two formats, one name.')
essay('Microscaling', 'MX AND NVFP4', [
 "Four-bit floating point has only sixteen values, so it is useful only with scales: small blocks of numbers share a scale factor that moves the sixteen values to the block's range. The Open Compute Project's microscaling formats use blocks of 32 sharing a power-of-two scale stored in 8 bits; MXFP4 is the four-bit member, and AMD's MI355X runs it, along with a six-bit format at the same rate.",
 "NVIDIA's " + a('NVFP4', NVFP4) + " uses blocks of 16 and stores each block's scale in FP8, which allows non-power-of-two scales, plus one FP32 scale per tensor: about 4.5 bits per value. NVIDIA's example shows a mean squared error of 0.08 with FP8 scales against 0.72 with power-of-two scales, and it reports post-training quantization of DeepSeek-R1 with about 1% or less accuracy loss.",
 "Two incompatible “FP4”s now coexist across vendors, and models quantized for one do not transfer exactly to the other. Our own experiment in Part 14 compares them on the same matrices."])
essay('Training in four bits', 'FP4 TRAINING', [
 "Inference in four bits is established; training is not. NVIDIA reported " + a('pretraining a 12-billion-parameter model on 10 trillion tokens', '2509.25149') + " in NVFP4 in September 2025, with random Hadamard transforms to spread outliers, two-dimensional block scaling, stochastic rounding and some layers kept in higher precision, and loss “comparable to an FP8 baseline”.",
 "Academic work agrees on the ingredients and disagrees on the limits. " + a('Quartet', '2505.14669') + " proposes a low-precision scaling law under which native FP4 training can be optimal; " + a('“Training LLMs with MXFP4”', '2502.20586') + " uses stochastic rounding and Hadamard transforms to train up to 6.7B parameters; " + a('“FP4 All the Way”', '2505.19115') + " finds NVFP4 best and identifies a threshold: training stops working when gradient norms fall below about √3 times the quantization noise.",
 "No frontier-scale four-bit pretraining run has been published. Every recipe so far depends on tricks that change the model's computation, rotations and selective high-precision layers, which means numerics now shape architecture."])
essay('Eight bits, still hard', 'FP8', [
 "Even FP8 has surprises. DeepSeek reported that “the accumulation precision of FP8 GEMM on NVIDIA H800 GPUs is limited to retaining around 14 bits”, producing relative errors of nearly 2% on long sums, and fixed it by moving partial sums to FP32 every 128 elements. Blackwell's block-scaled tensor instructions respond directly to its requests.",
 "Intel and Technion researchers found FP8 training instabilities that " + a('appear only after hundreds of billions of tokens', '2409.12517') + ", from “outlier amplification by the SwiGLU activation function”. NVIDIA's " + a('MXFP8 recipes', '2506.08027') + " match BF16 up to 8 billion parameters and 15 trillion tokens with a specific rounding of scales.",
 "Low precision moves cost rather than removing it. Quantizing activations, computing scales and converting formats are separate kernels, and Cursor reported in 2025 that its MXFP8 training gains depended on writing a quantization kernel faster than NVIDIA's own library."])

# Part 6
opener(6, 'Power and reliability', 'WATTS AND|FAULTS', 'A kilowatt per chip, a megawatt per rack.')
essay('Power density', 'POWER', [
 "Per-chip power rose from 400 W for A100 to 700 W for H100 and 1,200–1,400 W for the Blackwell generation and MI355X. NVIDIA's " + a('DGX GB200 guide', DGX_GB200) + " states that “The rack power consumption is approximately 120kW”, with compute trays cooled by liquid through cold plates.",
 "The next step is larger. NVIDIA's " + a('800-volt power architecture', HVDC) + " post explains that the 54-volt distribution inside today's racks “hits physical limits above 200 kW”, that a megawatt rack at 54 V might need up to 200 kg of copper busbar, and that NVIDIA is targeting “1 MW IT racks starting in 2027”. Rubin's racks add power smoothing and about six times the local energy storage of Blackwell Ultra.",
 "Power is now the binding constraint on how many GPUs a site can run, and on how they behave: synchronous training swings whole buildings' load in step, and racks need batteries or capacitors to keep those swings off the grid."])
essay('Faults', 'RELIABILITY', [
 "GPUs fail often enough to shape system design. On the Delta supercomputer, a " + a('2.5-year study', '2503.11901') + " of 1,056 A100 and H100 GPUs found H100 memory errors 3.2 times more frequent per GPU than A100's, and projected that about 5% spare capacity is needed to absorb GPU failures at scale. In Llama 3's training, GPU issues were 58.7% of unexpected interruptions.",
 "Performance varies among identical chips. A 2022 study, " + a('“Not All GPUs Are Created Equal”', '2208.11035') + ", found 8% average and up to 22% variation within one GPU model across five supercomputers, with outliers 1.5 times slower than the median. No equivalent study has been published for liquid-cooled Blackwell racks, where a single slow GPU can hold back 71 others.",
 "Silent errors are the hardest. An Amazon " + a('study', '2502.12340') + " found that silent data corruption on real unhealthy nodes can make training “converge to different optima”. Chips and Cheese, testing a B200 for several weeks, hit three hangs that needed a reboot: anecdotal, but a reminder that new architectures bring new failure modes."])

exec(open(f'{ROOT}/scripts/gen26b.py').read())
exec(open(f'{ROOT}/scripts/gen26_test.py').read())
exec(open(f'{ROOT}/scripts/gen26_end.py').read())
