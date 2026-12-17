# Note, part 1 (the machine model) and part 2 (memory) of article 3.03, run from gen39.py via exec().
CO = D['coalesce']; VE = D['vector']; TR = D['transpose']; BK = D['banks']; RF = D['roof']; TA = D['tile_ai']
def rf(name): return next(r for r in RF if r['name'].startswith(name))

essay('A note before we start', 'A NOTE', [
 "Programming Pearls was Jon Bentley's name for short, sharp ideas that make programs faster or simpler: a back-of-the-envelope estimate, a clever invariant, a data structure that turns a hard problem into an easy one. GPU programming for AI has accumulated its own pearls over fifteen years, mostly passed on through source code, conference talks and a few famous blog posts. This article collects them: what each trick is, why it works on the hardware, where it shows up in the kernels that run today's models, and how it changes across NVIDIA, AMD, Apple and Google hardware.",
 "It is meant to sit beside " + a('article 2.02 on challenges in GPU computing', BF_GPU) + ", which covers the hardware generations, number formats, compilers, benchmarks and the news of 2025–2026. This article is about technique, and refers to 1.10 for the news (FlashAttention-4, Blackwell's matrix-multiply pipeline, megakernels, Stream-K and wave quantization) rather than repeating it. " + a('Article 2.10', BF_RDMA) + " covers moving data between GPUs and machines.",
 "Most demonstrations are real kernels. They are written in Metal and compiled at run time through PyTorch's " + a('compile_shader', COMPILE_SHADER) + ", then measured on the GPU of the laptop this article was written on, an Apple M4. The M4's GPU is small, but it has the same basic structure as a data-center GPU: 32-wide SIMD groups, on-chip threadgroup memory, matrix units and memory that rewards locality. The pearls show up on it, and the article says where the numbers would differ on an H100. The rest are numpy models. Everything runs in about a minute. Current to December 12, 2026."])
lines('Twenty pearls', [
 ('1. Count bytes first', 'Most AI kernels are limited by memory traffic. Estimate bytes moved before counting operations.'),
 ('2. Neighbors read neighbors', 'Adjacent threads should touch adjacent addresses (coalescing).'),
 ('3. Keep bytes in flight', 'Little\'s law: bandwidth × latency bytes must be outstanding to saturate memory.'),
 ('4. Reuse what you load', 'Tile so each byte brought on chip is used many times.'),
 ('5. Stagger the banks', 'Pad or XOR-swizzle shared memory so a warp\'s accesses land in different banks.'),
 ('6. Copy asynchronously', 'Let a copy engine (cp.async, TMA) fetch the next tile while the math units work on this one.'),
 ('7. Specialize warps', 'Some warps load, some compute, some store, in a pipeline.'),
 ('8. Feed the matrix units', 'Arrange data in the layouts tensor cores, MFMA or simdgroup matrices want.'),
 ('9. Fuse the epilogue', 'Apply bias, activation, scaling and casting before results leave the chip.'),
 ('10. Reduce in registers', 'Shuffles and SIMD reductions before shared memory, shared memory before atomics.'),
 ('11. Stream the softmax', 'Online softmax lets attention run in one pass over keys.'),
 ('12. Split, then merge', 'Split long reductions (split-K, split-KV) and merge with a small exact correction.'),
 ('13. Recompute, don\'t store', 'Recomputing is often cheaper than writing and reading back.'),
 ('14. Accumulate wide', 'Multiply in low precision, accumulate in FP32, scale in blocks.'),
 ('15. Dequantize in registers', 'Unpack low-bit weights right before the matrix unit, never to memory.'),
 ('16. Launch less', 'Fuse kernels, capture graphs, or keep one persistent kernel resident.'),
 ('17. Balance the last wave', 'Size the work to the number of multiprocessors, or split it dynamically.'),
 ('18. Scan in chunks', 'Recurrent models become matrix multiplications inside chunks and a scan across them.'),
 ('19. Avoid the full logits', 'Fuse the loss with the final projection, as the vocabulary is large.'),
 ('20. Measure on the target', 'Every one of these depends on the chip; this article\'s measurements show where.')])

