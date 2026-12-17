# Part 5 (memory, reordered) and part 6 (the KV cache) of article 2.10, run from gen34.py via exec().
KV = D['kv']; PG = D['paging']; PF = D['prefix']; FE = D['fetch']['cases']; BL = D['blend']; QU = D['quant']
def kib(b): return f'{b / 1024:,.1f} KiB'
f70 = FE['Llama 3.1 70B']; r70 = f70['rows'][1]

# Part 5
opener(5, 'Memory, reordered', 'FAR|MEMORY', 'When the network is faster than the disk.')
essay('The ladder breaks', 'LADDER', [
 "The classic memory hierarchy is a ladder: registers, caches, DRAM, disk, network, each rung about ten times slower and larger than the one above. Every operating-system and database textbook assumes it. AI hardware has broken it in two places.",
 "First, another machine's memory over RDMA (about 2 µs, 50–100 GB/s per card) is now closer than a local SSD (tens of microseconds, about 14 GB/s per drive). Second, another GPU's memory over NVLink (around 1 µs, hundreds of GB/s) is closer than the host's own DRAM over PCIe. For a GPU, the nearest large memory is a neighbor's HBM, and the local CPU is far away.",
 "Database researchers saw the first change coming. Binnig and colleagues' " + a('The End of Slow Networks', SLOWNET) + " (2015, VLDB 2016) argued that once network bandwidth approaches memory bandwidth, distributed systems should stop being designed to avoid the network. In GPU clusters that point has arrived, and it now applies inside the server as well as between servers."])
table('Where a byte can live, seen from a GPU', ['Tier', 'Capacity per GPU', 'Bandwidth', 'Typical use'], [
 ['Own HBM', '80–288 GB', '3–8 TB/s', 'Weights, active KV cache'],
 ['Peer HBM over NVLink', 'up to 71 more GPUs in NVL72', '0.9–1.8 TB/s', 'Tensor and expert parallelism; KV sharing'],
 ['Grace LPDDR5X over NVLink-C2C', 'about 480 GB per Grace CPU', '900 GB/s', 'KV offload, optimizer state'],
 ['Host DDR5 over PCIe', '128–512 GB', '~50 GB/s', 'KV offload, staging'],
 ['CXL memory expander', 'hundreds of GB', '~20–60 GB/s per device', 'Cold tiers on the host'],
 ['Remote DRAM over RDMA', 'cluster-wide pool', '50–100 GB/s per card', 'Shared KV pools (Mooncake)'],
 ['Local NVMe', 'several TB', '7–14 GB/s per drive', 'Model files, KV spill'],
 ['Disaggregated NVMe over RDMA', 'petabytes', 'aggregate TB/s', 'Checkpoints, datasets, KV (3FS)']],
 'Rounded orders of magnitude for 2025–2026 hardware, per GPU unless stated. The ordering, not the exact figures, is the point.')
essay('CXL', 'CXL', [
 "Compute Express Link runs over the PCIe physical layer and adds cache-coherent memory semantics. A CXL Type 3 device is a memory expander: DRAM behind a CXL controller, which Linux sees as a NUMA node with no CPUs, one hop further away than local DRAM. CXL 2.0 added switching and pooling, and 3.x adds fabrics and memory shared between hosts. The kernel's " + a('CXL driver', K_CXL) + " handles enumeration, regions and error handling.",
 "Microsoft's " + a('Pond', POND) + " (ASPLOS 2023) made the economic case for cloud servers: much of a server's DRAM is stranded, allocated but idle. Pond's authors report that pooling across a few sockets could cut DRAM needs by about 7%, with performance within 1–5% of local memory, given a model that predicts which virtual machines tolerate the extra latency. Meta's " + a('TPP', TPP) + " handled placement inside the kernel.",
 "For GPU hosts CXL is less central than it once seemed, because the GPU sees CXL memory only through the host, and the host link is the bottleneck. Its realistic role is a cheaper, larger tier of host memory for KV offload and data loading. Coherent CPU-GPU links such as NVLink-C2C attack the same problem from the GPU side."])
