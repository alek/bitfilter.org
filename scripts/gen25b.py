# Parts 6-13 of article 2.01, run from gen25.py via exec().
PR = lambda n: f'https://github.com/ggml-org/llama.cpp/pull/{n}'
KT_BLOG = 'https://lmsys.org/blog/2025-10-22-KTransformers'
SGL_CPU = 'https://www.lmsys.org/blog/2025-07-14-intel-xeon-optimization'
PT28 = 'https://pytorch.org/blog/high-performance-quantized-llm-inference-on-intel-cpus-with-native-pytorch/'
IPEX = 'https://github.com/intel/intel-extension-for-pytorch'
KLEIDI = 'https://newsroom.arm.com/blog/arm-kleidi'
ET_KLEIDI = 'https://pytorch.org/blog/bringing-generative-ai-to-the-masses-with-executorch-and-kleidiai/'
BITNET_REPO = 'https://github.com/microsoft/BitNet'
OPENVINO = 'https://huggingface.co/blog/deploy-with-openvino'
KT_DOI = '10.1145/3731569.3764843'
MILES = 'https://www.lmsys.org/blog/2026-10-22-miles-mi355x-agentic-rl'
NEBIUS = 'https://nebius.com/blog/posts/in-agentic-rl-faster-tokens-are-not-enough'

# Part 6
opener(6, 'Quantization', 'FEWER|BYTES', 'The fastest byte is the one not read.')
essay('A format a month', 'LLAMA.CPP', [
 "Local inference on CPUs in 2024–2026 mostly meant llama.cpp and its ggml library, directly or through tools built on them such as Ollama. Its development history, written in pull requests, is the most detailed public record of what makes CPUs fast for language models. The 2023 k-quants offered 2- to 6-bit formats; in January 2024 " + a('“SOTA 2-bit quants”', PR(4773)) + " added a true 2-bit format at 2.0625 bits per weight.",
 "The result was a plain demonstration of the bandwidth law: on a Ryzen 5975WX, a 7B model generated 24.3 tokens per second at 2 bits against 15.4 at 4 bits. The " + a('IQ4_XS format', PR(5747)) + " gave smaller gains, 15.8 against 14.5 tokens per second on a Ryzen 7950X, and its author noted that CPU performance for a 3-bit variant was “pretty bad”: codebook formats save bytes but cost instructions to decode.",
 "That trade-off, bytes against instructions, runs through all CPU quantization. Below about four bits, unpacking the weights can cost more time than reading them, and a format that wins on a bandwidth-starved laptop can lose on a server with bandwidth to spare."])
table('Fewer bytes, faster tokens', ['CPU', 'Format (bits per weight)', 'Tokens/s', 'Q4_0 tokens/s'], [
 ['Ryzen 5975WX', 'IQ2_XXS (2.06)', '24.3', '15.4'], ['Ryzen 7950X, AVX2', 'IQ4_XS (4.25)', '15.8', '14.5'], ['M2 Max CPU, NEON', 'IQ4_XS (4.25)', '28.8', '28.2']],
 'Generation speed for a 7B LLaMA model in llama.cpp, from the pull requests that introduced each format (2024).')
essay('Layout is speed', 'REPACKING', [
 "How weights are arranged in memory matters as much as how many bits they use. Arm engineers' " + a('2024 kernels', PR(5780)) + " interleaved 4-bit blocks so that dot-product and matrix-multiply instructions could consume them directly; on AWS Graviton3 they reported 2.5 times faster prompt processing and twice the generation speed.",
 "At first these layouts needed special file types. In late 2024 llama.cpp began " + a('repacking weights at load time', PR(9921)) + ": the same file, rearranged in memory for the CPU it runs on. On Graviton3 with a 3B model, prompt processing went from 38.03 to 110.84 tokens per second and generation from 16.95 to 39.42. A " + a('later refactoring', PR(10446)) + " removed the special file types entirely.",
 "llama.cpp now builds variants of its CPU backend for different instruction sets and " + a('picks the best at runtime', PR(10606)) + ". " + a('AMX support', PR(8998)) + " arrived in October 2024 and Arm's KleidiAI kernels, with SME paths, in " + a('February 2025', PR(11390)) + ". The format on disk has become independent of the format in the core."])
