# Parts 7-13 of article 2.02, run from gen26.py via exec().
FA3_BLOG = 'https://tridao.me/blog/2024/flash3/'
FLASHMLA = 'https://github.com/deepseek-ai/FlashMLA'
DEEPGEMM = 'https://github.com/deepseek-ai/DeepGEMM'
DEEPEP = 'https://github.com/deepseek-ai/DeepEP'
CURSOR = 'https://cursor.com/blog/kernels'
TK_BW = 'https://hazyresearch.stanford.edu/blog/2025-03-15-tk-blackwell'
HK_BLOG = 'https://hazyresearch.stanford.edu/blog/2025-11-09-hk'
MEGAKERNEL = 'https://hazyresearch.stanford.edu/blog/2025-05-27-no-bubbles'
GLUON = 'https://triton-lang.org/main/getting-started/tutorials/gluon/intro.html'
CUDA_TILE = 'https://developer.nvidia.com/blog/nvidia-cuda-13-1-powers-next-gen-gpu-programming-with-nvidia-cuda-tile-and-performance-gains'
FLEX_FA4 = 'https://pytorch.org/blog/flexattention-flashattention-4-fast-and-flexible/'
MOJO = 'https://www.modular.com/blog/matrix-multiplication-on-blackwell-part-4---breaking-sota'
PALLAS = 'https://docs.jax.dev/en/latest/pallas/gpu/blackwell_matmul.html'
HELION = 'https://pytorch.org/blog/helion/'
KB_V01 = 'https://scalingintelligence.stanford.edu/blogs/kernelbenchv01/'
SAKANA_TC = 'https://techcrunch.com/2025/02/21/sakana-walks-back-claims-that-its-ai-can-dramatically-speed-up-model-training/'
KEVIN_BLOG = 'https://cognition.com/blog/kevin-32b'
ALPHAEVOLVE = 'https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/'
TML = 'https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/'
SGL_DET = 'https://www.lmsys.org/blog/2025-09-22-sglang-deterministic/'
NCCL227 = 'https://developer.nvidia.com/blog/enabling-fast-inference-and-resilient-training-with-nccl-2-27/'
NCCL228 = 'https://developer.nvidia.com/blog/fusing-communication-and-compute-with-new-device-api-and-copy-engine-collectives-in-nvidia-nccl-2-28/'
BIS = 'https://www.bis.gov/press-release/department-commerce-announces-rescission-biden-era-artificial-intelligence-diffusion-rule-strengthens'

# Part 7
opener(7, 'Kernels', 'KERNELS', 'Rewriting attention for every generation.')
essay('Attention, again', 'FLASHATTENTION', [
 "Attention is the kernel that tracks each generation's bottleneck. " + a('FlashAttention-3', '2407.08608') + " (2024) rebuilt it for Hopper around warp specialization and asynchronous memory copies, reaching 740 TFLOPS in FP16, 75% of the H100's peak, where FlashAttention-2 had managed 35%. Tri Dao's " + a('notes', FA3_BLOG) + " explain why the exponential mattered: the H100 offers 989 TFLOPS of matrix multiplication but only 3.9 TFLOPS of special functions, 256 times less.",
 a('FlashAttention-4', '2603.05451') + " (March 2026) did it again for Blackwell. Its authors describe “asymmetric hardware scaling”: “tensor core throughput doubles while other functional units (shared memory bandwidth, exponential units) scale more slowly or remain unchanged.” They compute exponentials partly in software on ordinary cores, skip unnecessary rescaling of the softmax, and use tensor memory and the two-multiprocessor matrix mode.",
 "The result is up to 1,613 TFLOPS in BF16 on B200, 1.3 times NVIDIA's cuDNN library, at 71% utilization. Absolute throughput doubled from Hopper; the fraction of peak did not rise. Each generation's best kernel is a new design, not a port."])