essay('Far memory over RDMA', 'FAR', [
 "Before CXL, researchers built far memory over RDMA. " + a('Infiniswap', INFINISWAP) + " (NSDI 2017) used remote machines' idle memory as a swap device. Fastswap and others moved the swap path closer to the hardware. " + a('LegoOS', LEGOOS) + " (OSDI 2018) went further and split an operating system into processor, memory and storage components that talk over RDMA. " + a('AIFM', AIFM) + " (OSDI 2020) moved from pages to objects, letting the program say what to fetch, with a runtime that prefetches and evicts.",
 "The lessons carried over to AI serving. Page-granularity far memory loses to the fault path: a 4 KiB page fault costs microseconds of kernel work before the 2 µs network read even starts. Systems that know their access pattern, as an inference engine knows which KV blocks the next step needs, do better by moving large blocks explicitly and in advance.",
 "That is what KV-cache stores do. They are far memory systems that act on application knowledge (prefix hashes, request schedules) rather than on page faults, and they move megabyte-sized blocks over RDMA, not 4 KiB pages."])
essay('Coherent CPUs and GPUs', 'GRACE', [
 "NVIDIA's Grace Hopper (GH200) and Grace Blackwell (GB200) superchips join an Arm CPU to the GPUs with NVLink-C2C at 900 GB/s, about seven times PCIe 5.0, and make the link cache-coherent. The GPU can load from the CPU's LPDDR5X with ordinary pointers, through address translation services and the kernel's HMM, and the CPU can do the same in the other direction.",
 "For inference this turns host memory from a staging area into a working tier. A KV cache too large for HBM can sit in Grace memory and be read by attention kernels at hundreds of GB/s, instead of being copied in blocks over PCIe. Optimizer state for training can be offloaded the same way. AMD's MI300A goes further and puts CPU and GPU cores on the same HBM.",
 "Coherence brings operating-system problems: page migration between CPU and GPU memory, NUMA policy for a node made of HBM, and page faults from a device with tens of thousands of threads. Much of the HMM and tiering work described in part 4 is the kernel catching up with this hardware."])

# Part 6
opener(6, 'The KV cache', 'KV|CACHE', 'The model\'s working memory, as a data system.')
essay('What gets cached', 'KEYS|VALUES', [
 "A transformer generating text attends from each new token to every earlier one. For each layer it computes a key and a value vector per token. Recomputing them for the whole history at every step would make generation quadratic, so engines keep them: the KV cache. Prefill computes the cache for the prompt in one parallel pass. Decode then appends one token's keys and values per step and reads the whole cache each time.",
 "That makes decoding memory-bound. Each step reads every weight once (shared across the batch) and every cached key and value of every sequence in the batch. At long contexts the cache, not the weights, dominates the bytes moved, and its size limits how many sequences fit on a GPU, which in turn sets the batch size and the cost per token.",
 "The cache is also the result of an expensive computation. Prefilling a 100,000-token context on a large model takes GPU-seconds. If the same document, system prompt or conversation history appears again, the cache can be reused instead of recomputed. Agents, which resend a growing transcript at every step, make that reuse very valuable."])
math('KV cache size', [
 ('Per token', r'\text{bytes per token} = 2 \cdot L \cdot H_{kv} \cdot d_h \cdot b'),
 ('Llama 3.1 70B', r'2 \cdot 80 \cdot 8 \cdot 128 \cdot 2\ \text{B} = 327{,}680\ \text{B} = 320\ \text{KiB}'),
 ('With MLA', r'\text{bytes per token} = L \cdot (d_c + d_r) \cdot b = 61 \cdot (512 + 64) \cdot 2 = 70{,}272\ \text{B}'),
 ('A session', r'S = \text{bytes per token} \cdot \text{context}\quad\Rightarrow\quad 320\ \text{KiB} \cdot 131{,}072 = 40\ \text{GiB}')],
 'L layers, H<sub>kv</sub> key-value heads, d<sub>h</sub> head dimension, b bytes per element (2 for BF16), and the factor 2 for keys and values. Grouped-query attention shares each key-value head among several query heads. DeepSeek\'s multi-head latent attention (MLA) caches one compressed latent of d<sub>c</sub> = 512 plus a d<sub>r</sub> = 64 positional key per layer. ' + f"A thousand users with 32K-token contexts hold {KV['Llama 3.1 70B']['users_32k_tib']:.1f} TiB of cache on the 70B model and {KV['DeepSeek-V3 (MLA)']['users_32k_tib']:.1f} TiB on DeepSeek-V3: far more than the 640 GB of HBM in an eight-GPU H100 server.")