essay('What bits cost', 'QUALITY', [
 "Quantization is not free. An " + a('Intel and Hugging Face guide', OPENVINO) + " reports word perplexity for Llama 3.1 8B of 7.3366 in FP32, 7.3463 at 8 bits and 7.8288 at 4 bits: eight bits are nearly lossless, four are measurably worse.",
 "Whether a bigger model at fewer bits beats a smaller one at more is an empirical question, and a " + a('2025 evaluation of on-device models', '2505.15030') + " found a threshold: “Heavily quantized large models consistently outperform smaller, high-precision models”, down to about 3.5 effective bits per weight.",
 "Energy does not follow bytes simply. A " + a('2026 study on phones', '2603.26603') + " found that importance-aware quantization yields “negligible energy savings” over standard methods. The cheapest model in bytes is not always the cheapest in joules, because unpacking and re-reading also cost energy."])

# Part 7
opener(7, 'Lookup tables and ternary weights', 'LOOK IT|UP', 'Replacing multiplication with memory.')
essay('Tables instead of multipliers', 'T-MAC', [
 "When weights have only one to four bits, there are few possible weight patterns, and their products with the activations can be precomputed. Microsoft Research's " + a('T-MAC', '2407.00088') + " (EuroSys 2025) does exactly this: it builds small tables of activation partial sums and indexes them with weight bits, so a matrix-vector product becomes a series of lookups with no dequantization, and the cost falls linearly with the bit-width.",
 "It reports “up to 4x increase in throughput and 70% reduction in energy consumption compared to llama.cpp”, and a 3B ternary model at 30 tokens per second on one core of an M2 Ultra and 11 on a Raspberry Pi 5.",
 "Lookup tables work best one token at a time. Its successor, " + a('Vec-LUT', '2512.06443') + ", found that scalar lookups “underutilize memory bandwidth” when many tokens are processed together, and reorganized them across tokens, reporting up to 4.2 times over the best baselines and that with lookup-table inference “CPUs run these ultra-low-bit LLMs even faster than NPUs”."])
table('CPU against NPU and GPU, Llama 2 7B', ['Device', 'Bits', 'T-MAC on CPU', 'llama.cpp CPU', 'NPU', 'GPU'], [
 ['Surface Laptop 7 (Snapdragon X Elite)', '2', '31.83', '9.39', '–', '–'], ['Surface Laptop 7', '4', '21.63', '10.64', '10.40', '–'],
 ['OnePlus 12', '2', '16.62', '6.95', '–', '1.72'], ['Jetson AGX Orin', '2', '15.62', '7.08', '–', '20.03'], ['Jetson Orin NX', '2', '11.41', '3.20', '–', '7.94']],
 'Tokens per second, from the T-MAC paper (EuroSys 2025). On AGX Orin, energy per token was 2.12 J with llama.cpp on the CPU, 0.66 J with T-MAC and 1.54 J on the GPU.')
essay('One and a half bits', 'BITNET', [
 "Microsoft's BitNet line goes further: models trained from the start with ternary weights, −1, 0 or 1, about 1.58 bits each. The " + a('2024 paper', '2402.17764') + " that introduced BitNet b1.58 argued such models could match full precision; " + a('BitNet b1.58 2B4T', '2504.12285') + ", released in April 2025, is billed as the first open-source native 1-bit model at the 2-billion-parameter scale, trained on 4 trillion tokens.",
 "Its CPU runtime, bitnet.cpp, " + a('claims', '2410.16144') + " speedups of 2.37 to 6.17 times on x86 and 1.37 to 5.07 times on Arm over full-precision llama.cpp, and its " + a('repository', BITNET_REPO) + " claims it can run a 100-billion-parameter BitNet model on a single CPU at 5–7 tokens per second. No such model has been released; the figure is a kernel projection, and a claim.",
 "The bottleneck is the supply of models, not kernels. Ternary networks must be trained as such, and the largest released is small. Intel Labs' " + a('2026 work', '2609.16338') + " on denser ternary layouts gains up to 1.18 times in decode on CPUs simply by storing fewer bits per weight: even at 1.58 bits, bytes still decide."])

# Part 8
opener(8, 'Sparsity', 'READ|LESS', 'Skip the neurons that do nothing.')
essay('Hot and cold neurons', 'ACTIVATION SPARSITY', [
 "In many networks most neurons in a layer produce near-zero outputs for any given token, and which ones fire is predictable. " + a('PowerInfer', '2312.12456') + " (SOSP 2024) exploits this by keeping frequently active “hot” neurons on a GPU and computing the cold ones on the CPU, reporting up to 11.69 times llama.cpp's speed on a consumer GPU. " + a('PowerInfer-2', '2406.06282') + " brought the idea to phones, serving a 47B model at 11.68 tokens per second.",
 "Modern activation functions are less naturally sparse. " + a('Turbo Sparse', '2406.05955') + " retrained models with a new activation so that only 2.5 to 4.3 billion parameters are active per token, while the training-free " + a('TEAL', '2408.14690') + " (ICLR 2025) reaches 40–50% sparsity by thresholding activations by magnitude.",
 "Apple's " + a('LLM in a flash', '2312.11514') + " used the same predictability to run models twice the size of DRAM by loading only the needed rows from flash storage, reporting 4–5 times faster inference on CPU than naive loading."])
