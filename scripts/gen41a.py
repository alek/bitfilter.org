# Note, part 1 (documents) and part 2 (extraction) of article 3.05, run from gen41.py via exec().
CN = D['constrained']; DT = D['dates']; QT = D['quantities']

essay('A note before we start', 'A NOTE', [
 "Most of the data a business runs on does not arrive in tables. It comes as scanned invoices, PDFs of contracts and filings, clinical notes, product listings written by thousands of sellers, logs, emails and spreadsheets whose columns mean something different in each department. Before any of it can be counted, joined or audited it has to be normalized. That means locating the text, extracting the facts, deciding which records refer to the same thing and mapping names to the codes an industry uses: ICD-10 for diagnoses, XBRL tags for financial statements, a product taxonomy for a catalog.",
 "Since 2023 the default answer to all of this has been 'ask a large language model'. This article surveys what the research literature shows beyond that answer: the document models, extraction methods, entity-resolution theory, terminology linkers, cleaning systems and supervision techniques that still define the state of the art, where language models have helped, and where measured results say they have not. Product and vendor claims are left out unless a paper backs them.",
 "Five small demonstrations go with it, all on synthetic data and all running in seconds with no language model and no network: probabilistic record linkage, mapping clinical abbreviations to a terminology, the ambiguity of dates and units, the distribution that grammar-constrained decoding actually samples from, and weak supervision with correlated rules. Current to December 12, 2026."])
table('What normalization means', ['Stage', 'Input', 'Output', 'Research area'], [
 ['Parsing', 'Scans, PDFs, HTML, images', 'Text with layout, reading order, tables', 'Document AI, OCR, layout analysis'],
 ['Extraction', 'Text', 'Entities, relations, attributes, values', 'Information extraction, NER, structured generation'],
 ['Value normalization', 'Dates, amounts, units, addresses', 'Canonical values', 'Temporal and quantity normalization, address parsing'],
 ['Entity resolution', 'Records from several sources', 'Clusters of records about the same entity', 'Record linkage, entity matching'],
 ['Linking', 'Mentions', 'Identifiers in a terminology or knowledge base', 'Entity linking, concept normalization, coding'],
 ['Schema mapping', 'Columns and fields', 'Correspondences to a target schema', 'Schema matching, data integration'],
 ['Cleaning', 'Integrated data', 'Detected and repaired errors', 'Data cleaning, constraint repair']],
 'The stages overlap and are often trained jointly, but each has its own literature, benchmarks and failure modes.')
lines('Since 2016', [
 ('2016–2018', 'Data programming and Snorkel (weak supervision); Magellan (entity matching as an engineering system); DeepMatcher; HoloClean (cleaning by probabilistic inference); OpenTag (product attributes).'),
 ('2019–2020', 'LayoutLM joins text and layout; BLINK and SapBERT for linking; Ditto brings pretrained transformers to entity matching; TAPAS and TaBERT for tables.'),
 ('2021–2022', 'Donut and Pix2Struct read documents without OCR; DocLayNet and PubTables-1M; Valentine benchmarks schema matching; FiNER-139 for XBRL; "Can Foundation Models Wrangle Your Data?"'),
 ('2023', 'Language models enter every stage; studies find fine-tuned small models often still win at extraction; Outlines makes grammar-constrained decoding cheap; Nougat parses scientific PDFs.'),
 ('2024', 'Open document pipelines (Docling, MinerU) and VLM parsers; XGrammar; LLMs measured as poor medical coders; Grammar-Aligned Decoding shows constrained sampling distorts the model.'),
 ('2025–2026', 'OmniDocBench and olmOCR; JSONSchemaBench; small-plus-large hybrids for schema matching and extraction become the standard design.')])

