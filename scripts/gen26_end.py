# Part 15 and colophon of article 2.02, run from gen26.py via exec().
opener(15, 'Open problems', 'OPEN|PROBLEMS', 'Twelve problems for the next generation.')
lines('Hardware and numerics', [
 ('1. The memory wall', 'Four-bit arithmetic runs thousands of operations per byte ahead of memory; generation stays bandwidth-bound.'),
 ('2. Measured against nominal', 'Measured bandwidth and latency fall short of specifications on chiplet GPUs.'),
 ('3. Two FP4s', 'MXFP4 and NVFP4 are incompatible; four-bit pretraining is shown only at 12B.'),
 ('4. Accumulation and outliers', 'Low-precision recipes depend on rotations and high-precision layers; numerics shape architecture.'),
 ('5. Losing FP64', 'Can science run on emulated double precision?'),
 ('6. Power and reliability', 'Megawatt racks, grid swings, worse memory errors and silent corruption at scale.')])
lines('Software', [
 ('7. Compilers at peak', 'Tile compilers fall behind hand-written kernels on each new architecture.'),
 ('8. Portability', 'No kernel language is fast on both vendors, or even across one vendor\'s chips.'),
 ('9. Generated kernels', 'Verified speedups fall below 1×; benchmarks need harder baselines and checks.'),
 ('10. Determinism', 'Batch invariance costs a third or more of throughput; RL depends on it.'),
 ('11. Communication', 'Fusing communication into kernels is fast and hard to write, test and port.'),
 ('12. Shapes and waves', 'Kernels must handle every shape; small batches leave most of the GPU idle.')])
essay('Assessment', 'ASSESSMENT', [
 "The GPU of 2026 is less a general parallel processor than a matrix engine wrapped in memory, power delivery and interconnect, designed as part of a rack. Its arithmetic has grown faster than everything around it, and the period's research is mostly about the consequences: kernels redesigned for each generation's new bottleneck, formats that trade bits for scales and tricks, systems that hide communication inside computation, and racks that must keep their power steady and their faults contained.",
 "Software is the weakest link. The fastest kernels are written by small groups of experts in new languages that change with each architecture; compilers lag; machines that write kernels look impressive until measured carefully; and the industry only recently understood why its servers were not deterministic. The tools that hid hardware details for a decade now have to expose them.",
 "Two choices will shape the next generation: whether four-bit formats converge and hold at frontier scale, and whether a programming model emerges that reaches peak on new hardware without a rewrite. Until then, every doubling of the multipliers buys less than it promises, and the work of reclaiming the difference is the field's main occupation."])
shout('Closing', 'GPU|COMPUTING')
lines('Glossary', [
 ('SM', 'Streaming multiprocessor: one of a GPU\'s 100-plus independent cores.'), ('Tensor core', 'Unit that multiplies small matrices in one instruction.'),
 ('TMEM', 'Tensor memory: Blackwell\'s storage dedicated to tensor-core operands and results.'), ('HBM', 'High-bandwidth memory stacked beside the GPU.'),
 ('MXFP4 / NVFP4', 'Four-bit floating-point formats with shared scales per block of 32 or 16 values.'), ('Warp specialization', 'Assigning different groups of threads to loading, computing and storing.'),
 ('Megakernel', 'One persistent kernel that runs a whole model step.'), ('Wave quantization', 'Idle cores when tiles do not divide evenly among them.'),
 ('Batch invariance', 'Giving the same result for an input whatever else is in the batch.'), ('Scale-up domain', 'GPUs linked closely enough to act as one machine.')])
lines('Reading list: hardware', [
 ('Architecture', a('Blackwell microbenchmarks', '2512.02189') + '. ' + a('B200 measured', CC_B200) + '. ' + a('Blackwell Ultra', BU) + '. ' + a('Rubin', RUBIN)),
 ('Memory and scale', a('AI and Memory Wall', '2403.14123') + '. ' + a('Mind the Memory Gap', '2503.08311') + '. ' + a('CloudMatrix384', '2506.12708') + '. ' + a('Ironwood', IRONWOOD)),
 ('Numerics and faults', a('NVFP4 pretraining', '2509.25149') + '. ' + a('Quartet', '2505.14669') + '. ' + a('FP4 all the way', '2505.19115') + '. ' + a('Two GPUs', '2503.11901'))])
lines('Reading list: software', [
 ('Kernels', a('FlashAttention-3', '2407.08608') + '. ' + a('FlashAttention-4', '2603.05451') + '. ' + a('ThunderKittens', '2410.20399') + '. ' + a('HipKittens', '2511.08083')),
 ('Languages', a('CUDA Tile evaluated', '2604.23466') + '. ' + a('Tawa', '2510.14719') + '. ' + a('Linear layouts', '2505.23819') + '. ' + a('TileLang', '2504.17577')),
 ('Trust', a('KernelBench', '2502.10517') + '. ' + a('KernelBench-Verified', '2607.16241') + '. ' + a('Nondeterminism', '2506.09501') + '. ' + a('FP16 for RL', '2510.26788'))])
h.part = None
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 2.02, November 11, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written for this article from the papers, specifications, vendor documents and engineering posts linked throughout. arXiv identifiers were checked against arXiv; other pages were fetched directly. Vendor specifications and performance figures are reported as claims.</dd>
    <dt>Data</dt><dd>Number-format, wave and summation-order experiments run in NumPy (gpu26.py, in the article's source).</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('2.02', 'November 11, 2026', 'Challenges in GPU computing', 'The hard problems of GPU computing since 2025: new chips, the memory wall, scale-up domains, four-bit formats, power and reliability, kernels, programming models, megakernels, communication, machine-written kernels, determinism and the chips beyond the GPU, with our own experiments',
 'Article 2.02 of bitfilter: research since 2025 on GPU computing, from Blackwell, Rubin and MI355X, the memory wall and four-bit formats to FlashAttention-4, CUDA Tile, Triton, AI-written kernels and deterministic inference.',
 'GPU|COMPUTING', 'A large bright square of tensor cores beside a narrow channel of memory, with small units around them.', body)
os.makedirs(f'{ROOT}/issues/2/articles/02', exist_ok=True)
open(f'{ROOT}/issues/2/articles/02/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