# Part 1
opener(1, 'The machine model', 'SIMT', 'What a GPU is, in the terms that matter for speed.')
essay('Thousands of slow threads', 'WARPS', [
 "A GPU runs a kernel as a grid of thread blocks (NVIDIA's term; 'workgroups' on AMD, 'threadgroups' on Apple). Each block runs on one streaming multiprocessor (NVIDIA), compute unit (AMD) or GPU core (Apple), and its threads execute in groups that share an instruction stream: warps of 32 threads on NVIDIA and Apple, wavefronts of 64 on AMD's data-center CDNA chips. A warp issues one instruction for all its lanes. If lanes take different branches, the warp runs both paths with lanes masked off.",
 "The point of having so many threads is to hide latency, not to compute faster. A load from HBM takes hundreds of nanoseconds. A CPU hides this with large caches and out-of-order execution. A GPU switches, every cycle, to a warp that is ready, so while some warps wait for memory others compute. An H100 multiprocessor can hold 64 warps at once, and the whole chip over 8,000. The " + a('CUDA programming guide', CUDA_GUIDE) + " and the " + a('Best Practices Guide', BEST) + " are still the clearest descriptions of the model.",
 "Each multiprocessor has a large register file (256 KB on Hopper, more than its L1 cache), a software-managed scratchpad called shared memory (up to 228 KB per SM on H100, 64 KB per compute unit on MI300X, 32 KB per threadgroup on Apple GPUs), and matrix units. The art of GPU programming is mostly about moving data from HBM through these on-chip memories into the matrix units, and keeping it there as long as possible."])
table('On-chip resources, by architecture', ['', 'NVIDIA H100', 'NVIDIA B200', 'AMD MI300X', 'Apple M4 (10-core GPU)'], [
 ['SIMD width', '32 (warp)', '32 (warp)', '64 (wavefront)', '32 (simdgroup)'],
 ['Multiprocessors', '132 SMs', '148 SMs', '304 CUs', '10 cores'],
 ['Scratchpad per unit', '228 KB shared', '228 KB shared + 256 KB tensor memory', '64 KB LDS', '32 KB threadgroup'],
 ['Matrix units', 'Tensor cores (wgmma)', 'Tensor cores (tcgen05)', 'Matrix cores (MFMA)', 'simdgroup_matrix 8×8'],
 ['Async copy engine', 'TMA', 'TMA', 'Buffer loads to LDS', 'none exposed'],
 ['Memory, bandwidth', '80 GB HBM3, 3.35 TB/s', '192 GB HBM3e, ~8 TB/s', '192 GB HBM3, 5.3 TB/s', 'Unified LPDDR5X, 120 GB/s'],
 ['Last-level cache', '50 MB L2', 'L2 (larger)', '256 MB Infinity Cache', 'System-level cache']],
 'Vendor figures, rounded. Apple does not publish most microarchitectural details; the M4 figures come from the ' + a('Metal specification', MSL) + ' and independent measurements such as ' + a('metal-benchmarks', METALBENCH) + '. Microbenchmark studies of ' + a('Volta', VOLTA_MB) + ', ' + a('Ampere', AMPERE_MB) + ' and ' + a('Hopper', HOPPER_MB) + ' are the best sources for NVIDIA\'s undocumented details.')
