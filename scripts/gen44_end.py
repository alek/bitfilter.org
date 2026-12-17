# Assessment, glossary, reading list and colophon of article 3.08, run from gen44.py via exec().
h.part = None
essay('Assessment', 'ASSESSMENT', [
 "The hardware of a 2026 GPU cluster makes most of the classical storage stack's assumptions false. Drives are faster than the software that drives them, remote memory is closer than local flash, and the most demanding clients are GPU threads, not CPU processes. The research of the last decade has measured each of these gaps and shown designs that close them: asynchronous I/O with hundreds of requests in flight, buffer managers that cost nothing on hits, placement-aware flash, indexes on remote memory, microsecond consensus, GPU-initiated storage access and query execution on GPUs.",
 "That does not make all current solutions obsolete. The best commercial systems have absorbed much of this research, and durable object storage, B-trees, write-ahead logs and erasure codes remain correct ideas in new implementations. What is obsolete is the general-purpose stack as the fast path: page cache, POSIX, local file systems as backends, one thread per request. What is missing is a storage layer designed for GPU clients and for AI's specific data (immutable, recomputable, content-addressed, bursty).",
 "The opportunity for a new system lies in specialization, not in out-running vendors on the same drives and network cards. Pick a workload whose assumptions let large parts of the stack go: KV caches, checkpoints, training shards, embeddings. Build it on the published prototypes, measure it against the hardware's limits rather than against existing products, and treat operational maturity as the long, unglamorous part of the work, which is where incumbents are hardest to beat."])
shout('Closing', 'FROM|SCRATCH')
lines('Glossary', [
 ('NVMe', 'The interface for SSDs on PCIe, with many deep hardware queues.'),
 ('IOPS', 'I/O operations per second, usually 4 KiB random reads or writes.'),
 ('SPDK', 'Storage Performance Development Kit: user-space, polling NVMe drivers.'),
 ('Write amplification', 'Bytes written to the medium per byte the application writes.'),
 ('FTL', 'Flash translation layer: the SSD firmware that maps logical blocks to flash pages.'),
 ('ZNS, FDP', 'Zoned namespaces and Flexible Data Placement: NVMe features that let the host influence where data lands in flash.'),
 ('LSM tree', 'Log-structured merge tree: an index that buffers writes and merges sorted runs in the background.'),
 ('Pointer swizzling', 'Replacing page identifiers with direct pointers when pages are in memory.'),
 ('Disaggregated memory', 'Memory in separate nodes, reached by RDMA or CXL, shared by compute nodes.'),
 ('Erasure code (k+m)', 'k data chunks plus m parity chunks; any m can be lost.'),
 ('LRC', 'Local reconstruction code: extra parities over subgroups for cheaper repairs.'),
 ('Lakehouse', 'Tables stored as open files on object storage, with transactions from a metadata log.')])
lines('Reading list', [
 ('I/O path', a('What modern NVMe storage can do', HAAS_LEIS) + '. ' + a('Against mmap', MMAP) + '. ' + a('LeanStore', LEANSTORE) + '. ' + a('vmcache', VMCACHE) + '. ' + a('Storage APIs compared', STORAGE_APIS)),
 ('Flash', a('ZNS', ZNS) + '. ' + a('FDP for flash caches', FDP_CACHELIB) + '. ' + a('FDP evaluation', FDP_EVAL) + '. ' + a('Ceph\'s lessons', CEPH)),
 ('Remote memory', a('Sherman', SHERMAN) + '. ' + a('ROLEX', ROLEX) + '. ' + a('FUSEE', FUSEE) + '. ' + a('CXL and scale-up databases', CXL_SCALEUP) + '. ' + a('Mu', MU)),
 ('GPUs', a('Crystal', CRYSTAL) + '. ' + a('Sirius', SIRIUS) + '. ' + a('BaM', BAM) + '. ' + a('GIDS', GIDS) + '. ' + a('CAGRA', CAGRA)),
 ('Objects and durability', a('S3 formal methods', S3_FORMAL) + '. ' + a('Lakehouse', LAKEHOUSE) + '. ' + a('Azure LRC', AZURE_LRC) + '. ' + a('Wide-stripe LRCs', CASCADED_LRC) + '. ' + a('DiskANN', DISKANN))])
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 3.08, December 12, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written from the papers, specifications and documentation linked throughout, with references checked against Crossref and arXiv. Figures reported by companies, including AWS, Alibaba and VAST Data, are their own claims. The SSD measurement ran on an Apple laptop through Python and the macOS file system, and it measures that stack as much as the drive. The other demonstrations (scripts/demo44.py) are models with their assumptions stated, run in seconds; the temporary 1 GiB test file was deleted afterward.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('3.08', 'December 12, 2026', 'Storage engines for RDMA, NVMe and GPU clusters: what to rebuild from scratch',
 'Which assumptions of databases and storage systems fail on 2026 hardware, and what the research offers instead: the NVMe I/O path and buffer managers, write amplification with ZNS and FDP, indexes and consensus on disaggregated memory and CXL, GPU query engines and GPU-initiated storage, object storage and lakehouses, wide erasure codes, vector search, and a design sketch for a new engine, with small demonstrations',
 'Article 3.08 of bitfilter: storage engines and databases for RDMA, NVMe and GPU clusters. Haas and Leis on NVMe, mmap, LeanStore, Umbra, vmcache, SPDK and io_uring, ZNS and FDP, LSM trees and learned indexes, Ceph BlueStore, Sherman, ROLEX, FUSEE, CXL databases, Mu, Crystal, Sirius, BaM, S3, lakehouses, erasure codes and LRCs, DiskANN and CAGRA, and opportunities for new systems.',
 'FROM|SCRATCH', 'A column of storage blocks on the left, with many thin dashed lanes fanning out to a grid of compute tiles on the right.', body)
os.makedirs(f'{ROOT}/issues/3/articles/08', exist_ok=True)
open(f'{ROOT}/issues/3/articles/08/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