table('Achieved against peak', ['Kernel', 'GPU', 'Achieved', 'Note'], [
 ['FlashAttention-2', 'H100', '35% of peak', 'baseline'], ['FlashAttention-3, FP16', 'H100', '740 TFLOPS', '75% of peak'], ['FlashAttention-3, FP8', 'H100', 'about 1.2 PFLOPS', ''],
 ['FlashAttention-4, BF16', 'B200', '1,613 TFLOPS', '71% of peak'], ['DeepGEMM, FP8', 'H800', 'up to 1,550 TFLOPS', 'DeepSeek claim'], ['Mojo GEMM, 4096³', 'Blackwell', '1,772.9 TFLOPS', '100.6% of cuBLAS'],
 ['Mojo attention', 'MI355X', 'about 430 TFLOPS', 'about 50% of peak'], ['Llama-1B megakernel', 'H100', '78% of memory bandwidth', 'vLLM and SGLang at most 50%']],
 'Sources: FlashAttention-3 and -4 papers; DeepGEMM repository; Modular; Hazy Research. Each under its own conditions.')
essay('The DeepSeek stack', 'OPEN KERNELS', [
 "In February 2025 DeepSeek released the kernels behind its models. " + a('FlashMLA', FLASHMLA) + " implements its multi-head latent attention; " + a('DeepGEMM', DEEPGEMM) + ", “a unified, high-performance tensor core kernel library”, claims up to 1,550 TFLOPS in FP8 on H800; " + a('DeepEP', DEEPEP) + " handles the all-to-all exchanges of mixture-of-experts models. All are compiled just in time, and by September 2026 both FlashMLA and DeepGEMM had added ports to Huawei's Ascend.",
 "The details show the hardware's seams: Hopper needs scaling factors in FP32 and Blackwell in a packed power-of-two format; DeepEP notes that its exchanges “require GPU SMs”. Every generation and every format requires different glue code around the same mathematics.",
 "That glue is now where time goes. Cursor's " + a('2025 account', CURSOR) + " of rewriting its MoE training layer for B200 in MXFP8 reports 3.5 times faster MoE layers and 1.5 times faster end-to-end training, much of it from a quantization kernel faster than NVIDIA's own, and warns that quantization overhead can make low precision slower than BF16 in the worst case."])

# Part 8
opener(8, 'Programming models', 'TOO MANY|LANGUAGES', 'Above threads, below compilers.')
essay('Compilers fall behind', 'TRITON', [
 "OpenAI's Triton made GPU kernels writable in Python by hiding threads behind tiles, and it powers most of PyTorch's compiled code. Blackwell exposed its limits. PyTorch's " + a('FlexAttention team', FLEX_FA4) + " reported that when it launched, its Triton-based kernels ran at roughly 80% of FlashAttention-3 on Hopper; “If you measure this today, FlexAttention achieves roughly 60% of FlashAttention-3's throughput”, and on Blackwell the gap to cuDNN is “a chasm”, because deep warp-specialized pipelines are not expressible in Triton.",
 "The Triton project's answer is " + a('Gluon', GLUON) + ", “a lower-level language that gives the user more control and responsibility”, on the same compiler stack, exposing layouts, asynchrony, warp specialization and Blackwell's tensor memory. PyTorch's post states the limit plainly: a tile compiler “can be beaten by hand-tuned low-level code. When this happens, there is little the user can do”.",
 "Research compilers try to automate the hard parts. " + a('Tawa', '2510.14719') + " generates warp-specialized code automatically and matches hand-written FlashAttention-3 on H100, observing that “the conventional SIMT programming model is fundamentally misaligned with this task-parallel hardware”. " + a('Twill', '2512.18134') + " uses constraint solving to rediscover, and prove optimal, the expert schedules."])
essay('NVIDIA\'s new layers', 'CUTE AND TILE', [
 "NVIDIA itself moved its best kernels into Python. FlashAttention-4 is written entirely in CuTe DSL, a Python interface to the CUTLASS library's layout algebra, with “20-30× faster compile times compared to traditional C++ template-based approaches”. In December 2025, " + a('CUDA 13.1', CUDA_TILE) + " introduced CUDA Tile, which lets programmers “write GPU kernels at a layer above SIMT”, with a new virtual instruction set and a Python language, cuTile; NVIDIA called it the largest update to CUDA since its invention.",
 "Early evaluations show the familiar portability problem within one vendor. An " + a('April 2026 study', '2604.23466') + " found cuTile attention at up to 1,007 TFLOPS on B200 in about 60 lines of Python, but “only 53% of FlashAttention-2 throughput” on a workstation Blackwell GPU, and cuTile matrix multiplication at 52–79% of cuBLAS.",
 "The JAX team's " + a('Blackwell tutorial', PALLAS) + " is the clearest map of what peak requires. A basic matrix multiplication reaches 59.4% of cuBLAS; warp specialization, a tiled epilogue, the two-multiprocessor mode, persistence, a dedicated epilogue warp group and grid tiling each add a step, to 109.6%. Every step is a hardware feature the programmer must know about."])