essay('Models built for CPUs', 'CO-DESIGN', [
 "The newest step is to design the model for the processor rather than the reverse. " + a('SmallThinker', '2507.20984') + " (2025) is a family of models trained for local deployment: fine-grained experts and sparse feed-forward layers to read fewer weights, a router placed before attention so experts can be fetched from storage in advance, and a hybrid positional scheme to shrink the KV cache. Its authors report both models above 20 tokens per second on ordinary consumer CPUs, with 1 GB and 8 GB of memory.",
 "Intel Labs' " + a('SparAMX', '2502.12444') + " shows the same thinking on servers: unstructured weight sparsity combined with AMX kernels cut end-to-end latency by 1.42 times against stock PyTorch on Sapphire Rapids.",
 "The pattern across this section is that CPUs reward models that read few bytes per token, and the cheapest way to read few bytes is to train for it. Mixture-of-experts models, which activate a small fraction of their weights by design, are the most widely deployed example."])

# Part 9
opener(9, 'Hybrid CPU and GPU', 'SPLIT|THE WORK', 'Experts in DRAM, attention on the GPU.')
essay('Experts on the CPU', 'KTRANSFORMERS', [
 "A mixture-of-experts model has a natural split. Attention and shared layers run for every token and are compute-heavy: put them on the GPU. The routed experts are huge in total but each token uses a few: keep them in cheap CPU memory and compute them there, instead of copying them across PCIe. " + a('Fiddler', '2402.07033') + " (ICLR 2025) showed the idea; llama.cpp added an " + a('option', PR(11397)) + " in April 2025 whose canonical use is “to force the experts in MoE models to stay on the CPU”.",
 "The " + a('KTransformers', KT_DOI) + " project of Tsinghua University's KVCache.AI team and Approaching AI (SOSP 2025) built a full system around it, with AMX kernels for the experts and asynchronous scheduling between CPU and GPU, and reports 4.62 to 19.74 times faster prefill and 1.25 to 4.09 times faster decode than existing systems. Its " + a('SGLang integration', KT_BLOG) + " ran DeepSeek-R1 on eight L20 GPUs plus Xeon CPUs, and found NUMA-aware parallelism worth up to 63% more decode throughput.",
 "The asymmetry is the familiar one: prompts benefit enormously from the CPU's matrix units, generation only modestly, because it is bound by memory bandwidth. " + a('HybriMoE', '2504.05897') + ", " + a('MoE-Lightning', '2411.11217') + " and " + a('TriMoE', '2603.01058') + ", which adds near-memory processing for the coldest experts, refine where each expert should live."])
table('Hybrid systems, as reported', ['System', 'Prompt speed-up', 'Generation speed-up'], [
 ['KTransformers (SOSP 2025)', '4.62–19.74×', '1.25–4.09×'], ['SGLang CPU backend vs llama.cpp', '6–14× (first token)', '2–4× (per token)'],
 ['HybriMoE (DAC 2025), average', '1.33×', '1.70×'], ['Fiddler (ICLR 2025)', '1.30× (long prompts)', '1.26× (one request)']],
 'Each against its own baselines and hardware; not directly comparable.')
essay('Attention on the CPU', 'KV OFFLOAD', [
 "Long contexts move the problem to the KV cache. " + a('NEO', '2411.01142') + " offloads part of attention and its cache to the host CPU, reporting up to 7.5 times higher throughput on a T4 GPU but only 14% on an H100: the weaker the GPU, the more the CPU helps. " + a('FastDecode', '2403.11421') + " runs KV-cache attention on CPUs across nodes.",
 "Others approximate. " + a('MagicPIG', '2410.16179') + " samples which cached tokens to attend to using locality-sensitive hashing on the CPU, and " + a('RetroInfer', '2505.02922') + " treats the cache as a vector index in CPU memory, reporting 12.2 times over sparse-attention baselines at a million tokens.",
 "The ISCA 2025 LIA system combines both directions with an H100, AMX on Sapphire or Granite Rapids, and CXL memory, reporting up to 19 times lower latency than single-GPU offloading on Granite Rapids. The common lesson is that CPU memory is a tier of the GPU's memory hierarchy now, and CPU cores are the cheapest compute next to it."])

