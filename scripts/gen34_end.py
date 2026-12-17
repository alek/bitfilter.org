# Assessment, glossary, reading lists and colophon of article 2.10, run from gen34.py via exec().
h.part = None
essay('Assessment', 'ASSESSMENT', [
 "The infrastructure under large models is a data-movement system with arithmetic attached. Its central technologies are RDMA and its successors, which make another machine's memory nearer than a local disk, and a set of Linux features, dma-buf, P2PDMA, HMM, io_uring and device-memory TCP, that let GPUs, network cards and storage share memory without the CPU copying it. Neither is new in principle. What is new is that they are now the default and no longer exotic.",
 "The KV cache is where the change is clearest. It began as an implementation detail of attention and became a tiered, content-addressed, network-attached store, with paging, prefix trees, transfer engines, compression and partial reconstruction. The arithmetic shown here explains why: for current models any link faster than a few GB/s beats recomputing, so caching pays almost everywhere, and models with smaller caches push that line down to a single SSD.",
 "What remains unsettled is mostly about control. Lossless or lossy Ethernet, RDMA or zero-copy TCP, a CPU proxy or GPU-initiated sends, engine-managed or kernel-managed memory tiers, Linux or something thinner under the GPU. Each has a working answer at one large company, and none has a standard one. For an operator the practical advice is to measure, and to treat defaults as the place to start looking."])
shout('Closing', 'REMOTE|MEMORY')
lines('Glossary', [
 ('RDMA', 'Remote direct memory access: a network card reads or writes another machine\'s memory without either OS on the data path.'),
 ('Verbs', 'The RDMA programming interface: protection domains, memory regions, queue pairs, completion queues.'),
 ('RoCE v2', 'RDMA over Converged Ethernet, carried in UDP/IP; usually needs PFC or careful congestion control.'),
 ('PFC, ECN', 'Priority Flow Control pauses an upstream port; Explicit Congestion Notification marks packets so senders slow down.'),
 ('GPUDirect RDMA', 'A network card reading and writing GPU memory directly over PCIe.'),
 ('IBGDA', 'InfiniBand GPUDirect Async: GPU threads post RDMA work and ring the doorbell themselves.'),
 ('dma-buf, P2PDMA', 'Linux mechanisms for sharing buffers between drivers and for device-to-device DMA.'),
 ('KV cache', 'Keys and values of all previous tokens, kept so each decoding step does not recompute them.'),
 ('Prefix caching', 'Reusing the KV cache of a shared prompt prefix, indexed by a hash chain or radix tree.'),
 ('Disaggregated serving', 'Prefill and decode on separate GPUs, with the KV cache sent between them.'),
 ('CXL', 'Compute Express Link: coherent memory devices over the PCIe physical layer.'),
 ('Unikernel', 'One application compiled with just the OS parts it needs, booted directly on a hypervisor.')])
lines('Reading list', [
 ('RDMA in practice', a('RDMA over Commodity Ethernet at Scale', MSRDMA) + '. ' + a('DCQCN', DCQCN) + '. ' + a('Meta\'s RoCE fabric', META_ROCE) + '. ' + a('Alibaba HPN', HPN) + '. ' + a('SRD', SRD) + '. ' + a('Falcon', FALCON) + '. ' + a('Ultra Ethernet', UEC_PAPER)),
 ('GPUs and kernel', a('DeepEP', DEEPEP) + '. ' + a('NIXL', NIXL) + '. ' + a('3FS', THREEFS) + '. ' + a('io_uring zero-copy receive', K_ZCRX) + '. ' + a('Device-memory TCP', K_DEVMEM) + '. ' + a('sched_ext', K_SCHEDEXT)),
 ('KV cache', a('PagedAttention', VLLM) + '. ' + a('SGLang', SGLANG) + '. ' + a('DistServe', DISTSERVE) + '. ' + a('Mooncake', MOONCAKE) + '. ' + a('LMCache', LMCACHE) + '. ' + a('CacheBlend', CACHEBLEND) + '. ' + a('KIVI', KIVI)),
 ('Memory', a('The End of Slow Networks', SLOWNET) + '. ' + a('Pond', POND) + '. ' + a('TPP', TPP) + '. ' + a('LegoOS', LEGOOS) + '. ' + a('AIFM', AIFM) + '. ' + a('FaRM', FARM)),
 ('Operating systems', a('Firecracker', FIRECRACKER) + '. ' + a('Unikraft', UNIKRAFT) + '. ' + a('Demikernel', DEMIKERNEL) + '. ' + a('Junction', JUNCTION) + '. ' + a('Snap', SNAP))])
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 2.10, December 11, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written from the papers, specifications, kernel documentation and project READMEs linked throughout. Company and author figures are their own claims. Kernel versions are those of the mainline release in which a feature first appeared. Laptop measurements come from scripts/bench34.c on an Apple M4. The other demonstrations are models written for this article (scripts/demo34.py) with their assumptions stated, run in seconds, and they do not touch an RDMA network or a GPU.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('2.10', 'December 11, 2026', 'RDMA, kernel bypass and KV-cache stores: the systems stack of GPU clouds',
 'How GPU clusters move data: RDMA transports and congestion control, GPUDirect and GPU-initiated networking, Linux kernel features from io_uring to device-memory TCP, memory tiers and CXL, the KV cache as a tiered network store with paging, prefix trees and sparse reconstruction, databases on fast networks, and what it all means for virtualization and operating systems, with small demonstrations',
 'Article 2.10 of bitfilter: RDMA, InfiniBand, RoCE, DCQCN, SRD, Falcon and Ultra Ethernet; GPUDirect RDMA, IBGDA and DeepEP; Linux io_uring, zero-copy receive, device-memory TCP, dma-buf, P2PDMA, HMM, memory tiering and sched_ext; CXL and far memory; KV caches with PagedAttention, RadixAttention, Mooncake, LMCache and CacheBlend; databases and operating systems for neocloud GPU infrastructure.',
 'REMOTE|MEMORY', 'Two grids of memory blocks; dashed arcs carry highlighted blocks from the left grid into the right one.', body)
os.makedirs(f'{ROOT}/issues/2/articles/10', exist_ok=True)
open(f'{ROOT}/issues/2/articles/10/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