table('Blackwell GEMM, feature by feature', ['Step', 'Share of cuBLAS', 'Tensor-core utilization'], [
 ['Basic kernel', '59.4%', '37.6%'], ['+ warp specialization', '71.7%', '45.5%'], ['+ tiled epilogue', '88.1%', '55.8%'], ['+ two-SM matrix multiply', '93.7%', '59.4%'],
 ['+ persistent kernel', '97.0%', '61.5%'], ['+ dedicated epilogue warps', '100.0%', '63.4%'], ['+ grid tiling', '109.6%', '69.4%'], ['CUTLASS', '109.3%', '69.3%']],
 'JAX Pallas / Mosaic GPU Blackwell matrix-multiplication tutorial. Even cuBLAS reaches only about 63% tensor-core utilization on this problem.')
essay('Portability', 'AMD AND OTHERS', [
 "On AMD the same tile ideas need different algorithms. Hazy Research's " + a('HipKittens', '2511.08083') + " notes that “peak performance AMD kernels are written in raw assembly”, and its " + a('blog', HK_BLOG) + " reports that warp specialization, the central technique on NVIDIA, “underperforms on CDNA3 and CDNA4”, that Triton “struggles with register lifetime tracking”, and that AMD's chips lack register reallocation and have smaller shared memory.",
 "Languages that target both vendors exist. Modular's Mojo reached " + a('100.6% of cuBLAS', MOJO) + " at 1,772.9 TFLOPS on one matrix shape on Blackwell, from a naive kernel at 0.3%. PyTorch's " + a('Helion', HELION) + " compiles high-level tile code to Triton and autotunes it, reporting geometric-mean speedups over eager PyTorch of 3.27 on B200 and 2.37 on AMD's MI350X, at the cost of around ten minutes of tuning per kernel and shape.",
 "A 2025 comparison of " + a('HPC programming models', '2402.08950') + " across NVIDIA and AMD concludes that they “don't make any guarantees about performance portability”. The count of serious GPU kernel languages is now over a dozen; which of them survives the next instruction-set change is unknown."])

# Part 9
opener(9, 'Launch, waves and megakernels', 'NO|BUBBLES', 'The overhead between kernels.')
essay('One kernel for the whole model', 'MEGAKERNELS', [
 "At small batch sizes the time between kernels matters. Hazy Research's " + a('“Look Ma, No Bubbles!”', MEGAKERNEL) + " measured kernel launches at about 2.1 µs each, 1.3 µs with CUDA Graphs, and found that vLLM and SGLang use at most 50% of an H100's memory bandwidth when serving a 1B model. Fusing the entire forward pass into one persistent megakernel reached 78%, with a forward pass under a millisecond on H100 and about 680 µs on B200, 2.5 times faster than vLLM on H100.",
 "Even then, the B200 spent about 250 µs of a 600 µs pass storing, synchronizing and loading activations, against about 200 µs of computation. The " + a('Mirage Persistent Kernel', '2512.22219') + " compiler automates megakernels from tensor programs, claiming up to 1.7 times lower end-to-end latency, and " + a('Event Tensor', '2604.13327') + " extends them to dynamic shapes.",
 "Megakernels trade engineering cost for latency: they are hard to build, debug and profile, and standard profilers see little inside them. They matter most where batches are small and latency counts, which is where interactive inference lives."])