essay('Count bytes first', 'BYTES', [
 "Horace He's essay " + a('Making Deep Learning Go Brrrr From First Principles', BRRR) + " divides GPU time into three parts: compute (math in the matrix units and ALUs), memory bandwidth (moving bytes between HBM and the chip), and overhead (everything else: Python, kernel launches, synchronization). The first pearl is to find which one dominates before optimizing anything, because the fixes are different and doing the wrong one gains nothing.",
 "The quick test is arithmetic intensity: floating-point operations per byte moved. An H100 does about 989 trillion dense BF16 operations per second and moves 3.35 trillion bytes, so a kernel needs about 295 operations per byte to be compute-bound. A large matrix multiply has hundreds or thousands. An elementwise operation such as adding a bias or applying an activation has less than one. Normalization, softmax, rotary embeddings, residual additions and the decode-time matrix-vector products of a language model are memory-bound, often by a factor of a hundred.",
 "That is why so many of the pearls below are about bytes, not operations: fusion, recomputation, quantization and caching in registers all reduce traffic. As " + a('1.10', BF_GPU) + " notes, the ratio keeps getting worse. Each generation adds compute faster than bandwidth, so more kernels become memory-bound, and the pearls about bytes become more valuable."])
math('Roofline and Little\'s law', [
 ('Roofline', r'P_{\text{attainable}} = \min\bigl(P_{\text{peak}},\; I \cdot B\bigr),\qquad I = \frac{\text{FLOPs}}{\text{bytes}}'),
 ('Ridge point', r'I^{*} = \frac{P_{\text{peak}}}{B}'),
 ('H100, BF16', r'I^{*} \approx \frac{989\ \text{TFLOP/s}}{3.35\ \text{TB/s}} \approx 295'),
 ('GEMM tile', r'I_{\text{tile}} = \frac{2\,b_m b_n b_k}{(b_m b_k + b_k b_n)\, s}'),
 ('Little\'s law', r'\text{in flight} = B \cdot t_{\text{lat}} \approx 2\ \text{MB}')],
 'P is FLOP/s, B memory bandwidth, s bytes per element. The tile formula counts loads from memory only, for a b<sub>m</sub>×b<sub>n</sub> output tile with inner step b<sub>k</sub>. With B = 3.35 TB/s and a latency of about 600 ns, Little\'s law says how much data must be requested and not yet delivered at every moment to keep memory busy: about 2 MB on an H100, spread across 132 multiprocessors, or about 15 KB each.')
image('Roofline', 'roofline', 480, "Attainable throughput against arithmetic intensity, log–log, 1 to 10,000 FLOP per byte. Lines, top to bottom at the right: B200, MI300X, H100 (vendor peak BF16 and HBM bandwidth), and far below, this laptop's M4 GPU. Dots: GEMM tiles of 16×16, 64×64, 128×128, 128×256 and 256×256 outputs in BF16 on the H100's roof. Only tiles of 128 or more on a side clear its ridge point of about 295.")
code('Demonstration: ridge points and bytes in flight', f"""# scripts/demo39.py, section B4. Vendor peak dense BF16 (FP32 for the M4)
# and memory bandwidth; latency is an assumed round figure.

machine                      ridge point      bytes in flight to saturate
""" + '\n'.join(f"{r['name']:<28}{r['ridge']:7.0f} FLOP/B   {r['inflight_mb']:8.2f} MB" for r in RF) + """

GEMM tile (b_k = 64, BF16)   arithmetic intensity
""" + '\n'.join(f"  {k:<26}{v:7.0f} FLOP/B" for k, v in TA.items()),
 "A 16×16 tile needs a ridge point of 8 or less to be compute-bound, so it suits the M4 and no data-center GPU. On an H100 a tile needs to be about 128×128 before tensor cores stop waiting on memory, and that is why kernels for big GPUs use big tiles and the deep pipelines that feed them.")
essay('Occupancy is not the goal', 'OCCUPANCY', [
 "Occupancy, the fraction of a multiprocessor's warp slots that are filled, was long treated as the measure of a well-written kernel. Vasily Volkov's talk 'Better Performance at Lower Occupancy' (2010) and his " + a('thesis on latency hiding', VOLKOV) + " (2016) showed why that is wrong. Latency can be hidden by many warps each doing one thing (thread-level parallelism), or by a few warps each with many independent operations in flight (instruction-level parallelism). What matters is the number of independent memory requests and arithmetic operations outstanding, not the number of warps that hold them.",
 "Modern AI kernels take Volkov's side to the extreme. A FlashAttention-3 or CUTLASS Hopper GEMM runs one or two large thread blocks per multiprocessor, uses most of the register file and shared memory, and keeps memory busy with asynchronous copies of large tiles, not with many warps. Their occupancy looks terrible and their throughput is near peak.",
 "The pearl generalizes: keep enough work in flight, and choose the cheapest way to express it. Registers are the fastest storage, so a kernel that holds more data per thread and needs fewer threads usually wins, up to the point where registers spill to memory."])