# Part 10
opener(10, 'Software stacks', 'THE|STACK', 'Kernels, compilers and a retirement.')
essay('A server CPU serving DeepSeek', 'SGLANG ON XEON', [
 "In July 2025 Intel's PyTorch team " + a('described', SGL_CPU) + " a CPU backend for SGLang on two Xeon 6980P sockets with MRDIMMs. Serving DeepSeek-R1, all 671 billion parameters in INT8, at one request with 1,024 tokens in and out, time to first token fell from 24.5 seconds with llama.cpp to 1.9 seconds, and time per output token from 172 ms to 68 ms, about 15 tokens per second.",
 "The INT8 mixture-of-experts kernel reached “85% memory bandwidth efficiency”, about 1.45 TB/s effective across both sockets. That is the ceiling: once kernels use 85% of the memory bandwidth, generation can only get faster by reading fewer bytes.",
 "PyTorch itself now does much of this work. " + a('PyTorch 2.8', PT28) + " compiles quantized LLM layers on Xeon into template GEMM kernels using AMX and AVX-512, and claims performance that “can reach the same level or even better in some cases” than vLLM on a single node."])
table('SGLang against llama.cpp on two Xeon 6980P', ['Model', 'First token, llama.cpp', 'First token, SGLang', 'Per token, llama.cpp', 'Per token, SGLang'], [
 ['DeepSeek-R1 671B, INT8', '24,547 ms', '1,885 ms', '172 ms', '68 ms'], ['Qwen3-235B-A22B, INT8', '16,806 ms', '1,164 ms', '215 ms', '52 ms'],
 ['DeepSeek-R1-Distill-Llama-70B, INT8', '20,307 ms', '2,638 ms', '195 ms', '77 ms'], ['Llama 3.2 3B, BF16, one socket', '1,660 ms', '268 ms', '55 ms', '17 ms']],
 'One request, 1,024 input and 1,024 output tokens. Intel PyTorch team, LMSYS blog, July 2025; vendor measurements.')
essay('Consolidation', 'COMPILERS', [
 "The CPU software stack consolidated in 2025–26. Intel " + a('ended active development', IPEX) + " of its separate PyTorch extension after release 2.8 and archived the repository on March 30, 2026, with most features upstreamed: the Intel CPU path is now stock PyTorch, its compiler and its quantization library. A " + a('2026 paper', '2608.18182') + " describes INT8 inference for small models built entirely on that native stack.",
 "On Arm, " + a('KleidiAI', KLEIDI) + " is a library of micro-kernels that Arm integrates into other frameworks rather than a framework itself: llama.cpp, XNNPACK, ONNX Runtime and ExecuTorch, where it became the default in 2025. On a Galaxy S24+, the " + a('PyTorch team', ET_KLEIDI) + " reported quantized Llama 3.2 1B at over 350 tokens per second for prompts and over 40 for generation.",
 "Two philosophies of tuning coexist. PyTorch's compiler searches candidate kernels at compile time; llama.cpp chooses its backend by CPU feature at load time and repacks weights to match. Both aim at the same targets, AMX tiles, SME arrays, vector dot products, and the same hardware is now reached by half a dozen independent kernel libraries."])

# Part 11
opener(11, 'The CPU that feeds the GPU', 'THE|HOST', 'When the slow part is not the accelerator.')
essay('Starving the accelerator', 'HOST LIMITS', [
 "A " + a('2026 study', '2603.22774') + " of multi-GPU LLM serving puts the problem plainly: “multi-GPU performance often degrades not because GPUs are saturated, but because CPUs fail to keep them busy.” Delayed kernel launches, stalled communication and slow tokenization all come from too few CPU cores, and adequate provisioning cut time to first token by 1.47 to 7.11 times.",
 "Training pipelines show the same. The " + a('Lotus characterization', 'https://kexinrong.github.io/papers/lotus-iiswc24.pdf') + " of data preprocessing (IISWC 2024) found the main training process waiting more than 500 ms for 30.84–100% of batches in MLPerf pipelines, longer than the GPU's own time per batch. Meta's " + a('SPDL', '2504.20067') + " replaced PyTorch's data loader with a thread pool and reports 74% faster iteration with 38% less CPU.",
 "Even NVIDIA's coupled superchips are affected: an " + a('ISPASS 2025 study', '2504.11750') + " found that GH200 “remains CPU-bound up to 4x larger batch sizes” than PCIe systems because of how its CPU launches kernels. As accelerators speed up, the host's share of every step grows."])