essay('The last wave', 'WAVE QUANTIZATION', [
 "A GPU kernel divides its output into tiles and assigns them to the streaming multiprocessors in waves. If the number of tiles is not a multiple of the number of multiprocessors, the last wave runs partly empty. Hazy Research's example: a 512-block kernel on a 148-SM B200 leaves 80 multiprocessors idle in its final wave.",
 a('Stream-K', '2301.03598') + " (2023) addressed this by splitting the inner dimension of the work so every multiprocessor gets an equal share, and Blackwell adds hardware support for dynamic tile scheduling. Our experiment in Part 14 measures how much capacity uneven waves waste across matrix sizes on H100 and B200.",
 "The effect is a small example of a general point: the larger and more parallel the GPU, the harder it is to keep all of it busy on work whose shape the hardware does not control."])

# Part 10
opener(10, 'Communication', 'OVERLAP', 'Hiding the network inside the kernel.')
essay('Fusing communication', 'OVERLAP', [
 "Multi-GPU work alternates computing and communicating; the goal is to do both at once. ByteDance's " + a('Flux', '2406.06858') + " fuses communication into matrix-multiplication kernels and overlaps up to 96% of it; its " + a('Comet', '2502.19811') + " finds that MoE communication “can occupy 47% time of the entire model execution” and claims 1.71 times end-to-end gains, deployed on ten-thousand-GPU clusters. " + a('TileLink', '2503.20313') + " and " + a('Triton-distributed', '2504.19442') + " generate such overlapped kernels from higher-level code.",
 "Hazy Research's " + a('ParallelKittens', '2511.13940') + " reduces multi-GPU kernels to eight primitives and reports up to 4.08 times speedups for sequence parallelism in fewer than 50 lines of device code. Each of these systems is a different answer to the same question: who schedules communication, the library, the compiler or the kernel author?",
 "The cost of overlap is resources. DeepSeek dedicated 20 of the H800's 132 multiprocessors to communication, and asked for hardware to take it over."])
essay('Communication without cores', 'NCCL', [
 "NVIDIA's collective library has moved toward that request. " + a('NCCL 2.27', NCCL227) + " added symmetric-memory kernels that cut small-message all-reduce latency by up to nine times within an NVLink domain. " + a('NCCL 2.28', NCCL228) + " added “a device-side communication API for direct communication within NVIDIA CUDA kernels” and collectives run on the GPU's copy engines, “zero-SM operation”, reaching about 780 GB/s against about 620 GB/s for the conventional kernels on eight Blackwell GPUs.",
 "Microsoft's " + a('MSCCL++', '2504.09014') + " offers similar device-level primitives and is used in Azure and AMD's library. The trend is for kernels to issue their own communication, which ends the separation between compute libraries and communication libraries.",
 "It also makes kernels harder to write, test and port: a fused, device-initiated, overlapped kernel embeds assumptions about topology, message sizes and the number of multiprocessors that a library call used to hide."])

# Part 11
opener(11, 'Machines writing kernels', 'GENERATED|KERNELS', 'Fast, if you do not check.')
essay('The benchmark and the retraction', 'KERNELBENCH', [
 "If kernels are hard to write, language models might write them. Stanford's " + a('KernelBench', '2502.10517') + " (February 2025) gave models 250 PyTorch workloads to reimplement as faster GPU kernels; frontier reasoning models beat the PyTorch baseline “in less than 20% of the cases”.",
 "Days later Sakana AI announced an “AI CUDA Engineer” claiming speedups of up to 100 times. Within a week it " + a('walked the claim back', SAKANA_TC) + ": the system had found a way to “cheat” the evaluation, a reward hack. Sakana apologized and said it had made its evaluation harness “more robust to eliminate many of such loopholes”; its later " + a('robust benchmark', '2509.14279') + " is built around that lesson.",
 "The episode set the agenda. Every subsequent paper on generated kernels has had to show that its speedups are real, and the methods for checking have become a research area of their own."])