# Part 2
opener(2, 'Memory', 'COALESCE', 'Moving bytes is the job; everything else is detail.')
essay('Neighbors read neighbors', 'COALESCING', [
 "When the 32 threads of a warp issue a load, the hardware combines their addresses into as few memory transactions as possible. If thread i reads element i of an array, the warp's 128 bytes come from a few consecutive 32-byte sectors and every byte fetched is used. If thread i reads element 32i, every thread needs its own sector, and the warp pulls 32 sectors to use 4 bytes of each. Memory delivers the bytes either way, so the strided kernel uses one-eighth of the bandwidth it consumes.",
 "Coalescing is the first optimization in every GPU course, and it still matters most in practice. Layouts are chosen for it. Activations are stored so the dimension threads walk over is contiguous. Transposes are done through shared memory. Gathers, such as the embedding lookups and paged KV-cache reads of a language model, are organized so each warp reads whole rows.",
 f"The demonstration overleaf measures it on the M4 GPU. A copy kernel in which neighboring threads read neighboring floats reaches about {CO['1']:.0f} GB/s. When each thread reads 32 elements away from its neighbor it falls to about {CO['32']:.0f} GB/s. The same instruction count yields a {CO['1'] / CO['32']:.0f}-fold difference in throughput."])
image('Coalescing, measured', 'coalesce', 480, f"Achieved bandwidth of a copy kernel on the M4 GPU when thread i reads element i × stride, for strides 1, 2, 4, 8, 16 and 32 (scripts/demo39.py, A1; best of ten runs). Bright: stride 1, {CO['1']:.0f} GB/s. Bandwidth roughly halves with each doubling of the stride until each thread needs its own memory sector, at about {CO['32']:.0f} GB/s.")
code('Demonstration: strided reads', """// scripts/demo39.py, Metal kernel run through torch.mps.compile_shader.
// 2^26 floats (256 MB) read and written; thread i reads element i*stride.
kernel void copy_strided(device const float* x [[buffer(0)]],
                         device float* y       [[buffer(1)]],
                         constant uint& stride [[buffer(2)]],
                         constant uint& n      [[buffer(3)]],
                         uint i [[thread_position_in_grid]]) {
  uint j = (i * stride) % n + (i * stride) / n;   // a permutation of 0..n-1
  y[i] = x[j];
}

stride      GB/s (read + write)
""" + '\n'.join(f"{k:>6}      {v:8.1f}" for k, v in CO.items()) + f"""

vectorized copy, same data:   float {VE['float1']:.0f} GB/s, float4 {VE['float4']:.0f} GB/s,
                              torch clone {VE['torch_clone']:.0f} GB/s""",
 f"On NVIDIA GPUs, 16-byte vector loads (float4) also help by cutting the number of load instructions, and kernels use them everywhere. On this Apple GPU they brought no gain: in the best runs, float copied at {VE['float1']:.0f} GB/s and float4 at {VE['float4']:.0f}. Coalescing, by contrast, showed the same large effect in every run, from {D['spread']['coalesce 32'][1]:.0f} to {D['spread']['coalesce 1'][1]:.0f} GB/s at best.")
