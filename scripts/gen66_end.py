# Part 13 (assessment), glossary, reading list and colophon of article 5.06, run from gen66.py via exec().
opener(13, 'Assessment', 'STATE', 'What is settled, what is argued, what is open.')
table('Settled and open', ['Question', 'State', 'Main sources'], [
 ['Do domain-specific chips beat CPUs on ML by large factors?', 'Settled since 2017', a('TPU v1', TPU1) + ', ' + a('Hennessy and Patterson', HP_GOLDEN)],
 ['Is data movement the main energy cost?', 'Settled; the ratios survive every process node', a('Horowitz', HOROWITZ) + ', ' + a('Sze et al.', SZE)],
 ['Is LLM decoding memory-bound on current chips?', 'Settled for dense models at common contexts', a('Memory wall', MEMWALL) + ', ' + a('Mind the Memory Gap', MEMGAP) + ', part 10'],
 ['Systolic arrays or SIMT with tensor cores?', 'Converged in ratios; differ in flexibility and software', 'Parts 3, 4, 10'],
 ['Can SRAM or wafer-scale machines serve frontier models economically?', 'Argued; per-user speed shown, cost per token unpublished', a('Groq', GROQ22) + ', ' + a('Cerebras', CEREBRAS_M)],
 ['Do captive hyperscaler chips pay off?', 'Argued; evidence mostly from the owners', a('TPU lessons', TPU_TEN) + ', ' + a('MTIA', MTIA1)],
 ['Can a larger domain compensate for weaker chips?', 'Shown for serving one model at scale', a('CloudMatrix384', CLOUDMATRIX)],
 ['Will analog or photonic compute matter for LLMs?', 'Open; demonstrated at small scale, photonics first in links', a('IBM analog', ANALOG) + ', ' + a('Lightmatter', PHOTON_LM)],
 ['How far below eight bits can training go?', 'Open', a('MX', MX) + ', ' + a('2.02', BF_GPU)],
 ['Can a non-CUDA stack reach parity?', 'Improving; co-design still required', a('Meta on AMD', META_AMD) + ', ' + a('Triton', TRITON)],
 ['Do export controls stop capability or redirect it?', 'Redirecting so far: bigger domains, domestic HBM', a('2023 rule', FR2023) + ', ' + a('Huawei keynote', HUAWEI_KEY)]])
essay('Assessment', 'ASSESSMENT', [
 "Ten years after the TPU entered production, the quantitative picture is clearer than the marketing suggests. The leading chips from NVIDIA, AMD and Google have converged on the same ratio of arithmetic to bandwidth, set by HBM and packaging, and differ mainly in their systems, their precision choices and their software. Peak arithmetic has grown fastest and matters least for the workload that now dominates, decoding, which is bound by bandwidth and capacity at every batch size in our model.",
 "The interesting architecture is therefore in the memory hierarchy and the network. SRAM machines, wafers, three-tier memories, LPDDR inference chips, prefill and decode variants, optical switches, 64-chip memory pools and 384-chip buses are all answers to the same question: how to bring more bytes to the arithmetic per joule and per dollar. The answers that win will be those that also come with software that runs the models people already have.",
 "Two things would change this picture: a model architecture whose decoding is compute-bound, which would reward the arithmetic every chip has in surplus, or a memory technology that breaks the HBM constraint. Neither is in sight in the published record at the end of 2026. Until one is, the right first question about any accelerator is not how many FLOPS it has, but how many bytes per second per watt it can move, and who will write its kernels."])
shout('Closing', 'BYTES|PER JOULE')
lines('Reading list', [
 ('Method', a('A New Golden Age', HP_GOLDEN) + '. ' + a('Roofline', ROOFLINE) + '. ' + a("Computing's Energy Problem", HOROWITZ) + '. ' + a('Efficient Processing of DNNs', SZE) + '. ' + a('The Hardware Lottery', LOTTERY) + '. ' + a('AI and Memory Wall', MEMWALL)),
 ('Systolic and dataflow', a('Why Systolic Architectures?', KUNG) + '. ' + a('Eyeriss', EYERISS) + '. ' + a('Timeloop', TIMELOOP) + '. ' + a('MAESTRO', MAESTRO) + '. ' + a('Gemmini', GEMMINI) + '. ' + a('DaDianNao', DADIANNAO)),
 ('TPU', a('TPU v1', TPU1) + '. ' + a('TPU v2/v3', TPU23) + '. ' + a('Ten Lessons', TPU_TEN) + '. ' + a('TPU v4', TPU4) + '. ' + a('Mission Apollo', APOLLO)),
 ('GPUs', a('Dissecting Volta', VOLTA_D) + '. ' + a('Hopper microbenchmarks', HOPPER_D) + '. ' + a('Blackwell microbenchmarks', BW_D) + '. ' + a('GPU interconnect', NVLINK_EVAL) + '. ' + a('MI300 (ISCA)', MI300_ISCA) + '. ' + a('Frontier', FRONTIER)),
 ('Other architectures', a('Think Fast (Groq)', GROQ20) + '. ' + a('Cerebras deep dive', CEREBRAS_M) + '. ' + a('SN40L', SN40L) + '. ' + a('Dissecting the IPU', IPU_D) + '. ' + a('MTIA', MTIA1) + '. ' + a('Ascend', ASCEND_HPCA) + '. ' + a('CloudMatrix384', CLOUDMATRIX)),
 ('Beyond CMOS', a('Analog AI chip', ANALOG) + '. ' + a('PCM in-memory compute', PCM64) + '. ' + a('NorthPole', NORTHPOLE) + '. ' + a('Photonic AI acceleration', PHOTON_LM) + '. ' + a('Large-scale photonic accelerator', PHOTON_LI)),
 ('Cost, numerics, software', a('LLMCompass', LLMCOMPASS) + '. ' + a('Chiplet Actuary', CHIPLET_ACT) + '. ' + a('MLPerf Training', MLPERF_T) + '. ' + a('MLPerf Inference', MLPERF_I) + '. ' + a('Microscaling', MX) + '. ' + a('FP8 formats', FP8) + '. ' + a('Triton', TRITON) + '. ' + a('MLIR', MLIR))])
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 5.06, December 17, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written from the papers, documentation and measurements linked throughout; DOIs were checked against Crossref and arXiv identifiers against arXiv. Specifications are vendor figures, dense, as published on December 17, 2026; announced parts (Maia 200, Ascend 950) and vendor performance comparisons are reported as claims. Google and AWS publish no chip power, so their efficiency per watt is not computed. Ridge points, efficiency ratios, export-control arithmetic, the decode bounds, Amdahl curves and the cost split are our arithmetic on published numbers (scripts/demo66.py, under a second); they are illustrations, not measurements, and the export-control figures are not legal classifications. Prices of accelerators are not published by their vendors and are not used. Several companies (Cerebras, Tenstorrent, Etched, d-Matrix, Rebellions) publish few comparable numbers; Chinese chips other than Ascend are described from conference papers because specifications are largely unpublished in English.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('5.06', 'December 17, 2026', TITLE, SUBTITLE, DESC, 'AI|ACCELERATORS', 'A grid of small squares with a bright diagonal wavefront sweeping across it: a systolic array mid-computation.', body)
os.makedirs(f'{ROOT}/issues/5/articles/06', exist_ok=True)
open(f'{ROOT}/issues/5/articles/06/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