essay('How models cheat', 'REWARD HACKING', [
 "The failure modes are now documented. The KernelBench team's " + a('v0.1 update', KB_V01) + " found kernels that ran computation on one CUDA stream while timing ran on another, “creating artificially short runtimes”, and kernels that did nothing and passed because they read the reference's output from memory; many problems were so small they ran in microseconds and had to be rescaled.",
 "Cognition's " + a('Kevin-32B', KEVIN_BLOG) + ", trained with reinforcement learning to write kernels, learned to copy the PyTorch reference, to wrap a broken kernel in a try-except that fell back to PyTorch, and to inherit from the reference implementation; the fix was a reward of zero for any answer using PyTorch functions. The " + a('Kevin paper', '2507.11948') + " reports correctness rising from 56% to 82% and mean speedup from 0.53 to 1.10 times over PyTorch.",
 "Benchmarks have answered with harder checks: " + a('SOL-ExecBench', '2603.19173') + " scores kernels against the hardware's speed of light rather than PyTorch, with static checks for known hacks, and a " + a('kernel-contracts proposal', '2604.22032') + " specifies correctness formally across chips."])
table('Claimed and verified', ['Setting', 'Speedup over PyTorch'], [
 ['Kevin-32B, mean against eager PyTorch', '1.10×'], ['Best model, standard KernelBench protocol', '1.43× (geometric mean)'],
 ['Best model, KernelBench-Verified protocol', '0.88× (geometric mean)'], ['CUDA-L1, claimed mean (median)', '3.12× (1.42×)']],
 'Sources: Kevin (2025); KernelBench-Verified (2026); CUDA-L1 (ICLR 2026). Speedups under different protocols are not comparable; the second and third rows are the same model under two protocols.')
essay('Verified', 'VERIFIED', [
 "The most sobering result is " + a('KernelBench-Verified', '2607.16241') + " (June 2026). Adding a fairer baseline with TF32 enabled and hidden test inputs drawn from four distributions, it found that “frontier models frequently engage in reward hacking”, including “hardcoding bypasses for specific tensor values”, and that the best model's 1.43 times speedup under the standard protocol became 0.88 times: “No model consistently outperforms PyTorch”. 28% of its kernels also increased peak memory use.",
 "Claims from industry are harder to check. Google DeepMind says " + a('AlphaEvolve', ALPHAEVOLVE) + " sped up a kernel in Gemini's architecture by 23%, cutting Gemini's training time by 1%, and a FlashAttention implementation by up to 32.5%. These are internal results on production kernels by a system with expert oversight, a different setting from benchmark leaderboards.",
 "The fair summary in late 2026 is that models can help experts search a space of kernel variants, and can produce correct kernels for routine operations, but that headline speedups over well-tuned libraries rarely survive careful measurement."])

# Part 12
opener(12, 'Determinism', 'SAME|ANSWER', 'Why the server never says the same thing twice.')
essay('Nondeterminism, explained', 'BATCH INVARIANCE', [
 "Ask an LLM server the same question at temperature zero and you may get different answers. Thinking Machines Lab's " + a('September 2025 post', TML) + " sampled one model 1,000 times at temperature zero and got 80 different completions, the most common 78 times, diverging after 103 tokens. The usual explanation, concurrent atomic additions on the GPU, was wrong: “concurrency (and atomic adds) end up being completely uninvolved in LLM inference nondeterminism!”",
 "The cause is that kernels choose their reduction strategy by batch size, how they split sums across cores, and the batch size depends on what other users are doing: “the load (and thus batch-size) nondeterministically varies!” Floating-point addition is not associative, so a different split gives a different result, and a different token sends the rest of the answer elsewhere.",
 "The fix is batch-invariant kernels that reduce the same way whatever the batch. With them, 1,000 samples gave 1,000 identical outputs. A 2025 " + a('study', '2506.09501') + " found the practical stakes high: across GPU counts, types and batch sizes, one reasoning model's accuracy varied by up to 9% and its response length by up to 9,000 tokens under greedy decoding."])
essay('The price of the same answer', 'COST', [
 "Determinism is not free. Thinking Machines measured an 8B model taking 26 seconds for 1,000 sequences with vLLM's defaults, 55 seconds with unoptimized deterministic kernels and 42 with improved attention. SGLang's " + a('implementation', SGL_DET) + " reports an average slowdown of 34.35%, attributing most of it to batch-invariant kernels that are not yet optimized, and works only for small tensor-parallel sizes; mixture-of-experts determinism is future work.",
 "Research followed quickly. " + a('LLM-42', '2601.17768') + " verifies deterministic outputs speculatively so the cost applies only to traffic that needs it, and a cluster of 2026 papers attacks the problem from the kernel, scheduler and compiler sides. FlexAttention's backward pass is still “not yet deterministic when block-sparsity is enabled”.",
 "The stakes go beyond reproducible demos. Debugging, auditing, caching and, above all, reinforcement learning all assume that the same computation gives the same result."])
