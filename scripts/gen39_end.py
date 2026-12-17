# Assessment, glossary, reading list and colophon of article 3.03, run from gen39.py via exec().
h.part = None
essay('Assessment', 'ASSESSMENT', [
 "Most of what makes AI run fast on GPUs fits in a small number of ideas. Count bytes before operations. Read memory in the order it is laid out. Bring data on chip once and reuse it many times. Keep enough requests in flight. Overlap copying with computing. Keep results on chip until all work on them is done. Turn sequential algorithms into associative ones that can be split and merged. Spend precision only where errors accumulate. The famous kernels, FlashAttention, Marlin, DeepGEMM and the megakernels, are careful combinations of these ideas, not new principles.",
 "What changes with each chip is the cost of each idea and the mechanism that implements it. The measurements here show this on a small scale: on an Apple M4, coalescing and fusion gave three- to tenfold gains, matrix units gave the expected step up, and the shared-memory tricks that are essential on NVIDIA hardware barely registered. Across NVIDIA generations the mechanism changed from registers to shared memory to tensor memory. AMD rewards different schedules. TPUs hide the whole question in a compiler.",
 "The frontier is in three places. Kernels for each new chip are rewritten by small expert teams, and then generalized into libraries and languages. Tile-level languages and compilers try to make the pearls automatic. Machine search, including language models, explores the scheduling space. In all three the algorithmic insight comes first, and the pearls in this article are a large part of it."])
shout('Closing', 'COUNT|THE BYTES')
lines('Glossary', [
 ('Warp, wavefront, simdgroup', 'The group of threads that execute one instruction together: 32 on NVIDIA and Apple, 64 on AMD CDNA.'),
 ('Coalescing', 'Combining a warp\'s memory accesses into few transactions when they are contiguous.'),
 ('Shared memory, LDS', 'On-chip memory managed by the program, shared by a thread block.'),
 ('Bank conflict', 'Several threads accessing different addresses in the same shared-memory bank, which serializes them.'),
 ('Swizzle', 'A permutation of addresses (often XOR-based) that spreads accesses across banks.'),
 ('TMA', 'Tensor Memory Accelerator: Hopper and Blackwell\'s engine for asynchronous tile copies.'),
 ('Tensor memory', 'Blackwell\'s per-SM memory for matrix-unit accumulators.'),
 ('Warp specialization', 'Assigning different roles (loading, computing, storing) to different warps in a pipeline.'),
 ('Epilogue', 'The operations applied to a GEMM tile\'s results before they are written out.'),
 ('Online softmax', 'A one-pass softmax that rescales a running sum when the maximum changes.'),
 ('Split-K, split-KV', 'Splitting a reduction dimension across blocks and merging partial results.'),
 ('Arithmetic intensity', 'Operations per byte of memory traffic; compared with the ridge point of the roofline.')])
lines('Reading list', [
 ('Foundations', a('Making Deep Learning Go Brrrr', BRRR) + '. ' + a('Roofline', ROOFLINE) + '. ' + a('Volkov on latency hiding', VOLKOV) + '. ' + a('Harris on reduction', HARRIS) + '. ' + a('CUDA Best Practices', BEST)),
 ('Matrix multiply', a('Boehm\'s matmul', BOEHM) + '. ' + a('CUTLASS', CUTLASS) + '. ' + a('Stream-K', STREAMK) + '. ' + a('DeepGEMM', DEEPGEMM) + '. ' + a('Marlin', MARLIN)),
 ('Attention', a('Online softmax', ONLINE) + '. ' + a('FlashAttention', FA1) + ', ' + a('2', FA2) + ', ' + a('3', FA3) + '. ' + a('Flash-Decoding', FLASHDEC) + '. ' + a('FlashInfer', FLASHINFER) + '. ' + a('FlexAttention', FLEX)),
 ('Numbers', a('Mixed precision', MIXED) + '. ' + a('FP8 formats', FP8) + '. ' + a('Stochastic rounding', SR) + '. ' + a('DeepSeek-V3 report', DSV3)),
 ('Languages', a('Triton', TRITON) + '. ' + a('ThunderKittens', TK) + '. ' + a('TileLang', TILELANG) + '. ' + a('Pallas', PALLAS) + '. ' + a('MLX', MLX) + '. ' + a('CUDA Tile', CUTILE)),
 ('Architectures', a('Hopper microbenchmarks', HOPPER_MB) + '. ' + a('AMD matrix cores', AMD_MFMA) + '. ' + a('Metal specification', MSL) + '. ' + a('How to Think About GPUs', SCALING_GPU))])
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 3.03, December 12, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written from the papers, documentation and code linked throughout. Hardware figures are vendor peak numbers. Kernel measurements were made for this article on an Apple M4 laptop GPU with Metal kernels compiled through PyTorch (scripts/demo39.py), running the whole suite three times while other applications shared the GPU and keeping each kernel's best result (scripts/demo39_merge.py records the spread), so differences smaller than a factor of about 1.5 between variants are within noise. Numerical and bank-conflict demonstrations are numpy models. Nothing was measured on NVIDIA or AMD hardware.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('3.03', 'December 12, 2026', 'GPU programming pearls for AI: memory, tiles, online softmax, low precision and kernels across architectures',
 'The tricks that make AI training and inference fast on GPUs, explained from the hardware up: coalescing, latency hiding, tiling, bank conflicts and swizzles, asynchronous copies, matrix units, epilogue fusion, reductions and scans, online softmax and FlashAttention, split-KV decoding, mixed precision and register dequantization, fusion and launch overhead, and how each changes on NVIDIA, AMD, Apple and TPUs, with kernels measured on an Apple GPU',
 'Article 3.03 of bitfilter: GPU programming pearls. Roofline and Little\'s law, coalescing, shared-memory banks and swizzling, TMA and warp specialization, tensor cores, MFMA and simdgroup matrices, epilogue fusion, persistent kernels, reductions, scans, sampling, online softmax, FlashAttention, Flash-Decoding, FlashInfer, FP8 scaling, stochastic rounding, Marlin, kernel fusion, CUDA Graphs, Cut Cross-Entropy, CUTLASS, Triton, ThunderKittens, CUDA Tile, Pallas and MLX.',
 'GPU|PEARLS', 'Thirty-two lanes of a warp fanning down into thirty-two neighboring memory cells.', body)
os.makedirs(f'{ROOT}/issues/3/articles/03', exist_ok=True)
open(f'{ROOT}/issues/3/articles/03/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
