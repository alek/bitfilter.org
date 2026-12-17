# Part 11, assessment and colophon of article 2.08, run from gen32.py via exec().

# Part 11
opener(11, 'Open problems', 'OPEN|PROBLEMS', 'What remains unsolved in November 2026.')
lines('Open problems', [
 ('The tail', 'Rarely seen documents and items, where dense retrieval still wins and exposure limits what the model learns.'),
 ('Updates', 'Indexing new documents without forgetting old ones or rewriting identifiers already learned.'),
 ('Ambiguity', 'Identifiers that stay unique to the relevant documents when near-duplicates and hard negatives abound.'),
 ('Search', 'Decoding that does not lose the best document to an early pruning, without a beam as wide as the result list.'),
 ('Evaluation', 'Item-level metrics, collision-aware scoring and benchmarks at realistic scale with fresh queries.'),
 ('Scaling', 'Whether semantic-ID capacity saturates, and what to scale: model, identifiers, data or exposure.'),
 ('Integration', 'Retrieval and generation in one model without degrading either.'),
 ('Theory', 'A theory of what a model can memorize per parameter, and of when constrained decoding is optimal.')])
essay('Assessment', 'ASSESSMENT', [
 "Generative retrieval has gone through the usual cycle. In 2022 it promised to replace the index; in 2023 it failed to scale; from late 2023 better identifiers and ranking losses brought it to the level of dense retrieval on MS MARCO, and theory showed it to be a relative of dense retrieval rather than a different kind of thing. By 2026 the claims have settled into a clear shape.",
 "It is strong where training data are dense: popular documents, repeated queries, items with long interaction histories. There it can beat dense retrieval, as Octen-WebGR did on navigational search, while serving from a fraction of the memory. It is weak where data are sparse: rare documents, new items, near-duplicates. There dense and sparse retrieval remain better, and the best systems combine them.",
 "Its biggest success is indirect. Semantic IDs, invented to make documents generatable, turned out to be a good way to give items a vocabulary that language models and sequence models can use. Recommendation systems at Kuaishou, YouTube, Spotify, Taobao, Meta and Snap run on them. For document search the index has not disappeared into the weights; part of it has."])
shout('Closing', 'GENERATIVE|RETRIEVAL')
lines('Glossary', [
 ('Generative retrieval', 'Retrieval by generating the identifier of a relevant document with a sequence model.'),
 ('Docid', 'Document identifier: the token sequence the model generates for a document.'),
 ('Semantic ID', 'An identifier built from a quantized embedding, so similar items share prefixes.'),
 ('Atomic ID', 'One new output token per document.'),
 ('RQ-VAE', 'Residual-quantized variational auto-encoder; produces coarse-to-fine codeword tuples.'),
 ('Constrained decoding', 'Generation restricted to valid identifiers, usually with a prefix tree.'),
 ('FM-index', 'Compressed suffix-array index used to check that generated n-grams occur in the corpus.'),
 ('Query generation', 'Synthetic queries per document, used as indexing data.'),
 ('MRR@10', 'Mean reciprocal rank of the first relevant result within the top ten.'),
 ('Cold start', 'Items or documents with little or no interaction history.')])
lines('Reading list', [
 ('Foundations', a('GENRE', GENRE) + '. ' + a('DSI', DSI) + '. ' + a('NCI', NCI) + '. ' + a('SEAL', SEAL) + '. ' + a('Survey', SURVEY)),
 ('Scaling and ranking', a('Pradeep et al.', PRADEEP) + '. ' + a('RIPOR', RIPOR) + '. ' + a('PAG', PAG) + '. ' + a('Octen-WebGR', OCTEN)),
 ('Theory', a('GR as multi-vector', WU_MV) + '. ' + a('Constrained decoding', WU_CONSTRAINED) + '. ' + a('Embedding limits', WELLER) + '. ' + a('LIMIT and GR', BRACHER)),
 ('Recommendation', a('TIGER', TIGER) + '. ' + a('HSTU', HSTU) + '. ' + a('OneRec', ONEREC_TR) + '. ' + a('PLUM', PLUM))])
h.part = None
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 2.08, November 17, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written for this article from research papers and company engineering posts linked throughout. arXiv identifiers were checked against arXiv and figures against the papers' abstracts or result tables. Company figures are their own A/B claims, not independently replicated. No models were trained or run for this article.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('2.08', 'November 17, 2026', 'Generative retrieval: semantic identifiers, constrained decoding and the index in the weights', 'Generative retrieval from GENRE and the Differentiable Search Index to web-scale indexes and semantic-ID recommenders: identifiers, training to rank, constrained decoding, scaling, changing corpora, theory and limits, industry deployments, and LLMs, through November 2026',
 'Article 2.08 of bitfilter: a technical survey of generative retrieval, in which a model generates document identifiers instead of searching an index. DSI, NCI, SEAL, semantic IDs and RQ-VAE, LTRGR, RIPOR and PAG, constrained beam search, scaling to Octen-WebGR\'s 201 million pages, continual indexing, the equivalence with dense retrieval, LIMIT, TIGER, HSTU, OneRec and PLUM.',
 'GENERATIVE|RETRIEVAL', 'A prefix tree branching from left to right, with one bright path from the root to a single leaf.', body)
os.makedirs(f'{ROOT}/issues/2/articles/08', exist_ok=True)
open(f'{ROOT}/issues/2/articles/08/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
