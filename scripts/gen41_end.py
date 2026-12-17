# Assessment, glossary, reading list and colophon of article 3.05, run from gen41.py via exec().
h.part = None
essay('Assessment', 'ASSESSMENT', [
 "The state of the art in normalizing unstructured and semi-structured data is not a model but an architecture. Document parsing has split into cheap modular pipelines that keep provenance and VLMs for hard pages. Extraction has split into span-based encoders for stable schemas and grounded, schema-constrained generation for open ones. Entity resolution still rests on blocking and the Fellegi–Sunter framework, with transformers and language models improving comparisons on the uncertain pairs. Terminology linking is retrieval and rerank over the vocabulary, never recall from a model's memory.",
 "Language models added zero-shot capability, world knowledge and code generation, and the research shows clearly where they help: scarce labels, changing schemas, heterogeneous small tasks, hard cases. It shows equally clearly where they do not: identifiers from memory, high-volume stable extraction, conventions that need metadata, and anything that must be audited without provenance. The most useful papers of 2023–2026 are the ones that measured both sides.",
 "For an industry team the practical reading is to treat each stage as a cascade from rules to small models to large models to people. Measure on your own documents at field level, demand provenance for every value, and model the errors of every source, including the model's. The questions that remain open (evaluation, drift, calibration, joint resolution) are engineering-research problems that reward teams who instrument their pipelines."])
shout('Closing', 'SAME|THING')
lines('Glossary', [
 ('Normalization', 'Turning varied representations into canonical values, entities and identifiers.'),
 ('Layout-aware model', 'A model that encodes text together with its position on the page.'),
 ('OCR-free model', 'A model that reads document images and generates structured text directly.'),
 ('Constrained decoding', 'Masking tokens during generation so that output always fits a grammar or schema.'),
 ('Grounding', 'Requiring each extracted value to cite the source span it came from.'),
 ('Entity resolution', 'Deciding which records refer to the same real-world entity.'),
 ('Blocking', 'Generating candidate pairs cheaply so that only plausible pairs are compared.'),
 ('m and u probabilities', 'How likely a field comparison outcome is among true matches and among non-matches.'),
 ('Entity linking', 'Mapping a mention to an identifier in a knowledge base or terminology.'),
 ('Schema matching', 'Finding correspondences between the fields of two schemas.'),
 ('Labeling function', 'A heuristic program that labels data noisily, combined with others by a label model.'),
 ('Cascade', 'Routing each record through increasingly expensive components until one is confident.')])
lines('Reading list', [
 ('Documents', a('LayoutLMv3', LAYOUTLM3) + '. ' + a('Donut', DONUT) + '. ' + a('DocLayNet', DOCLAYNET) + '. ' + a('PubTables-1M', PUBTABLES) + '. ' + a('Docling', DOCLING) + '. ' + a('OmniDocBench', OMNIDOC)),
 ('Extraction', a('Generative IE survey', IE_SURVEY) + '. ' + a('Not a good few-shot extractor', NOT_GOOD) + '. ' + a('GLiNER', GLINER) + '. ' + a('Outlines', OUTLINES) + '. ' + a('Grammar-Aligned Decoding', GAD) + '. ' + a('JSONSchemaBench', JSONBENCH)),
 ('Resolution', a('Fellegi and Sunter', FS69) + '. ' + a('Magellan', MAGELLAN) + '. ' + a('DeepMatcher', DEEPMATCHER) + '. ' + a('Ditto', DITTO) + '. ' + a('LLM entity matching', PEETERS) + '. ' + a('WDC Products', WDCP)),
 ('Terminologies', a('UMLS', UMLS) + '. ' + a('SapBERT', SAPBERT) + '. ' + a('MedCAT', MEDCAT) + '. ' + a('Poor medical coders', POOR_CODERS) + '. ' + a('FiNER-139', FINER) + '. ' + a('MAVE', MAVE)),
 ('Tables and cleaning', a('Valentine', VALENTINE) + '. ' + a('HoloClean', HOLOCLEAN) + '. ' + a('Baran', BARAN) + '. ' + a('Can foundation models wrangle your data?', WRANGLE) + '. ' + a('Jellyfish', JELLYFISH)),
 ('Supervision and cost', a('Data programming', DATAPROG) + '. ' + a('Snorkel', SNORKEL) + '. ' + a('Structure learning', STRUCTURE) + '. ' + a('Distilling step-by-step', DISTILL) + '. ' + a('FrugalGPT', FRUGAL))])
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 3.05, December 12, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written from the papers linked throughout. arXiv identifiers were checked against arXiv and DOIs against Crossref. Reported results are the authors' own, mostly as stated in their abstracts. Companies and products appear only where a paper describes them. The demonstrations (scripts/demo41.py) use synthetic data, involve no language model and run in seconds. Their numbers illustrate methods and are not benchmarks.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('3.05', 'December 12, 2026', 'Normalizing unstructured and semi-structured data: document parsing, extraction, entity resolution and terminology linking since 2016',
 'The research state of the art in turning documents, text, tables and logs into canonical data: layout-aware and OCR-free document models, generative and span-based extraction, constrained decoding and its distortions, Fellegi–Sunter record linkage, learned and LLM entity matching, biomedical, financial and commerce terminologies, schema matching, cleaning, weak supervision, distillation and cascades, by industry, with small demonstrations',
 'Article 3.05 of bitfilter: normalizing unstructured and semi-structured data in the age of AI. LayoutLM, Donut, Nougat, DocLayNet, PubTables-1M, Docling, OmniDocBench; UIE, GLiNER, Outlines, XGrammar, grammar-aligned decoding; Fellegi–Sunter, Magellan, DeepMatcher, Ditto, LLM entity matching; UMLS, SapBERT, MedCAT, ICD coding, FiNER, MAVE, CUAD; Valentine, HoloClean, Raha, Baran, foundation models for data wrangling; Snorkel, distillation and cascades.',
 'SAME|THING', 'Scattered fragments of different sizes on the left, sorted into an aligned grid on the right.', body)
os.makedirs(f'{ROOT}/issues/3/articles/05', exist_ok=True)
open(f'{ROOT}/issues/3/articles/05/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