# Part 1
opener(1, 'Documents', 'LAYOUT', 'Before extraction, finding the text.')
essay('Text plus layout', 'LAYOUTLM', [
 "For decades document processing was OCR followed by rules: find the text, then find the field by its position or a nearby keyword. Microsoft's " + a('LayoutLM', LAYOUTLM) + " (2019) changed the representation. It pretrains a transformer on text tokens together with their bounding-box coordinates, so 'Total' at the bottom right of an invoice and 'Total' in a paragraph get different embeddings. " + a('LayoutLMv2', LAYOUTLM2) + " added image features and " + a('LayoutLMv3', LAYOUTLM3) + " (2022) unified text and image masking in pretraining.",
 "These models made form understanding a fine-tuning problem: a few hundred labeled documents of a type, such as receipts, forms or invoices, are enough to train a field extractor that tolerates layout variation. They still depend on an OCR engine, and their errors are often the OCR's: a misread digit in an amount propagates silently.",
 "The lesson that has lasted is that layout is part of meaning. Every later approach, including vision-language models, keeps spatial information in some form, and much of the extraction error that remains in production comes from losing it: reading order across columns, table cells merged in conversion, footnotes attached to the wrong number."])
essay('Without OCR', 'OCR-FREE', [
 a('Donut', DONUT) + " (2022) dropped the OCR stage. An image encoder reads the document and a text decoder writes out the structured result directly, for example JSON for a receipt. " + a('Pix2Struct', PIX2STRUCT) + " pretrained a similar model by having it predict the HTML of web-page screenshots. Meta's " + a('Nougat', NOUGAT) + " (2023) does the same for scientific papers, converting PDF pages to markup with equations and tables, where OCR pipelines had been weakest.",
 "The OCR-free approach removes one source of error and adds others. Models that generate text from pixels can hallucinate: they write plausible tokens that are not on the page, repeat lines, or skip them, especially on long or degraded pages. Nougat's authors documented repetition loops. A field extractor built on OCR fails by misreading, while a generative reader can also fail by inventing, which is harder to detect.",
 "General vision-language models have since absorbed this approach. " + a('GOT-OCR 2.0', GOT) + " (2024) presents a unified end-to-end 'OCR-2.0' model, and the Allen Institute's " + a('olmOCR', OLMOCR) + " (2025) fine-tunes a 7-billion-parameter VLM to linearize PDFs at scale for training data, with anchoring text from the PDF itself to reduce invention."])
essay('Layout and tables, measured', 'DATASETS', [
 "Progress in document parsing has followed its datasets. IBM's " + a('DocLayNet', DOCLAYNET) + " (2022) is 80,863 manually annotated pages from financial, legal, scientific, patent, manual and tender documents, labeled with 11 layout classes. Models trained on earlier, automatically labeled scientific data generalized poorly to it, which showed how much layout varies across industries.",
 "Tables are the hardest element and the most valuable. Microsoft's " + a('PubTables-1M', PUBTABLES) + " (2022) provides nearly a million tables from scientific articles with full structure annotations. Its Table Transformer (TATR) detects tables and recognizes rows, columns, spanning cells and headers. The paper also identified an annotation problem, 'oversegmentation' of cells in earlier datasets, that had made models look worse than they were and benchmarks less consistent.",
 "Benchmarks for whole-page parsing came later. " + a('OmniDocBench', OMNIDOC) + " (CVPR 2025) evaluates pipelines and end-to-end models on diverse PDF pages with annotations for text, formulas, tables and reading order. It reports that no approach dominates: pipeline tools are strong on some document types and VLMs on others, and tables and reading order remain the weakest points across the board."])
essay('Pipelines are back', 'PIPELINES', [
 "Open-source pipelines combine specialized models: layout detection, table structure recognition, OCR where needed, formula recognition and a reading-order model, each replaceable. IBM's " + a('Docling', DOCLING) + " (2024) and Shanghai AI Lab's " + a('MinerU', MINERU) + " (2024) are the best documented. Both convert PDFs into structured Markdown or JSON and keep page coordinates for every element, so a downstream fact can be traced back to its location.",
 "Their advantages over end-to-end VLM parsing are cost, determinism and provenance. A layout model of a few million parameters runs on a CPU. Its output is the same every time. And every element has a bounding box, which matters in regulated settings where an extracted number must be shown in its source. Their disadvantage is brittleness at the joins: an error in layout detection propagates to every later stage.",
 "The research consensus by 2026 is a hybrid. Pipelines handle the easy majority of pages cheaply, and a VLM is called for pages the pipeline flags as hard, such as handwriting, complex tables and low-quality scans. The same cascade structure appears again in parts 3 and 6."])