essay('Tools, sandboxes and rewards', 'AGENTS', [
 "Agents and reinforcement learning added a new CPU workload: running the code, browsers and tools the model calls. A " + a('CPU-centric analysis', '2511.00739') + " of agentic workloads found tool processing on the CPU taking “up to 88% of the end-to-end latency”. DeepSeek " + a('describes', '2609.22978') + " a sandbox platform serving about three million sandboxes a day, with over 380,000 running at once.",
 "Training agents makes sandboxes part of the training loop. An " + a('AMD and LMSYS report', MILES) + " on training coding agents found the inference engines using at most 23% of their KV cache: “the limit was sandbox concurrency, not GPUs”, and 3.1% of trajectories failed for infrastructure reasons and scored zero. " + a('Nebius', NEBIUS) + " cut batch collection time by 66.9% with changes that included giving sandboxes and model servers separate CPU cores.",
 "This is the workload NVIDIA's Vera and Microsoft's Cobalt 200 are marketed for, and the one for which the right number of CPU cores per GPU is least understood. An infrastructure error in a sandbox is not just lost time: it is a wrong reward."])

# Part 12
opener(12, 'Training on CPUs', 'TRAIN|ON CPU', 'Rare, slow, and occasionally sensible.')
essay('An honest finding', 'TRAINING', [
 "There is little serious 2024–26 work on training language models on CPUs. llama.cpp " + a('removed', PR(8669)) + " its old training examples in July 2024 as no longer working and " + a('restored training', PR(10544)) + " in May 2025, noting that “CPU training seems to work”: one epoch over a small benchmark took about a minute for a tiny model and about 20 hours and 100 GB of memory for Llama 3 8B.",
 "The serious uses are partial. ZeRO-Offload and its successors run the optimizer on the CPU while the GPU computes gradients; SuperOffload's Grace-optimized Adam is the 2025 version. KTransformers added fine-tuning that keeps a mixture-of-experts model's experts on the CPU and claims six to twelve times the speed of ZeRO-Offload on its benchmarks, without peer-reviewed numbers yet.",
 "The sparse-training line of research that promised CPU-native training around 2020 has gone quiet. Training is compute-bound and batched, the regime where GPUs' advantage is largest; CPUs earn their place in training by holding state and running the parts that do not fit."])

# Part 13
opener(13, 'Phones, laptops and energy', 'AT THE|EDGE', 'Small devices, contested measurements.')
essay('In your pocket', 'MOBILE', [
 "A " + a('2024 study', '2410.03613') + " of LLMs on commercial phones and tablets measured the CPU's place on small devices. Apple's M1 CPU generated about 10 tokens per second, while phones with older Arm cores managed only 2 to 4. On a Xiaomi tablet, Llama 2 7B decoded at 4.51 tokens per second on the CPU and 7.33 on the GPU, which also used half the energy per token.",
 "Contention is severe on phones. With eight threads and an object-detection app running in the background, decode speed “collapses by more than 90%”, and the small efficiency cores often hurt rather than help. Our own laptop measurements in Part 14 show a similar collapse when every core is used.",
 "On phones the trend is to hand prompts to NPUs and GPUs, as in " + a('HeteroInfer', '2501.14794') + ", while lookup-table work argues the CPU wins for ultra-low-bit generation. Both may be right: they optimize different phases."])
essay('Joules per token', 'ENERGY', [
 "Rigorous CPU-against-GPU energy comparisons are rare. The T-MAC paper's measurements on a Jetson board, 0.66 J per token for its CPU kernels against 1.54 J for the GPU, are among the few with matched models. A " + a('profiling study', '2407.16893') + " across deployment frameworks finds “substantial disparities” in energy for the same model.",
 "Many headline claims rest on weak methods: assumed system power, nominal GPU power, mismatched batch sizes. A GPU at batch one wastes most of its power; a GPU serving hundreds of users is far more efficient per token than any CPU. Comparisons that do not state batch size, power boundary and software stack are not comparisons.",
 "What is clear is that energy follows bytes moved more than operations performed. The most energy-efficient CPU inference reads few bytes per token, uses few cores well, and avoids repeated unpacking, which is also what makes it fast."])