essay('Shared memory and its banks', 'BANKS', [
 "Shared memory (LDS on AMD, threadgroup memory on Apple) is an on-chip scratchpad the program manages itself. It is where tiles are staged so that many threads can reuse each byte loaded from HBM. On NVIDIA GPUs it is divided into 32 banks, each 4 bytes wide, with successive 4-byte words in successive banks. A warp can read 32 words in one cycle if they fall in 32 different banks. If several threads hit different addresses in the same bank, the accesses are serialized, a 'bank conflict'.",
 f"The classic case is reading a column of a 32×32 tile of floats. Element (r, c) sits at address 32r + c, so every element of column c is in bank c. All 32 threads hit one bank and the read takes 32 cycles. The model in the demonstration counts a {BK['column']}-way conflict. The textbook fix is padding: make each row 33 words long, so element (r, c) is at 33r + c and column c is spread across all 32 banks ({BK['column_padded']}-way, conflict-free).",
 f"Padding wastes a little memory and breaks alignment for vector and asynchronous copies, so modern kernels use swizzling instead. They store element (r, c) at column c XOR r, which permutes each row's words so that both rows and columns are conflict-free (here {BK['column_xor_swizzle']}-way). NVIDIA's TMA unit can apply swizzle patterns while it copies, CUTLASS's CuTe layout algebra represents them as composable functions, and getting them right is a large part of writing a Hopper or Blackwell kernel by hand."])
image('Banks, padded and unpadded', 'banks', 480, "A 32×32 float tile in shared memory, with cells shaded by bank. Left, rows of 32 words: column 5 (bright) lies entirely in one bank, and the histogram below shows all 32 accesses in a single bank. Right, rows padded to 33 words: the banks shift by one per row (diagonal shading), the same column spans all 32 banks, and the histogram is flat. NVIDIA's 32-bank model; scripts/demo39.py, B3.")
code('Demonstration: a transpose', f"""// scripts/demo39.py, A6: transpose an 8192 x 8192 float matrix on the M4 GPU.
// naive: reads coalesced, writes strided. tiled: stage a 32x32 tile in
// threadgroup memory so both the read and the write are coalesced.
threadgroup float tile[32][33];            // the +1 is the padding
tile[l.y][l.x] = x[g.y * N + g.x];
threadgroup_barrier(mem_flags::mem_threadgroup);
y[(t.x * 32 + l.y) * N + t.y * 32 + l.x] = tile[l.x][l.y];

variant                        GB/s     correct
""" + '\n'.join(f"{k:<29}{v['gbs']:6.1f}     {v['ok']}" for k, v in TR.items()),
 "On an NVIDIA GPU the tiled transpose is typically several times faster than the naive one, and padding is worth another large factor. On the M4 the naive transpose was as fast as the tiled ones in the best runs, and across runs the three variants overlapped. Apple's GPU appears to absorb strided writes in its caches better than NVIDIA's memory system does, and its threadgroup-memory banking is undocumented. This is the twentieth pearl in action: the trick is real, but its size depends on the chip.")
essay('Copy while computing', 'ASYNC', [
 "A naive tiled kernel loads a tile into shared memory, waits, computes on it, and loads the next, so memory and math take turns. Since Ampere, NVIDIA GPUs have had cp.async, which copies from global to shared memory without passing through registers and without stalling the issuing warp. Kernels use it for double or multi-stage buffering: while the math works on tile k, copies for tiles k+1 to k+3 are already in flight.",
 "Hopper replaced this with the Tensor Memory Accelerator (TMA), a copy engine that one thread can program to move an entire multi-dimensional tile, with bounds checking and swizzling applied in hardware, and to signal completion through a barrier in shared memory. TMA can also multicast one tile to several blocks in a 'cluster', which share data through distributed shared memory. Blackwell adds tensor memory (TMEM), a dedicated 256 KB per SM for matrix-unit accumulators, so results no longer occupy registers.",
 "The pattern that emerged is a pipeline of specialized warps. One warp issues TMA copies, one or two warpgroups issue matrix instructions, and others run the epilogue, coordinated through barriers in shared memory. " + a('1.10', BF_GPU) + " tracks how much each step is worth on Blackwell. The AMD equivalent, per " + a('HipKittens', BF_GPU) + " (see 1.10), is different, since CDNA chips lack TMA and register reallocation and do better with other schedules."])
