# Closing, glossary, reading list and colophon of article 5.11, run from gen71.py via exec().
shout('Closing', 'SMALL|BY DESIGN')
lines('Glossary', [
 ('Five-minute rule', 'Gray and Putzolu\'s break-even reuse interval for keeping a page in memory rather than reading it from storage.'),
 ('Content-defined chunking', 'Splitting data at boundaries chosen by a rolling hash of the content, so that edits move only nearby boundaries.'),
 ('Merkle DAG', 'A graph whose nodes are identified by hashes of their content and children, as in Git and Software Heritage.'),
 ('RLZ', 'Relative Lempel-Ziv: each document is encoded as copies from a shared reference dictionary, so it decodes independently.'),
 ('BWT', 'Burrows–Wheeler transform: a reversible permutation of a text that groups similar contexts and underlies FM-indexes.'),
 ('FM-index, r-index', 'Self-indexes over the BWT; the r-index takes space proportional to the number r of runs in it.'),
 ('Posting list', 'The sorted list of documents (and optionally positions) that contain a term or n-gram.'),
 ('Elias–Fano', 'A code for sorted integers with low bits stored verbatim and high bits in unary, supporting random access.'),
 ('Sparse grams', 'Variable-length n-grams cut where interior bigram weights are lower than the ends, used by GitHub code search.'),
 ('WAND, block-max WAND', 'Dynamic pruning algorithms that skip documents or blocks whose score bound cannot reach the current top k.'),
 ('Xor and binary fuse filters', 'Static approximate-membership filters storing fingerprints so that the xor of three cells equals a key\'s fingerprint.'),
 ('Range filter', 'A filter that answers whether any key lies in an interval.'),
 ('MinHash, SimHash', 'Sketches that estimate the similarity of two sets or documents from short signatures.'),
 ('LRC', 'Local reconstruction codes: erasure codes with local parity groups that cut repair reads.'),
 ('Product quantization', 'Compressing a vector as indexes of learned centroids for each of its subvectors.')])
lines('Reading list', [
 ('Cost', a('Gray and Putzolu', GRAY87) + '. ' + a('Appuswamy et al.', APPU19) + '. ' + a('Five-minute rule 40 years later', FIVEMIN40) + '. ' + a('Fontana and Decad', FONTANA) + '. ' + a('AI and Memory Wall', MEMWALL) + '. ' + a('McCallum price data', MCCALLUM_MEM)),
 ('Code at scale', a('Software Heritage graph dataset', SWH_GRAPHDS) + '. ' + a('Graph compression', SWH_COMPRESS) + '. ' + a('DéjàVu', DEJAVU) + '. ' + a('How developers search', SADOWSKI) + '. ' + a('GitHub code search', GH_BLACKBIRD) + '. ' + a('Cox, trigram index', COX_TRIGRAM)),
 ('Deduplication and compression', a('LBFS', LBFS) + '. ' + a('FastCDC', FASTCDC) + '. ' + a('Meyer and Bolosky', MEYER11) + '. ' + a('RFC 8878', ZSTD_RFC) + '. ' + a('RLZ for web collections', RLZ_WEB) + '. ' + a('OpenZL', OPENZL25) + '. ' + a('Language Modeling Is Compression', LMCOMP) + '. ' + a('CLP', CLP)),
 ('Succinct indexes', a('Navarro and Mäkinen', NAV_MAK) + '. ' + a('Compact Data Structures', COMPACT_BOOK) + '. ' + a('Repetitive collections I', NAV_REP1) + '. ' + a('II', NAV_REP2) + '. ' + a('r-index', RINDEX) + '. ' + a('Succinct', SUCCINCT) + '. ' + a('BlowFish', BLOWFISH)),
 ('Inverted indexes', a('Pibiri and Venturini', PIBIRI) + '. ' + a('Quasi-succinct indices', QSI) + '. ' + a('Partitioned Elias–Fano', PEF) + '. ' + a('Recursive graph bisection', BP16) + '. ' + a('Block-max WAND', BMW) + '. ' + a('PISA', PISA) + '. ' + a('Selective search', SELECTIVE)),
 ('Filters and sketches', a('Bloom', BLOOM) + '. ' + a('Xor filters', XOR) + '. ' + a('Binary fuse', BFUSE) + '. ' + a('Ribbon', RIBBON) + '. ' + a('SuRF', SURF) + '. ' + a('Grafite', GRAFITE) + '. ' + a('HyperLogLog', HLL) + '. ' + a('SimHash at web scale', SIMHASH) + '. ' + a('BitFunnel', BITFUNNEL)),
 ('Storage and tiers', a('Azure LRC', AZURE_LRC) + '. ' + a('XORing Elephants', XORELEPH) + '. ' + a('f4', F4) + '. ' + a('Pelican', PELICAN) + '. ' + a('Dataset versioning', VERSIONING) + '. ' + a('Vitter survey', VITTER01) + '. ' + a('NVMe', NVME23) + '. ' + a('TPP', TPP) + '. ' + a('Pond', POND) + '. ' + a('Cloud object storage', COS23)),
 ('GPUs and vectors', a('Where is the data?', GREGG) + '. ' + a('Hyperscan', HYPERSCAN) + '. ' + a('GPU NFAs', NFAGPU) + '. ' + a('GPU filters', GPUFILT) + '. ' + a('GPU integer compression', GPUTILE) + '. ' + a('DiskANN', DISKANN) + '. ' + a('SPANN', SPANN) + '. ' + a('RaBitQ', RABITQ) + '. ' + a('ColBERTv2', COLBERT2)),
 ('In bitfilter', a('3.08 Storage engines', BF_STORAGE) + '. ' + a('2.10 RDMA and KV caches', BF_RDMA) + '. ' + a('3.05 Normalizing data', BF_NORM) + '. ' + a('2.08 Generative retrieval', BF_GENRET) + '. ' + a('3.03 GPU programming', BF_GPU) + '. ' + a('5.06 AI accelerators', BF_ACC) + '. ' + a('5.05 Site reliability', BF_SRE))])
