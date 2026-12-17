# Part 15 and colophon of article 2.01, run from gen25.py via exec().
opener(15, 'Open problems', 'OPEN|PROBLEMS', 'Twelve problems for general-purpose processors.')
lines('Hardware', [
 ('1. Fragmented matrix units', 'AMX, SME, ACE and RISC-V proposals each need their own kernels; no portable model covers them.'),
 ('2. Compute outruns bandwidth', 'Matrix units sit hundreds of operations per byte above what generation can use.'),
 ('3. Bandwidth per socket', 'MRDIMM and LPDDR5X reach 1.2–1.6 TB/s in announcements; pins, power and cost limit what follows.'),
 ('4. CXL', 'Capacity is cheap, bandwidth is not; compression and near-memory compute are still research.'),
 ('5. Shared matrix units', 'SME units shared by clusters and mode-switch costs complicate mixed workloads.'),
 ('6. ACE without silicon', 'A 16-fold density claim with no chip to measure.')])
lines('Software and systems', [
 ('7. Prompts and generation', 'Large prompt gains, small generation gains: software is near the bandwidth roof.'),
 ('8. Lookup tables under batching', 'Kernels that win at one token lose at many; one family for both is unsolved.'),
 ('9. Expert placement', 'Hot, warm and cold experts shift with traffic; no principled placement policy.'),
 ('10. Threads and stragglers', 'Efficiency cores, background work and NUMA can collapse throughput; scheduling is manual.'),
 ('11. CPUs per GPU', 'Agentic serving and RL rollouts need CPU cores nobody has sized.'),
 ('12. Fair benchmarks', 'Only Intel submits CPU results to MLPerf; energy comparisons rarely state batch and boundary.')])
essay('Assessment', 'ASSESSMENT', [
 "The CPU did not become an AI accelerator in 2024–26, and it did not need to. It became three other things: a memory-rich processor that can hold models GPUs cannot and generate from them at the speed its memory allows; a capable matrix machine for prompts and small batches; and the host whose cores, memory and latency decide how busy the accelerators are.",
 "The most important technical fact is unchanged by any of the new instructions: generating a token reads the model, so bandwidth sets the speed. Every effective technique of the period, low-bit formats, repacked layouts, lookup tables, sparsity, mixture-of-experts offloading, works by reading fewer bytes or by moving reads to where memory is cheapest. Our own measurements on a laptop reproduced the law closely.",
 "The open frontier is co-design. Models trained to be sparse or ternary, CPUs with matrix units in the formats GPUs use, memory systems built for bandwidth rather than latency, and schedulers that treat CPU cores as part of the AI system rather than overhead. Whether the general-purpose processor stays general is the question the next generation of chips will answer."])
shout('Closing', 'CPUS|FOR AI')
lines('Glossary', [
 ('AMX', 'Intel\'s matrix extension: tile registers and a matrix-multiply unit.'), ('SME / SME2', 'Arm\'s Scalable Matrix Extension: outer products into an array register.'),
 ('ACE', 'AI Compute Extensions: a shared x86 matrix extension, specified in 2026.'), ('AVX-512 / AVX10', 'x86 vector instructions on 512-bit registers.'),
 ('MRDIMM', 'A memory module that multiplexes two ranks to double its transfer rate.'), ('CXL', 'Compute Express Link: coherent memory attached over a PCIe-class link.'),
 ('Prefill / decode', 'Processing the prompt / generating tokens one at a time.'), ('Roofline', 'Performance bounded by either compute or memory bandwidth, whichever binds.'),
 ('Quantization', 'Storing weights in fewer bits.'), ('Repacking', 'Rearranging weights in memory to suit a processor\'s instructions.')])
lines('Reading list: hardware', [
 ('Matrix units', a('Hello SME!', '2409.18779') + '. ' + a('SME for GEMM', '2512.21473') + '. ' + a('ACE whitepaper', ACE) + '. ' + a('AVX10', AVX10)),
 ('Memory', a('LLM inference on CPUs', NA24) + '. ' + a('Coherent systems guide', '2411.02814') + '. ' + a('CENT', '2502.07578') + '. ' + a('SuperOffload', '2509.21271')),
 ('The host', a('CPU-induced slowdowns', '2603.22774') + '. ' + a('Agentic AI on CPUs', '2511.00739') + '. ' + a('GH200 characterization', '2504.11750'))])
lines('Reading list: software', [
 ('Kernels', a('T-MAC', '2407.00088') + '. ' + a('Vec-LUT', '2512.06443') + '. ' + a('bitnet.cpp', '2502.11880') + '. ' + a('SparAMX', '2502.12444')),
 ('Hybrid systems', a('KTransformers', KT_DOI) + '. ' + a('Fiddler', '2402.07033') + '. ' + a('NEO', '2411.01142') + '. ' + a('PowerInfer', '2312.12456')),
 ('Devices', a('LLMs in your pocket', '2410.03613') + '. ' + a('On-device quantization', '2505.15030') + '. ' + a('SmallThinker', '2507.20984'))])
h.part = None
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 2.01, November 11, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written for this article from the papers, vendor documents, pull requests and engineering posts linked throughout. arXiv identifiers were checked against arXiv and DOIs against Crossref; other pages were fetched directly. Vendor performance figures are reported as claims.</dd>
    <dt>Data</dt><dd>Bandwidth, kernel, batching and model measurements on an Apple M4 (cpu25.py and cpu25bench.c, in the article's source).</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('2.01', 'November 11, 2026', 'CPUs for AI training and inference', 'CPU architectures and optimizations for model training and inference since 2024: matrix units, server CPUs, the memory wall, CXL and coherent memory, quantization, lookup tables and ternary weights, sparsity, hybrid CPU and GPU systems, software stacks, the CPU as host, training and the edge, with our own measurements',
 'Article 2.01 of bitfilter: research since 2024 on CPUs for AI, from AMX, SME and ACE matrix units and memory bandwidth to quantized kernels, lookup tables, hybrid CPU-GPU mixture-of-experts serving and the CPU as the host that feeds GPUs.',
 'CPUS|FOR AI', 'A processor die seen from above: a grid of cores, a large matrix unit, and memory channels along the edges.', body)
os.makedirs(f'{ROOT}/issues/2/articles/01', exist_ok=True)
open(f'{ROOT}/issues/2/articles/01/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