table('Document parsing approaches', ['Approach', 'Examples', 'Strengths', 'Typical failures'], [
 ['OCR + rules or templates', 'Classic capture systems', 'Cheap, predictable on fixed forms', 'Breaks on new layouts'],
 ['OCR + layout-aware encoder', a('LayoutLM v1–v3', LAYOUTLM3), 'Fine-tunes on few examples; field extraction', 'Inherits OCR errors; needs labels per document type'],
 ['OCR-free generator', a('Donut', DONUT) + ', ' + a('Nougat', NOUGAT), 'One model; handles math and markup', 'Hallucination, repetition, long pages'],
 ['Modular pipeline', a('Docling', DOCLING) + ', ' + a('MinerU', MINERU), 'Provenance, cost, determinism', 'Errors compound across stages'],
 ['General VLM', a('GOT-OCR 2.0', GOT) + ', ' + a('olmOCR', OLMOCR), 'Robust to variety; reads charts and handwriting', 'Cost; invention; weak coordinates']])
essay('What still fails', 'STILL', [
 "Three problems persist across approaches. The first is reading order: multi-column layouts, sidebars, footnotes and tables split across pages still defeat models regularly, and a wrong reading order corrupts everything downstream while looking fluent. The second is tables with spanning headers, nested structure or numbers whose meaning depends on a unit stated three rows up. The third is long documents, where page-level models lose context and document-level references ('as defined in Section 2.1') are left unresolved.",
 "Evaluation lags as well. Text-similarity metrics such as edit distance reward a transcription that gets most characters right, even if it puts a decimal point in the wrong place. Question-answering benchmarks such as " + a('DocVQA', DOCVQA) + " measure whether a model can answer, not whether every number was captured. Industry users care about field-level exactness on their own document types, which public benchmarks rarely measure.",
 "Practitioners writing in this literature recommend testing on a sample of one's own documents with field-level ground truth before choosing a parser. The rankings on public leaderboards differ enough by document type that they are a poor guide to any particular collection."])

# Part 2
opener(2, 'Extraction', 'SCHEMA', 'From text to fields, and how to keep the model honest.')
essay('From tagging to generation', 'NER', [
 "Information extraction was a sequence-labeling problem for most of its history: tag each token as the beginning, inside or outside of an entity, with conditional random fields and later BiLSTMs and BERT. Relation extraction classified pairs of entities. Each task had its own model and its own labeled data.",
 a('UIE', UIE) + " (2022) unified the tasks as text-to-structure generation: one model, prompted with a schema, writes entities, relations and events in a structured language. Large language models made this the dominant framing, and the " + a('survey of generative information extraction', IE_SURVEY) + " (2023, updated since) catalogs hundreds of papers. At the other end, " + a('GLiNER', GLINER) + " (2023) showed that a small bidirectional encoder trained to match spans against entity-type descriptions could beat ChatGPT at zero-shot named-entity recognition, at a fraction of the cost.",
 "The two families now coexist. Generative extraction handles open schemas and long-range relations. Span-based encoders handle high-volume, fixed-schema extraction, where speed, calibration and exact offsets matter."])
essay('LLMs are not always better', 'NOT|ALWAYS', [
 "The most-cited caution is Ma and colleagues' " + a('Large Language Model Is Not a Good Few-shot Information Extractor, but a Good Reranker for Hard Samples!', NOT_GOOD) + " (2023). Across named-entity, relation and event extraction datasets, fine-tuned small models outperformed few-shot large models in most settings, and the large models were slower and costlier. What worked was a division of labor: the small model extracts, and the large model reranks only the hard cases where the small model is uncertain.",
 "Clinical work gave a more optimistic picture for settings without labeled data. Agrawal and colleagues' " + a('Large Language Models are Few-Shot Clinical Information Extractors', CLINICAL_IE) + " (2022) showed GPT-3 extracting medication attributes, acronym expansions and coreference from clinical text with little or no task-specific training, on new datasets released with the paper.",
 "The pattern holds across the literature reviewed here. Large models win when labels are scarce and schemas change. Fine-tuned small models win when the schema is stable and labeled data exist. And many of the best systems use both. Distilling large-model annotations into a small model, part 6, is how many teams move from the first situation to the second. Article " + a('1.01', BF_DECISION) + " discusses the related evidence that small models still win at typed decisions."])