sec('Colophon', f'''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 5.11, December 18, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written from the papers and engineering writing linked throughout. DOIs were checked against Crossref, arXiv identifiers against the arXiv API and other pages for a live response on December 18, 2026. Figures attributed to papers are the authors' reported results on their own data. GitHub's code-search figures come from its 2023 engineering post and are the company's claims about its own system. DRAM and NAND price changes are TrendForce forecasts and press reports, not transaction prices. Matsuoka's 2026 paper is a scenario analysis. A few details are stated from general knowledge rather than a fetched source: the storage overhead of the Azure LRC configuration, the space figures for binary fuse filters, and the origin of Zoekt.</dd>
    <dt>Measurements</dt><dd>scripts/demo71.py reads the .py files of the CPython standard libraries installed on one laptop (3.9, 3.11 and 3.14; {DD['files']:,} files, {mb(C['total_bytes'])}), excluding site-packages, and runs in about two and a half minutes without network access. It measures whole-file, fixed-block and content-defined-chunking deduplication (a simplified FastCDC), zstd 1.5.7 and xz compression with and without dictionaries and long windows, a document-level trigram index with posting sizes under three codings, trigram query selectivity for 50 randomly sampled identifiers (which vary between runs), Bloom, blocked Bloom and xor filters on 200,000 random keys, per-shard n-gram routing and the growth of distinct n-grams. Temporary files are deleted. Figures by scripts/art71.py; the cover shows a Bloom filter's bit array crossed by probe paths.</dd>
    <dt>Cost model</dt><dd>The budget in part 11 uses round, illustrative prices (flash $100 per TB, DRAM $10 per GB, disk $20 per TB, $8,000 per server, $0.15 per kWh) and assumptions about duplication, compression and index size stated in the text. It is a structure for reasoning, not a quotation, and it leaves out hosting, bandwidth, people and software.</dd>
    <dt>Left out</dt><dd>Vendor products, managed search services and hardware datasheets; storage-engine internals covered in bitfilter 3.08; generative retrieval (2.08); and security aspects of code search such as secret scanning.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('5.11', 'December 18, 2026', TITLE, SUBTITLE, DESC, 'BIT|BUDGET', 'A dark field of small bright squares, the set bits of a Bloom filter, crossed by a few thin wandering lines.', body)
os.makedirs(f'{ROOT}/issues/5/articles/11', exist_ok=True)
open(f'{ROOT}/issues/5/articles/11/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