image('Bytes per token', 'kvbytes', 480, f"KV cache per token, log scale. Dark: Llama 3.1 70B as it would be without grouped-query attention ({D['kv_mha_70b'] / 2**20:.1f} MiB). Gray, left to right: Llama 3.1 405B ({kib(KV['Llama 3.1 405B']['bytes'])}), 70B ({kib(KV['Llama 3.1 70B']['bytes'])}), 8B ({kib(KV['Llama 3.1 8B']['bytes'])}). White: DeepSeek-V3 with MLA ({kib(KV['DeepSeek-V3 (MLA)']['bytes'])}). Computed from the published configurations, BF16.")
essay('Paging', 'PAGED|ATTENTION', [
 "Early engines reserved one contiguous buffer per sequence, sized for the maximum length. Since nobody knows in advance how long an answer will be, most of that memory sat empty. vLLM's " + a('PagedAttention', VLLM) + " (SOSP 2023) applied the operating system's oldest trick: split the cache into fixed-size blocks (16 tokens by default), keep a block table per sequence, and allocate blocks on demand. The attention kernel follows the block table, as a CPU follows a page table.",
 "Paging also allows sharing. Two sequences with the same prefix point at the same physical blocks, and a write triggers copy-on-write, so parallel sampling and beam search share their prompt. The vLLM authors reported 2–4 times the throughput of earlier systems at the same latency, mostly from fitting larger batches.",
 "Every serving engine now pages its KV cache, and the block has become the unit for everything else: prefix caching, offload, transfer between machines. The block table is a page table, the allocator a physical-memory allocator, and the eviction policy a page-replacement policy, so the inference engine now does an operating system's job."])
code('Demonstration: reserving versus paging', f"""# scripts/demo34.py, section 3. 4,000 synthetic requests: log-normal
# prompts (16-3,000 tokens) and outputs; mean actual length {PG['mean_used']:.0f}.

allocation policy                     memory actually used
reserve max length (4,096)            {PG['util_max']:6.1%}
reserve prompt + max new tokens       {PG['util_prompt_plus_max']:6.1%}
paged, 128-token blocks               {PG['util_paged128']:6.1%}
paged, 16-token blocks                {PG['util_paged16']:6.1%}

concurrent sequences in 40 GiB of KV (Llama 3.1 8B, 128 KiB/token):
  reserve max length   {PG['conc']['max_len']:4d}
  reserve prompt+max   {PG['conc']['prompt_plus_max']:4d}
  paged, 16 tokens     {PG['conc']['paged16']:4d}""",
 "The only waste in paging is the unfilled tail of each sequence's last block. With 16-token blocks that is under 1% here. Four times as many sequences fit, and in a memory-bound decoder batch size is throughput.")
essay('Prefix trees', 'RADIX', [
 "If two requests share a prefix, their caches for that prefix are identical, because attention is causal: a token's keys and values depend only on the tokens before it. So the cache can be indexed by prefix. SGLang's " + a('RadixAttention', SGLANG) + " keeps a radix tree whose edges are token sequences and whose nodes point at cache blocks, with LRU eviction of leaves. vLLM's automatic prefix caching does the same with a hash chain: each block's key hashes its tokens together with the previous block's key.",
 "Hit rates depend on the workload, and the workloads of 2025–2026 are good for caching: long fixed system prompts, few-shot examples, retrieved documents reused across users, multi-turn chats that resend their history, and agents that resend a growing transcript at every tool call. The SGLang authors reported up to 6.4 times the throughput of earlier systems on such programs.",
 "The cache index has also become a routing problem. A request should go to the replica that already holds its prefix. That is the job of KV-aware routers such as " + a('llm-d', LLMD) + "'s scheduler and NVIDIA " + a('Dynamo', DYNAMO) + "'s router, which track which blocks each replica holds and score replicas by expected hit length and load. A load balancer that ignores the cache throws its value away."])
