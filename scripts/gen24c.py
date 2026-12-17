# Parts 10-14 of article 1.12 (inference), run from gen24.py via exec().
VLLM_V1 = 'https://vllm.ai/blog/2025-01-27-v1-alpha-release'
DYNAMO = 'https://developer.nvidia.com/blog/introducing-nvidia-dynamo-a-low-latency-distributed-inference-framework-for-scaling-reasoning-ai-models'
LLMD = 'https://cncf.io/blog/2026/03/24/welcome-llm-d'
CHARACTER = 'https://blog.character.ai/optimizing-ai-inference-at-character-ai/'
SGL_EP = 'https://lmsys.org/blog/2025-05-05-large-scale-ep/'
SGL_GB200 = 'https://lmsys.org/blog/2025-09-25-gb200-part-2'
SGL_GB300 = 'https://lmsys.org/blog/2026-02-19-gb300-longctx'
VLLM_EP = 'https://vllm.ai/blog/2025-12-17-large-scale-serving'
NVFP4 = 'https://developer.nvidia.com/blog/introducing-nvfp4-for-efficient-and-accurate-low-precision-inference/'
EPOCH_ENERGY = 'https://epoch.ai/gradient-updates/how-much-energy-does-chatgpt-use'
EPOCH_PRICE = 'https://epoch.ai/data-insights/llm-inference-price-trends'
MLPERF51 = 'https://mlcommons.org/2025/09/mlperf-inference-v5-1-results/'
MLPERF60 = 'https://mlcommons.org/2026/04/mlperf-inference-v6-0-results/'
INFERENCEMAX = 'https://newsletter.semianalysis.com/p/inferencemax-open-source-inference'
AZURE = 'https://github.com/Azure/AzurePublicDataset'

# Part 10
opener(10, 'Serving engines', 'THE|ENGINE', 'Batching without waiting.')
essay('Memory, not arithmetic', 'PAGED MEMORY', [
 "Generating a token means reading every weight of the model once, plus the stored keys and values, the KV cache, of every earlier token in the sequence. For one user this is hopelessly memory-bound: the chip's arithmetic sits idle while weights stream in. The only remedy is batching, reading the weights once for many users at a time. Serving engines exist to make batches as large as possible without making anyone wait.",
 "Two ideas from 2022–23 made modern serving possible. Continuous batching admits new requests at every step instead of waiting for a whole batch to finish. " + a('PagedAttention', '2309.06180') + ", the basis of vLLM, stores each sequence's KV cache in small fixed-size pages allocated on demand, like virtual memory, instead of reserving space for the longest possible output; it reported “near-zero waste in KV cache memory” and 2–4 times the throughput of earlier systems.",
 "Since 2024 these have become the baseline, and the frontier has moved to scheduling. " + a('Sarathi-Serve', '2403.02310') + " splits long prompts into chunks so that processing a new prompt does not stall the generation of everyone else; " + a('vLLM V1', VLLM_V1) + " (January 2025) made chunked prefill, prefix caching and speculative decoding one scheduler, with prefix caching on by default at under 1% cost."])
essay('Deadlines', 'SERVICE LEVELS', [
 "Users experience two latencies: time to first token, TTFT, and time per output token, TPOT, the rhythm of the stream after it starts. Throughput alone hides both, so " + a('DistServe', '2401.09670') + " defined goodput as the rate of requests served within both targets, and that metric now organizes the field. Under it, DistServe reported 7.4 times more requests or 12.6 times tighter targets than earlier systems.",
 "Averages are not enough either. " + a('Andes', '2404.16283') + " argued that streaming quality depends on whether tokens arrive faster than people read, and " + a('Llumnix', '2406.03243') + " at Alibaba migrates requests live between instances to cut tail latency “by an order of magnitude”. " + a('Fair scheduling', '2401.00588') + " between clients and " + a('scheduling under KV-cache limits', '2502.07115') + " have become problems for operations research.",
 "A quieter finding is that the CPU has become a bottleneck. vLLM V1 moved tokenization, scheduling and streaming into a separate process so they would overlap GPU work, and vLLM's 2026 work on rack-scale serving names CPU overhead as critical at the scale of a 72-GPU rack."])