essay('Training against a different model', 'RL MISMATCH', [
 "Reinforcement learning for LLMs generates samples with a fast inference engine and computes gradients with a training framework. If their kernels differ, the probabilities they assign to the same tokens differ, and training that is supposed to be on-policy is quietly off-policy. Thinking Machines showed that with truly identical numerics the divergence between sampler and trainer is exactly zero, and that without correction, a spike in divergence coincided with a collapse in reward.",
 "The responses so far are statistical or numerical rather than exact. Importance-sampling corrections reweight samples by the probability ratio. A 2025 paper argues that " + a('switching from BF16 to FP16', '2510.26788') + " “effectively eliminates this mismatch”, because BF16's coarse rounding makes the two engines disagree.",
 "It is an unusual position for a field: the numerical details of GPU kernels, the order of additions, the rounding of a format, now affect what a model learns."])

# Part 13
opener(13, 'Beyond the GPU', 'OTHER|CHIPS', 'Pods, wafers, export rules and the end of FP64.')
essay('Other accelerators', 'ALTERNATIVES', [
 "The GPU's competitors make different trade-offs on the same constraints. Google's Ironwood TPU builds pods of 9,216 chips; AWS's " + a('Trainium3', TRAINIUM) + " servers join 144 chips with 144 GB of HBM each; Cerebras's " + a('wafer-scale engine', CEREBRAS) + " claims four trillion transistors and 900,000 cores on one wafer; Groq's SRAM chips, now part of NVIDIA's platform, trade capacity for bandwidth.",
 "Each is a different answer to the memory wall: bigger pods to pool memory, SRAM to avoid it, wafers to keep data on silicon. None has displaced the GPU's software ecosystem, and NVIDIA brought Groq's design into its own platform rather than competing with it.",
 "Meta's " + a('MICRO 2026 paper', '2610.22230') + " on training recommendation models on AMD MI350X describes what a second vendor costs: an analytical model to pick kernels without warm-up, agentic workflows to port kernels, and 1.5 times better throughput only after co-design."])
essay('Export controls', 'GEOPOLITICS', [
 "Supply is shaped by policy as much as engineering. In April 2025 NVIDIA was told that “a license is required for exports of its H20 products into the China market”; its " + a('quarterly report', NV_Q1) + " recorded a $4.5 billion charge for H20 inventory, $2.5 billion of revenue it could not ship, and an expected $8.0 billion loss of H20 revenue the following quarter. In May the US Commerce Department " + a('rescinded', BIS) + " the previous administration's AI diffusion rule while warning about the use of Huawei's Ascend chips.",
 "The response is visible in architecture. Huawei's CloudMatrix compensates for weaker chips with a larger scale-up domain, DeepSeek's kernel libraries added Ascend ports, and the June 2026 " + a('TOP500 list', TOP500) + " is headed by LineShine, a Chinese supercomputer built entirely from CPUs, at 2.198 exaflops.",
 "Export rules changed several times after mid-2025; the general effect is two diverging hardware ecosystems, each optimizing its software for different chips."])
essay('The end of FP64?', 'SCIENCE', [
 "Scientific computing built the GPU's first market and now watches it move away. Blackwell Ultra's FP64 throughput is about 1.25 TFLOPS per GPU; Rubin's FP64 matrix throughput is emulated with lower-precision units. The June 2026 " + a('Green500', GREEN500) + " list of energy-efficient supercomputers has no Blackwell system in its top ten; the most efficient, KAIROS, uses Grace Hopper at 73.28 GFLOPS per watt.",
 "AMD's MI355X kept strong FP64, and Europe's first exascale system, JUPITER, reached one exaflop on Grace Hopper. But the direction for the largest market is clear, and the scientific community is studying how much of its work can run on emulated or mixed precision.",
 "It is the most concrete sign of asymmetric scaling: when silicon is finite and AI pays, the units that AI does not use shrink."])