image('Prefix-cache hit rate', 'prefix', 480, f"Share of prompt tokens served from cache against cache capacity, 16K to 16M tokens, log scale, for a synthetic mix of 12 applications, multi-turn chats and agent loops (scripts/demo34.py, section 4). White: block-hash prefix cache with LRU eviction, which saturates at {PF['curve'][-1][1]:.0%}. Gray: a cache keyed on the whole prompt, which never hits, because no chat request repeats exactly.")
code('Demonstration: a prefix cache', f"""# scripts/demo34.py, section 4. {PF['requests']:,} requests, {PF['total_tokens']:,} prompt tokens.
# 16-token blocks; each block key = hash(previous key, block tokens).

cache capacity (tokens)    prefill tokens saved
""" + '\n'.join(f"{int(t):>14,}            {h:6.1%}" for t, h in PF['curve']) + f"""

whole-prompt exact-match cache           {PF['exact']:6.1%}

# The cost of chained keys: change one token at position 100 of a
# 4,000-token prompt, and blocks after it no longer match.
blocks in prompt {PF['invalidate']['blocks']}, still valid {PF['invalidate']['still_valid']}""",
 "Chaining makes lookups exact and cheap, because a key match implies the whole prefix matches. It also makes the cache brittle: a timestamp near the top of a system prompt, or documents retrieved in a different order, invalidates everything after it. The next pages are about that problem.")
essay('Fetch or recompute', 'FETCH|OR|COMPUTE', [
 "A cached prefix is only worth fetching if fetching is faster than recomputing it. Prefill costs about 2P floating-point operations per token for a model with P active parameters, plus attention, which grows with context length. Fetching costs the KV bytes per token divided by the link's bandwidth. Both are linear in the number of tokens, so the comparison reduces to one number per model: the bandwidth at which fetching and recomputing take equal time.",
 f"With the assumptions overleaf (H100s at 40% of peak), the break-even for Llama 3.1 70B on eight GPUs is about {f70['breakeven_gbs']:.1f} GB/s. Any link faster than that, which includes host memory, a single 400 Gb/s RDMA card and a few local NVMe drives, beats recomputing. For DeepSeek-V3, MLA's small cache brings the break-even down to about {FE['DeepSeek-V3 (MLA)']['breakeven_gbs']:.1f} GB/s, within reach of a single SSD.",
 "That is why DeepSeek could announce " + a('context caching on disk', DS_DISK) + " in August 2024, crediting MLA for making the cache small enough, and why every major API now discounts cached input tokens. It is also why the KV cache spills down the hierarchy: below the break-even, a tier is not worth caching in at all, and above it, the tier with the most capacity per dollar wins."])
math('Break-even bandwidth', [
 ('Recompute', r't_{\text{re}}(N) \approx \frac{2PN + 2 L d_{\text{attn}} N^2}{F_{\text{eff}}}'),
 ('Fetch', r't_{\text{fetch}}(N) = \frac{N \cdot \kappa}{B_{\text{link}}}'),
 ('Break-even', r'B^{*} = \frac{\kappa\, F_{\text{eff}}}{2P}'),
 ('Llama 3.1 70B, 8 GPUs', r'B^{*} = \frac{327{,}680 \cdot 8 \cdot 0.4 \cdot 989 \times 10^{12}}{2 \cdot 70.6 \times 10^{9}} \approx 7.3\ \text{GB/s}')],
 'κ = KV bytes per token; F<sub>eff</sub> = effective FLOP/s of the GPUs doing the prefill; P = active parameters. B* ignores the attention term, which only makes recomputing slower at long contexts, so the true break-even is lower. Assumptions, not measurements.')
table('Fetch versus recompute, 8,192 tokens', ['Tier', 'Llama 3.1 8B (1 GPU)', 'Llama 3.1 70B (8 GPUs)', 'DeepSeek-V3 (8 GPUs)'],
 [[t] + [f"{FE[m]['rows'][1]['fetch_ms'][t]:,.1f} ms" for m in ('Llama 3.1 8B', 'Llama 3.1 70B', 'DeepSeek-V3 (MLA)')] for t, _ in D['fetch']['tiers']] +
 [['Recompute'] + [f"{FE[m]['rows'][1]['recompute_ms']:,.0f} ms" for m in ('Llama 3.1 8B', 'Llama 3.1 70B', 'DeepSeek-V3 (MLA)')],
  ['Break-even link'] + [f"{FE[m]['breakeven_gbs']:.1f} GB/s" for m in ('Llama 3.1 8B', 'Llama 3.1 70B', 'DeepSeek-V3 (MLA)')]],
 'Assumed bandwidths: HBM 3.35 TB/s, NVLink 450 GB/s one way, RDMA 50 GB/s per 400G card, PCIe 5 50 GB/s, NVMe 25 GB/s for four drives, object store 1.25 GB/s. Compute: 40% of 989 TFLOP/s per H100. DeepSeek-V3 uses 37B active parameters and its MLA cache. Real systems overlap fetching with computing layer by layer, which helps the fetch side further.')