table('Extraction approaches', ['Approach', 'Examples', 'Labels', 'Output', 'Best when'], [
 ['Sequence labeling', 'CRF, BiLSTM, BERT taggers', 'Many', 'Spans with offsets', 'Fixed schema, high volume'],
 ['Span matching against type descriptions', a('GLiNER', GLINER), 'Few or none', 'Spans with offsets', 'Many entity types, low cost'],
 ['Unified text-to-structure', a('UIE', UIE), 'Some', 'Structured records', 'Several tasks in one model'],
 ['Prompted LLM', a('Clinical IE', CLINICAL_IE), 'None', 'JSON, possibly ungrounded', 'No labels, changing schema'],
 ['Small model + LLM reranker', a('Ma et al.', NOT_GOOD), 'Some', 'Spans, reranked', 'Mostly easy, some hard cases']])
essay('Constrained decoding', 'GRAMMAR', [
 "When a model writes structured output, it can write invalid structure: a missing brace, a date in the wrong format, a code not in the code list. Constrained decoding prevents this by masking, at each step, every token that cannot continue a valid output. Willard and Louf's " + a('Efficient Guided Generation', OUTLINES) + " (2023, the Outlines library) showed how to precompute the masks for regular expressions and JSON schemas by compiling them to finite-state machines indexed by the vocabulary, making the cost per token nearly zero. " + a('XGrammar', XGRAMMAR) + " (2024) extended efficient masking to context-free grammars.",
 a('JSONSchemaBench', JSONBENCH) + " (2025) tested constrained-decoding frameworks on about 10,000 real-world JSON schemas. It found that none supported every schema feature, that frameworks differed in coverage and speed, and that constraints can improve task accuracy as well as validity. " + a('Let Me Speak Freely?', FREELY) + " (2024) reported the opposite effect on reasoning tasks: forcing a format degraded answers. Later commentary attributed much of that to prompt design, and the question is still argued.",
 "Article " + a('1.16', BF_GENRET) + " covers constrained decoding over a fixed set of identifiers with a prefix tree, and article " + a('1.01', BF_DECISION) + " covers it for typed decisions. The point to add here is subtler: valid by construction is not the same as correct, and the masking itself changes which valid output the model produces."])
math('What masking samples from', [
 ('Model over strings', r'P(s) = \prod_{t} p(s_t \mid s_{<t})'),
 ('What we want', r'Q^{*}(s) \propto P(s)\,\mathbf{1}[s \in \mathcal{G}]'),
 ('Allowed next tokens', r'A_t = \{v : s_{<t}v \text{ extends to } \mathcal{G}\}'),
 ('Token masking', r'Q_{\text{mask}}(s) = \prod_{t} \frac{p(s_t \mid s_{<t})}{\sum_{v \in A_t} p(v \mid s_{<t})}'),
 ('The gap', r'Q_{\text{mask}} \neq Q^{*}\ \text{in general}')],
 'G is the set of valid strings, and the two distributions differ whenever probability mass is pruned unevenly across prefixes. Masking renormalizes locally at each step, so a prefix whose valid continuations are improbable gets the same local share as one whose continuations are likely. Park and colleagues\' ' + a('Grammar-Aligned Decoding', GAD) + ' (NeurIPS 2024) proved the distortion and proposed an adaptive sampler that converges to Q*.')