# Part 11
opener(11, 'The KV cache', 'THE KV|CACHE', 'The resource that sets capacity.')
essay('Splitting prefill from decode', 'DISAGGREGATION', [
 "Processing a prompt, prefill, is compute-bound; generating tokens, decode, is memory-bound. Running both on the same GPUs makes them interfere: a long prefill stalls every decoding stream in the batch. " + a('Splitwise', '2311.18677') + " (Microsoft, ISCA 2024) and DistServe proposed running them on separate pools of GPUs, transferring the KV cache from one to the other; Splitwise claimed 1.4 times the throughput at 20% lower cost.",
 "Disaggregation went into production quickly. Moonshot AI's " + a('Mooncake', '2407.00079') + ", which serves its Kimi chatbot, pools CPU memory, SSD and network into a global KV cache around separate prefill and decode clusters, and won a best-paper award at FAST 2025; it reports handling 75% more requests under real workloads. NVIDIA's " + a('Dynamo', DYNAMO) + " (March 2025) and the Kubernetes-native " + a('llm-d', LLMD) + " made the design available to everyone.",
 "It is not always a win. " + a('LoongServe', '2404.09526') + " reports up to 5.81 times the throughput of disaggregation for long contexts with elastic sequence parallelism, and " + a('semi-PD', '2504.19867') + " splits compute but not storage. Dynamo's planner exists to decide, continuously, how many GPUs should do which job."])
essay('Keeping the cache', 'PREFIX REUSE', [
 "Much of what a model is asked to read it has read before: a system prompt, a document, the earlier turns of a conversation, an agent's growing context. If the KV cache for that prefix is kept, the work need not be repeated. SGLang's " + a('RadixAttention', '2312.07104') + " organizes cached prefixes as a tree; " + a('CachedAttention', '2403.19708') + " keeps them across conversation turns in a hierarchy of GPU memory, host memory and disk, cutting time to first token by up to 87%.",
 "A " + a('study of Alibaba Cloud\'s production traffic', '2506.02634') + " found reuse skewed across requests, predictable by request category, and achievable with a “moderate” cache size. " + a('LMCache', '2510.09665') + " turns the KV cache into a shared layer across engines and reports up to 15 times higher throughput on multi-round workloads.",
 "Character.AI " + a('described', CHARACTER) + " in 2024 how it serves about 20,000 queries per second, about 20% of Google Search's request volume by its estimate, at under a cent per hour of conversation, and claims a 33-fold cut in serving cost since 2022."])
essay('Smaller caches', 'COMPRESSION', [
 "The cache can also be made smaller. Architecture is the most effective lever: DeepSeek-V2's " + a('multi-head latent attention', '2405.04434') + " stores a compressed latent instead of full keys and values, cutting the KV cache by 93.3% against DeepSeek 67B, and later " + a('DeepSeek-V3.2', '2512.02556') + " added sparse attention for long contexts.",
 "Quantizing the cache is the second lever: " + a('KIVI', '2402.02750') + " stores it in 2 bits, keys per channel and values per token, and " + a('KVQuant', '2401.18079') + " aims at ten-million-token contexts. Evicting unimportant tokens is the third: " + a('SnapKV', '2404.14469') + " and " + a('DuoAttention', '2410.10819') + " keep only the tokens or heads that matter.",
 "The catch is reuse. " + a('SCBench', '2412.10319') + " found that methods with sub-linear memory “suffer in multi-turn scenarios”: a cache pruned for one question may lack what the next question needs. Compression and reuse pull in opposite directions."])

# Part 12
opener(12, 'Mixture of experts', 'EXPERTS|AT SCALE', 'One forward pass, hundreds of GPUs.')
essay('A day at DeepSeek', 'DEEPSEEK', [
 "In February 2025 DeepSeek " + a('published', DEEPSEEK_DAY6) + " the most detailed public account of a production LLM service. Over 24 hours its V3 and R1 models ran on an average of 226.75 nodes of eight H800 GPUs, peaking at 278. They processed 608 billion input tokens, 56.3% of them served from an on-disk KV cache, and generated 168 billion output tokens.",
 "Decoding was spread across 18-node units with expert parallelism of 144: each GPU held two routed experts and one shared expert, so every token's forward pass touched many GPUs. Each node produced about 14,800 output tokens per second while users saw 20–22 tokens per second each.",
 "DeepSeek put the day's cost at $87,072, assuming $2 per H800-hour, and its theoretical revenue at $562,027 if every token were billed at R1 prices, a “cost profit margin” of 545%. It added that actual revenue is “substantially lower”, because V3 is cheaper, much use is free, and night-time discounts apply. The figures are DeepSeek's own."])