essay('Disaggregated serving', 'PREFILL|DECODE', [
 "Prefill is compute-bound and decode is memory-bound, and running both on one GPU makes each interfere with the other. " + a('DistServe', DISTSERVE) + " (OSDI 2024) and Microsoft's " + a('Splitwise', SPLITWISE) + " (ISCA 2024) put them on separate GPUs, which means the KV cache produced by prefill must cross the network to the decoder for every request. DistServe's authors report up to 7.4 times more requests served within latency targets. Splitwise's report up to 1.4 times the throughput at 20% lower cost. " + a('Article 1.12', BF_INFRA) + " covers the scheduling side.",
 "The network side is a KV transfer engine. NVIDIA's " + a('NIXL', NIXL) + " (Inference Xfer Library, released with Dynamo in March 2025) gives one API for moving blocks between GPU memory, host memory and storage, with UCX, libfabric and storage back ends below it, so prefill and decode workers exchange caches by one-sided RDMA writes into each other's GPU memory. vLLM, SGLang, TensorRT-LLM and LMCache all use it or something like it.",
 "The transfer is easier than it sounds. Prefill takes hundreds of milliseconds and its output can be streamed layer by layer while later layers are still computing. At 50 GB/s per card, the 2.7 GB cache of an 8,192-token prompt on a 70B model moves in about 50 ms, much of it hidden behind compute."])
essay('Mooncake', 'MOONCAKE', [
 "Moonshot AI's " + a('Mooncake', MOONCAKE) + ", which serves its Kimi chatbot, won the best-paper award at FAST 2025 with the subtitle 'Trading More Storage for Less Computation'. Its design centers on the KV cache. Prefill and decode clusters are separate. The idle DRAM and SSDs of the GPU servers are pooled into one distributed KV store, and a global scheduler places each request where its prefix already lives, or where it is cheapest to bring it.",
 "Its " + a('transfer engine', MOONCAKE_GH) + ", open source, moves blocks over RDMA using all of a server's cards at once, with topology-aware path selection so each GPU uses the card nearest to it. The authors report that Kimi handles 115% more requests on A800 clusters and 107% more on H800 clusters than earlier systems, on replayed production traces. The preprint's earlier figure was 75%.",
 "Mooncake made explicit what had been implicit: a large inference deployment is a storage system with GPUs attached. The cluster's main data structure is a content-addressed, tiered, replicated store of KV blocks, and the GPUs are clients that read from and write to it."])
essay('Cache layers', 'LMCACHE', [
 a('LMCache', LMCACHE) + " (Tensormesh and University of Chicago, MLSys 2026) packages the idea as a layer under existing engines. It moves KV in chunks larger than the engine's pages, pipelines loading with computation, and stores chunks in GPU memory, CPU memory, local disk or remote back ends such as Redis and Mooncake's store. The authors report up to 15 times the throughput of the engines' built-in caching on their workloads, and that context truncation, common in production, roughly halves prefix hit rates.",
 "" + a('CachedAttention', ATTSTORE) + " (USENIX ATC 2024, from the National University of Singapore and Huawei Cloud) did the same for multi-turn chat, with a hierarchical store that prefetches a conversation's cache from disk while the user is still typing. " + a('InfiniGen', INFINIGEN) + " (OSDI 2024) keeps the cache in CPU memory and speculatively fetches only the entries the next layer's attention is likely to need.",
 "Together these systems give the KV cache the same tiers as any storage system: hot in HBM, warm in DRAM, cool on SSD, cold in a distributed store, with prefetching and admission policies between them. The open questions (what to evict, what to replicate, where to route) are the classic questions of caching, with one difference: any entry can always be rebuilt from scratch, at a known cost."])