code('Demonstration: valid, but whose answer?', f"""# scripts/demo41.py, section 4. A toy model chooses a two-token code;
# only "A1", "A2" and "B7" are valid. The model mostly wants to write "X1"
# or "A9" (invalid), and among valid codes it strongly prefers "B7".

share of unconstrained samples that are valid:   {CN['unconstrained_valid_rate']:.0%}

valid code   model's own preference   token-level masking
               (renormalized)
""" + '\n'.join(f"  {s}            {CN['target'][s]:6.1%}                {CN['token_masking'][s]:6.1%}" for s in ('A1', 'A2', 'B7')) + f"""

KL(model || masked) = {CN['kl']:.2f} nats""",
 "Masking guarantees a valid code, but it turns the model's 75% preference for B7 into 25%. At the first step it keeps A and B in their original 3:1 ratio, without knowing that most of A's continuations are invalid and most of B's are not. In extraction, that means a grammar can push a model toward a valid code it did not believe. Schemas with enumerations should be checked with this in mind, or the candidates scored as whole strings.")
image('Masking changes the answer', 'constrained', 480, f"Probability of each valid code: the model's own preference restricted to valid codes (white) against what token-level masking produces (gray), for A1, A2 and B7. The model prefers B7 at {CN['target']['B7']:.0%}, while masking gives it {CN['token_masking']['B7']:.0%}. scripts/demo41.py, section 4.")
essay('Grounding every value', 'PROVENANCE', [
 "An extracted value without a source is hard to trust and impossible to audit. Classic span-based extractors return character offsets by construction. Generative extractors do not, and they can produce values that appear nowhere in the document: a normalized date where the text had a relative one, or a plausible invoice number made up from context.",
 "The response in recent systems is to require grounding. The model must return each value together with the exact span it came from, and code checks that the span exists and contains the value. Google's open-source " + a('LangExtract', LANGEXTRACT) + " library (2025) is built around this, mapping every extraction back to source offsets. Document pipelines such as Docling keep page coordinates for the same reason. Values that cannot be grounded are flagged for review, not silently accepted.",
 "Grounding turns hallucination from a silent error into a detectable one, at the cost of rejecting legitimate inferences, such as a total computed from line items or a date resolved from 'next Tuesday'. Those need a separate, explicit normalization step, with the source span and the rule applied both recorded."])
essay('Dates, quantities and addresses', 'VALUES', [
 "Value normalization is the least glamorous step and the one with the oldest working solutions. Temporal expressions are normalized to the TimeML standard by rule-based systems such as " + a('HeidelTime', HEIDELTIME) + " (2010) and Stanford's " + a('SUTime', SUTIME) + " (2012). They resolve 'last Friday' against a document date and remain hard to beat on precision. Quantities need unit recognition and conversion, as in " + a('CQE', CQE) + " (2023). Addresses are parsed by statistical models such as " + a('libpostal', LIBPOSTAL) + ", trained on OpenStreetMap data in many languages.",
 "Language models handle the variety of formats well and the conventions badly. They will convert '03/04/2025' without saying whether they assumed March or April, and '4,5 kg' without noticing that the comma is a European decimal separator. These are not reasoning failures. The information to resolve them is outside the string: the document's locale, its source, its other dates.",
 f"The demonstration overleaf makes the point with plain rules. Of slash- and dot-formatted dates in the synthetic sample, {DT['ambiguous_slash_share']:.0%} are ambiguous between day-first and month-first readings, so any parser, rule or model, must guess or ask for context. Normalization systems in regulated industries record the convention applied as metadata."])
code('Demonstration: dates and units', f"""# scripts/demo41.py, section 3. {DT['n']:,} synthetic dates in seven formats
# (ISO, US slash, European slash, "Dec 12, 2026", "12 Dec 2026", dotted,
# two-digit years). A rule parser returns every valid reading.

first reading correct:                  {DT['parsed_first_choice_correct']:.1%}
strings with two valid readings:        {DT['ambiguous']:.1%}
  ...among slash and dot formats:       {DT['ambiguous_slash_share']:.1%}

quantities to grams (rules over a small unit table):
""" + '\n'.join(f"  {q!r:<16} -> {('%.1f g' % v) if v is not None else 'not parsed'}" for q, v in QT.items()),
 "The rules parse common forms exactly, and fail loudly on compound forms ('3 lb 4 oz'), words ('two pounds') and rare units (stones). They also fail silently once: '4,5 kg' becomes 45 kg because the comma is read as a thousands separator. Silent failures like this, not missing coverage, are what normalization pipelines must guard against, with locale metadata, range checks and cross-field validation.")