table('A day of serving, February 27–28, 2025', ['Item', 'Value'], [
 ['Input tokens', '608 billion'], ['of which served from KV cache', '342 billion (56.3%)'], ['Output tokens', '168 billion'],
 ['Nodes (8 × H800), average / peak', '226.75 / 278'], ['Output per node, decode', 'about 14,800 tokens/s'], ['Speed per user', '20–22 tokens/s'],
 ['Cost at $2 per GPU-hour', '$87,072'], ['Theoretical revenue at list price', '$562,027']],
 'DeepSeek\'s own figures from its February 2025 Open Source Week; all are company claims.')
essay('Wide expert parallelism', 'WIDE-EP', [
 "Open-source engines reproduced the design within months. SGLang " + a('reported', SGL_EP) + " DeepSeek serving on 96 H100s with prefill and decode disaggregated and experts spread across 72 GPUs, 22,300 output tokens per second per node, and listed its limits honestly: two to five seconds to the first token and about 100 ms between tokens, “not yet suitable” for real-time use. On " + a('GB200 racks', SGL_GB200) + " it reports 13,386 output tokens per second per GPU with four-bit experts.",
 "vLLM's " + a('wide-EP work', VLLM_EP) + " reached about 2,200 tokens per second per H200. Its later work on GB300 racks names the core difficulty: “Wide-EP decode synchronizes all ranks at every layer, so one slow rank stalls the instance.” The straggler problem of training returns in serving.",
 "Load balance is the other. Experts are not equally popular, and popularity shifts with the traffic; DeepSeek's load balancer replicates hot experts, but SGLang notes it was tested only on in-distribution data. ByteDance's " + a('MegaScale-Infer', '2504.02263') + " and StepFun's " + a('Step-3', '2507.19427') + " go further, putting attention and experts on different GPUs."])
table('Decode throughput, claimed', ['System', 'Hardware', 'Output tokens/s per GPU'], [
 ['DeepSeek production average', 'H800', 'about 1,850'], ['SGLang, isolated test', 'H100', 'about 2,790'], ['vLLM wide-EP', 'H200', 'about 2,200'],
 ['SGLang, BF16 attention, FP8 experts', 'GB200', '9,087'], ['SGLang, FP8 attention, FP4 experts', 'GB200', '13,386']],
 'DeepSeek-V3/R1-class models under different conditions; not directly comparable. Sources: DeepSeek; SGLang (May and September 2025); vLLM (December 2025).')

# Part 13
opener(13, 'Reasoning and agents', 'LONGER|THOUGHTS', 'More tokens per answer, more context per call.')
essay('Thinking costs', 'REASONING', [
 "Reasoning models answer after writing long hidden chains of thought, so the tokens per request grow and vary. An " + a('empirical study', '2510.18672') + " of serving reasoning models found “significant memory usage and fluctuations” and straggler requests, and that some standard optimizations, prefix caching and KV-cache quantization among them, “may even degrade accuracy or serving performance” for small reasoning models.",
 "A 2025 systems " + a('analysis of test-time scaling', '2509.19645') + " summarizes the tension: “compute-optimal is not always system-optimal”. Methods that look efficient in FLOPs, many samples, long searches, can be inefficient on real hardware because they are memory-bound and hard to batch. Work presented at HPCA 2026 on " + a('the cost of dynamic reasoning', '2506.04301') + " finds agents show “rapidly diminishing returns, widening latency variance, and unsustainable infrastructure costs”.",
 "Speculative decoding helps where it can: a small draft model or extra prediction heads propose several tokens and the large model checks them at once. " + a('EAGLE-3', '2503.01840') + " reports up to 6.5 times speedup, but only 1.38 times throughput at batch size 64. DeepSeek-V3's own multi-token prediction head is accepted 85–90% of the time and gives 1.8 times the tokens per second."])