essay('Sparse reconstruction', 'CACHE|BLEND', [
 "Prefix caching cannot reuse a document that appears in the middle of a prompt. Retrieval-augmented generation puts several retrieved chunks after a system prompt, in an order that changes per query. Each chunk's KV cache, computed on its own, is wrong in context, because in the real prompt its tokens would also have attended to the chunks before it. Recomputing everything wastes the cache, and reusing it as is degrades answers.",
 a('CacheBlend', CACHEBLEND) + " (EuroSys 2025 best paper) reconstructs the correct cache from the stale fragments. It reuses each chunk's precomputed KV and recomputes only the small set of tokens whose keys and values deviate most from their in-context values. It finds them by measuring deviations at an early layer and carrying the selection forward. The authors report that recomputing around 15% of tokens keeps quality, while cutting time to first token by 2.2–3.3 times and raising throughput 2.8–5 times against full recompute.",
 "The idea has relatives. " + a('EPIC', EPIC) + " studies position-independent caching more generally. " + a('CacheGen', CACHEGEN) + " (SIGCOMM 2024) compresses cached KV into a bitstream, 3.5–4.3 times smaller by its authors' account, so fragments can be fetched over slower links. Together they make the cache compositional: assembled from pieces and partly repaired, instead of matched exactly or thrown away."])
image('Recomputing a few tokens', 'blend', 480, f"Error of the question's final hidden states against full prefill, as a growing fraction (0 to 100%) of chunk tokens is recomputed. White: tokens chosen by largest KV deviation at layer 1, as in CacheBlend. Gray: tokens chosen at random. Left: a random 6-layer network, where naive reuse is {BL['random']['random'][0]:.0%} off. Right: topic-structured chunks with attention to similar tokens, where it is {BL['structured']['random'][0]:.0%} off. Each panel has its own vertical scale.")
code('Demonstration: blending cached chunks', f"""# scripts/demo34.py, section 5. 6-layer, 4-head, d=64 transformer, causal,
# no positions. Four 96-token chunks prefilled separately and cached;
# a 16-token question follows. Relative error of the question's outputs
# against a full prefill, mean of {BL['structured']['trials']} trials.

recomputed     random network          structured chunks
fraction     deviation   random      deviation   random
""" + '\n'.join(f"  {f:5.0%}       {BL['random']['deviation'][i]:6.3f}    {BL['random']['random'][i]:6.3f}       {BL['structured']['deviation'][i]:6.3f}    {BL['structured']['random'][i]:6.3f}" for i, f in enumerate(BL['fracs'])),
 f"Choosing by deviation beats choosing at random at every fraction. With 15% recomputed in the structured case it removes {1 - BL['structured']['deviation'][3] / BL['structured']['deviation'][0]:.0%} of the error, against {1 - BL['structured']['random'][3] / BL['structured']['random'][0]:.0%} for random tokens. The toy does not reproduce CacheBlend's main result. Real models have sparse cross-chunk attention, so 15% is enough there, while toy networks mix chunks densely and need more recompute.")
essay('Smaller caches', 'COMPRESS', [
 "The other approach is to make the cache smaller. Architecture does most of it: grouped-query attention cut Llama 3.1 70B's cache eightfold, and DeepSeek's " + a('MLA', DSV2) + " stores a low-rank latent. DeepSeek reported a 93.3% cache reduction for V2 against its earlier 67B model. Quantization comes next. " + a('KIVI', KIVI) + " stores keys and values in 2 bits, quantizing keys per channel and values per token, because keys have a few channels with consistently large values.",
 "Eviction keeps only the tokens that matter. " + a('H2O', H2O) + " keeps 'heavy hitters' with large accumulated attention. " + a('StreamingLLM', SINKS) + " found that models dump attention on the first few tokens, the 'attention sinks', and that keeping them plus a recent window allows endless streaming. " + a('SnapKV', SNAPKV) + " picks what to keep from the prompt's final window. " + a('Quest', QUEST) + " keeps everything but reads only the pages a query is likely to need.",
 "These are lossy in ways benchmarks do not always catch, and they interact badly with reuse: a cache pruned for one query may lack what the next query needs. Production systems use the architectural and quantization methods widely and eviction more cautiously.",
 f"A toy in scripts/demo34.py (section 6) shows why KIVI quantizes keys per channel: with six outlier channels among 128, 4-bit keys quantized per token give {QU['4-bit K per-token']:.0%} error in the attention output and per channel {QU['4-bit K per-channel']:.0%}. At 8 bits the two are {QU['8-bit K per-token']:.1%} and {QU['8-bit K per-channel']:.1%}. Per token, the outliers set the scale for every key, so the ordinary channels collapse to a few levels."])