essay('What agents do to servers', 'AGENT TRACES', [
 "Agents call models in loops, re-sending a growing context each time. " + a('TraceLab', '2606.30560') + ", a June 2026 study of about 4,300 coding-agent sessions from Claude Code and Codex, found a global prefix-cache hit rate of 95.7% and a median step of about 119,000 prefix tokens, 875 new tokens and 214 generated tokens. Its headline: “Prefix tokens, not generation, account for the majority of cost”, 59.5% of it.",
 "Human think time was 92.3% of wall-clock time, and cache misses rose after idle gaps of about five minutes, as caches were evicted while people read. " + a('Sutradhara', '2601.12967') + ", a 2026 study of tool-using agents, found tool calls took 30–85% of the time to the first rendered token, and that “KV cache hit rates collapse despite substantial context reuse” under concurrency.",
 "An " + a('IISWC 2026 characterization', '2605.26297') + " concludes that agentic workloads “are not simply long-prompt workloads”. They are decode-heavy, long-lived and stateful, and they turn the KV cache from a per-request buffer into something closer to a session store, with eviction, tiering and pricing problems of its own."])

# Part 14
opener(14, 'Energy and cost', 'WATTS AND|DOLLARS', 'What a prompt costs.')
essay('A quarter of a watt-hour', 'PER PROMPT', [
 "In August 2025 Google " + a('measured', '2508.15734') + " the median Gemini Apps text prompt at 0.24 Wh, counting accelerators (0.14 Wh), host CPUs and memory (0.06), idle reserved machines (0.02) and data-center overhead (0.02). Counting only active accelerators, the method many estimates use, gives 0.10 Wh. It reported a 33-fold fall in energy per prompt in one year, most of it from model and software improvements.",
 "Other figures cluster nearby: Sam Altman's " + a('claim', 'https://blog.samaltman.com/the-gentle-singularity') + " of about 0.34 Wh per average ChatGPT query, and Epoch AI's " + a('estimate', EPOCH_ENERGY) + " of about 0.3 Wh for a typical GPT-4o query, rising to about 40 Wh with a 100,000-token input. The " + a('ML.ENERGY benchmark', '2505.06371') + " measures open models directly, and its 2026 " + a('analysis', '2601.22076') + " finds the type of task changes energy per response by a factor of 25.",
 "The boundary is the argument. Google's two methods differ by 2.4 times on the same prompt; per-prompt figures hide the long reasoning and long-context requests that cost one or two orders of magnitude more; and none of the large providers' fleets can be measured independently."])
image('Energy per query', 'energy', 480, 'Estimates of energy per AI query in watt-hours (logarithmic, vertical 0.1 to 100): Google\'s accelerator-only and full measurements for a median Gemini prompt (0.10, 0.24), Altman\'s ChatGPT claim (0.34), Epoch AI\'s estimates for a typical GPT-4o query (0.3), a 10,000-token input (2.5) and a 100,000-token input (40).', 'threshold')
essay('Cheaper every year', 'PRICES', [
 "Prices have fallen faster than energy. Epoch AI " + a('finds', EPOCH_PRICE) + " that the price of reaching a fixed level of performance fell between 9 and 900 times per year depending on the benchmark, with GPT-4-level performance on a hard science test falling 40 times a year, though it cautions that the fastest falls are the most recent and may not persist.",
 "Benchmarks now try to measure what operators pay. MLPerf Inference " + a('v5.1', MLPERF51) + " added its first reasoning benchmark, DeepSeek-R1, and " + a('v6.0', MLPERF60) + " in April 2026 an interactive R1 scenario and multi-node systems up to 72 nodes. SemiAnalysis's " + a('InferenceMAX', INFERENCEMAX) + " runs nightly and reports throughput against speed per user, cost per million tokens and tokens per megawatt; it claims a GB200 rack delivers about eight times the tokens per megawatt of H200s on DeepSeek-R1.",
 "Real workloads remain scarce. Public traces, " + a('Azure\'s', AZURE) + ", " + a('BurstGPT', '2401.17644') + " and Alibaba's " + a('ServeGen', '2505.09999') + ", show bursty, heterogeneous traffic; ServeGen finds that generating load naively under-provisions by about 50%. Most published speedups are measured on synthetic workloads."])
