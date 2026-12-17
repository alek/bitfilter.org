# Note and parts 1 to 3 of article 2.08, run from gen32.py via exec().

essay('A note before we start', 'A NOTE', [
 "Every search engine since the 1960s has kept its index outside the model that ranks. A sparse system stores an inverted list for each word; a dense system stores a vector for each document and looks for the nearest ones. Generative retrieval removes that store. One sequence-to-sequence model reads the query and writes out the identifier of the document it wants, token by token, so the index lives in the model's weights.",
 "The idea appeared in 2020 and 2022 as GENRE and the Differentiable Search Index. For two years it worked well on collections of a hundred thousand documents and poorly on millions. Since 2024 the field has fixed much of that: ranking losses, relevance-based identifiers and planning during decoding brought it level with dense retrieval on MS MARCO. Recommender systems at YouTube, Kuaishou, Meta and Spotify adopted its machinery as semantic IDs. In October 2026 " + a('Octen-WebGR', OCTEN) + " indexed 201 million web pages in a 4-billion-parameter model.",
 "This article surveys how generative retrieval works and what is known about it: identifiers, training, constrained decoding, scale, changing corpora, theory and its limits, recommendation, language models and retrieval-augmented generation, and the open problems. It is about where the method is strong and where it is not, which by late 2026 is fairly well mapped."],
 "Papers checked against arXiv; numbers are the authors' own and come from abstracts or paper tables, as noted. Company figures are their claims. No models were trained for this article. Current to November 17, 2026.")

# Part 1
opener(1, 'The idea', 'INDEX IN|WEIGHTS', 'Retrieval as writing a document\'s name.')
lines('Since 2020', [
 ('Oct 2020', 'GENRE retrieves Wikipedia entities by generating their titles under a prefix tree.'),
 ('Feb 2022', 'The Differentiable Search Index: one T5 model maps queries straight to document IDs.'),
 ('Apr 2022', 'SEAL uses any n-gram of a passage as its identifier, checked with an FM-index.'),
 ('Jun 2022', 'NCI and DSI-QG: synthetic queries become the main training signal.'),
 ('May 2023', 'TIGER brings semantic IDs to recommendation; Pradeep et al. scale GR to 8.8M passages, with poor results.'),
 ('Nov 2023', 'RIPOR: relevance-based IDs and prefix-level ranking reach dense-retrieval quality on MS MARCO.'),
 ('2024', 'GR shown to be a form of multi-vector dense retrieval; PAG plans ahead while decoding.'),
 ('2025', 'Scaling laws, theory of constrained decoding, OneRec and PLUM ship semantic-ID recommenders.'),
 ('Oct 2026', 'Octen-WebGR: 201 million web pages in a 4B model on one GPU.')])
essay('Three ways to retrieve', 'SPARSE|DENSE|GENERATIVE', [
 "A sparse retriever such as BM25 scores a document by the query words it contains, weighted by how rare they are. Its index is an inverted file: for each word, the documents that contain it. It is exact, cheap and hard to beat on rare names and codes, but it knows nothing about meaning.",
 "A dense retriever encodes the query and every document as vectors with a trained network and returns the documents whose vectors have the largest inner product with the query's. Its index is a matrix of document vectors plus an approximate nearest-neighbor structure. It understands paraphrase, but compresses every document into one vector of fixed size, and its index grows linearly with the corpus.",
 "A generative retriever has no external index at all. A sequence-to-sequence model is trained to output, for a query, the identifier of a relevant document, a short string of tokens. At query time it decodes with beam search, constrained so that only identifiers that exist can be produced. The beams, in order of their probability, are the ranking."])
image('Two pipelines', 'pipelines', 480, 'Schematic. Top: a query (dot) passes through an encoder (small box) and its vector is compared with a large cloud of stored document vectors; a ring marks the nearest few. Bottom: the same query enters a single larger model (box) that emits a short row of identifier tokens, the last one dimmer; there is no separate store.', 'floyd')
math('Retrieval as generation', [
 ('Identifier', 'c(d) = (c_1, c_2, \\dots, c_L), \\qquad c_t \\in \\mathcal{V}'),
 ('Score', 's(q, d) = \\log p_\\theta\\big(c(d) \\mid q\\big) = \\sum_{t=1}^{L} \\log p_\\theta\\big(c_t \\mid c_{<t},\\, q\\big)'),
 ('Constraint', 'c_t \\in \\mathcal{A}(c_{<t}) = \\{\\, v : (c_{<t}, v) \\text{ is a prefix of some } c(d),\\ d \\in \\mathcal{D} \\,\\}'),
 ('Ranking', '\\text{top-}k\\ \\text{beams of } \\max_{d \\in \\mathcal{D}} s(q, d)'),
 ('Dense, for contrast', 's(q, d) = \\big\\langle E_Q(q),\\, E_D(d) \\big\\rangle, \\qquad \\text{index} = \\{E_D(d)\\}_{d \\in \\mathcal{D}}')],
 'Notation used through the article. ' + tex(r'\mathcal{D}') + ' is the corpus, ' + tex(r'\mathcal{V}') + ' the vocabulary of identifier tokens and ' + tex('L') + ' the identifier length. The constraint set ' + tex(r'\mathcal{A}') + ' is read from a prefix tree of all valid identifiers; the corpus enters the model only through training and this tree.')
essay('Why anyone wanted it', 'WHY', [
 "The pitch in 2022 was end-to-end optimization. A dense retriever trains its encoder to make good vectors, then hands them to a separate nearest-neighbor index that was never trained on relevance. A generative retriever has one set of parameters, trained on one objective, and nothing outside it to tune. " + a('Tay et al.', DSI) + " called it a differentiable search index.",
 "The second argument is memory. Octen-WebGR reports serving 201 million pages from a model that fits in 10 GB of GPU memory, against 412 GB for exact dense retrieval over the same pages. The identifier table still has to be stored, but it is a few bytes per document rather than a vector of hundreds of floats.",
 "The third, which arrived later, is fit with language models. A retriever that writes identifiers can be the same network that writes the answer, and its identifiers can be ordinary tokens in a recommender's vocabulary. That, more than search, is where the ideas have shipped."])
table('Three families compared', ['', 'Sparse (BM25)', 'Dense', 'Generative'], [
 ['Index', 'Inverted file', 'Vectors plus ANN structure', 'Model weights plus ID table'],
 ['Grows with corpus', 'Postings', 'One vector per document', 'Table rows; model size sublinear in some reports'],
 ['Adding a document', 'Append postings', 'Encode and insert', 'Retrain or special methods (Part 7)'],
 ['Strength', 'Exact terms, rare names', 'Paraphrase, semantics', 'Popular items, compact serving'],
 ['Weakness', 'No semantics', 'Fixed-size bottleneck', 'Unseen documents, ambiguity'],
 ['Query cost', 'Postings traversal', 'Encode plus ANN search', 'Beam search, L decoder steps']],
 'A summary of the evidence surveyed below, not a benchmark. Hybrids of all three are common in practice.')

# Part 2
opener(2, 'Foundations', 'FOUNDA|TIONS', 'GENRE, DSI, NCI and SEAL, 2020 to 2023.')
essay('GENRE', 'GENRE', [
 a('De Cao et al.', GENRE) + " at Facebook AI framed entity linking and retrieval in 2020 as generation: given a mention in context, a BART model writes the title of the Wikipedia page it refers to. Titles are unique and meaningful, so the model can use what it learned in pretraining about the words in them.",
 "To stop the model from inventing titles, decoding is constrained by a prefix tree of all valid titles: at each step only tokens that continue some real title are allowed. That device, constrained beam search over a trie of identifiers, is used by almost every system since.",
 "The paper reported state-of-the-art or competitive results on more than 20 datasets with a fraction of the memory of the dense systems it was compared with, and noted that new entities could be added by adding their names to the tree. Entities were a forgiving first case: they have short, unique, descriptive names. Documents mostly do not."])
essay('The Differentiable Search Index', 'DSI', [
 a('Tay et al.', DSI) + " at Google proposed in February 2022 that a single T5 model could replace the whole retrieval pipeline. It is trained on two tasks at once: indexing, in which the input is the start of a document and the target is its identifier, and retrieval, in which the input is a query and the target is the identifier of a relevant document.",
 "The paper compared identifier types. Atomic identifiers give each document its own new output token, which turns retrieval into a softmax over the corpus. Naive string identifiers write an arbitrary integer as tokens. Semantically structured identifiers come from hierarchical k-means over document embeddings, so documents that share a prefix are similar (Part 3).",
 "On Natural Questions subsets of up to 320,000 documents, DSI with the right choices outperformed a dual-encoder baseline and BM25 zero-shot. The headline was the concept: retrieval as a function the model computes rather than a lookup it performs."])
essay('Queries as the index', 'NCI|DSI-QG', [
 "DSI's indexing task has a mismatch: training inputs are document text, test inputs are short queries. Two papers in June 2022 fixed it the same way. " + a('DSI-QG', DSIQG) + " (Zhuang et al.) represents each document by queries generated from it with a docT5query-style model, and trains only on those; it significantly outperformed the original DSI.",
 a('The Neural Corpus Indexer', NCI) + " (Wang et al., NeurIPS 2022) also generated queries, and added a decoder whose weights depend on the prefix so far, since the same token means different things at different positions of a hierarchical identifier. It reported relative gains of 21.4% in Recall@1 on NQ320k over the best baseline.",
 "Synthetic queries remain the most important ingredient in the field. When " + a('Pradeep et al.', PRADEEP) + " scaled generative retrieval up in 2023, they found that synthetic queries mattered more than any architectural change."])
essay('Substrings as identifiers', 'SEAL', [
 a('SEAL', SEAL) + " (Bevilacqua et al., 2022) took a different route: any n-gram that occurs in a passage can serve as its identifier. The model generates distinctive n-grams for a query, an FM-index, a compressed suffix array over the whole corpus, constrains the generation to n-grams that exist and maps them back to the passages that contain them.",
 "No identifiers have to be assigned or learned, and new passages are indexed by rebuilding the FM-index rather than retraining. Scores from several generated n-grams are combined to rank passages, so SEAL is closer to a learned sparse retriever than to DSI. It reported gains of at least ten points over established retrievers on passage-level KILT.",
 a('MINDER', MINDER) + " (Li et al., ACL 2023) extended the idea to several views of each passage, titles, substrings and synthetic queries, and " + a('LTRGR', LTRGR) + " added a ranking loss on top. The n-gram family is the most robust to new documents (Part 7), and the most affected by identifier ambiguity (Part 8)."])
essay('The 2023 crop', 'ULTRON|TOME|GLEN', [
 a('Ultron', ULTRON) + " (Zhou et al.) used URLs, titles and product-quantization codes as identifiers with a three-stage training process. " + a('TOME', TOME) + " (Ren et al., ACL 2023) generated tokenized URLs in two stages, passage then URL. " + a('CorpusBrain', CORPUSBRAIN) + " pretrained a generative retriever for the KILT knowledge tasks.",
 a('GLEN', GLEN) + " (Lee et al., EMNLP 2023) learned lexical identifiers dynamically during training and resolved collisions at inference, reporting state-of-the-art or competitive results on NQ320k, MS MARCO and BEIR. " + a('GenRet', GENRET) + " (Sun et al.) learned identifiers by discrete auto-encoding (Part 3).",
 "By the end of 2023 there were dozens of systems, nearly all evaluated on NQ320k, MS MARCO subsets of 100,000 passages or KILT, on which they did well. The question critics asked was what happened at the size of a real index."])
table('Early results, as reported', ['System', 'Year', 'Identifier', 'Reported result'], [
 ['GENRE', '2020', 'Entity title', 'SOTA or competitive on 20+ entity datasets'],
 ['DSI', '2022', 'Atomic, string, clustered', 'Beats dual encoder on NQ subsets; beats BM25 zero-shot'],
 ['NCI', '2022', 'Hierarchical k-means', '+21.4% relative Recall@1 on NQ320k'],
 ['SEAL', '2022', 'Any n-gram (FM-index)', '+10 points or more on passage-level KILT'],
 ['DSI-QG', '2022', 'Clustered, synthetic queries', 'Significantly above DSI, mono- and cross-lingual'],
 ['GENRET', '2023', 'Learned by auto-encoding', 'New state of the art on NQ320k'],
 ['Pradeep et al.', '2023', 'Naive, atomic', '26.7 MRR@10 on 8.8M MS MARCO passages']],
 'From abstracts and paper text. Pradeep et al. is the scaling study discussed in Part 6; the same setup scored 82.4 MRR@10 on a 100,000-passage subset.')

# Part 3
opener(3, 'Identifiers', 'IDENTI|FIERS', 'What the model writes, and why it matters.')
essay('What makes a good identifier', 'DOCIDS', [
 "An identifier must be unique, short, and learnable: the model has to be able to predict it from a query. Learnability is the hard part. A random integer gives the model nothing to go on; it must memorize the association between each document and its arbitrary name. A title gives it the words of the title, which may or may not be the words of the queries.",
 "Structured identifiers share prefixes between similar documents, so early decoding steps make coarse decisions, the topic, and later ones fine decisions, the document. Beam search then behaves like a search down a tree whose branches are semantically meaningful, and a mistake at the first step costs a whole branch.",
 "Four families emerged: atomic or numeric identifiers; semantic identifiers from clustering or quantizing document embeddings; text identifiers such as titles, URLs, n-grams or keywords; and identifiers learned jointly with the retriever. Each trades memorization against generalization to new documents differently."])
image('Hierarchical k-means', 'kmeans', 480, 'Schematic. Points grouped into three large circles (first-level clusters), each split into three smaller circles (second-level clusters). One point is highlighted together with the large and small circles that contain it; its identifier is the sequence of cluster indices on the way down.', 'floyd')
math('Building semantic identifiers', [
 ('Embed', 'e_d = E(d) \\in \\mathbb{R}^{m}'),
 ('Cluster', 'c_1(d) = \\arg\\min_{k \\le K} \\lVert e_d - \\mu_k \\rVert, \\quad \\text{then recurse within each cluster}'),
 ('Stop', '|\\text{cluster}| \\le C \\ \\Rightarrow\\ \\text{last token} = \\text{position in cluster}'),
 ('Residual', 'r_0 = e_d, \\qquad c_\\ell = \\arg\\min_{k} \\lVert r_{\\ell-1} - C_\\ell[k] \\rVert, \\qquad r_\\ell = r_{\\ell-1} - C_\\ell[c_\\ell]'),
 ('Reconstruct', '\\hat e_d = \\sum_{\\ell=1}^{L} C_\\ell[c_\\ell]'),
 ('RQ-VAE loss', '\\lVert x - D(\\hat e) \\rVert^2 + \\sum_{\\ell} \\big\\lVert \\mathrm{sg}[r_{\\ell-1}] - C_\\ell[c_\\ell] \\big\\rVert^2 + \\beta \\big\\lVert r_{\\ell-1} - \\mathrm{sg}[C_\\ell[c_\\ell]] \\big\\rVert^2')],
 'Hierarchical k-means (DSI, NCI) and residual quantization (TIGER and most recommenders since) both give identifiers whose prefixes are coarse and suffixes fine. ' + tex(r'\mathrm{sg}') + ' is stop-gradient; ' + tex('D') + ' is the decoder of the auto-encoder. Product quantization instead splits ' + tex('e_d') + ' into sub-vectors and quantizes each independently, so its tokens are not ordered from coarse to fine.')
image('Residual quantization', 'rq', 480, 'Schematic. An arrow from the origin toward a target ring, followed by successively shorter arrows, each starting where the last ended and correcting the remaining error, until the last one lands near the target. A dashed line marks the direct path.', 'threshold')
essay('Learned identifiers', 'LEARNED', [
 "Clustering a fixed embedding decides the identifiers before the retriever ever sees a query. Several papers learned them instead. " + a('GenRet', GENRET) + " trains a discrete auto-encoder in which a document is compressed to a short code from which it must be reconstructed, and reported a new state of the art on NQ320k, with notable gains on documents unseen in training.",
 a('LMIndexer', LMINDEXER) + " (Jin et al., 2023) trains a language model to produce semantic IDs self-supervised and evaluated them on recommendation, product search and document retrieval. " + a('TSGen', TSGEN) + " uses an unordered set of terms as the identifier and decodes it so that the order does not matter, so a relevant document is not lost to one wrong early choice.",
 a('Summarization-based identifiers', ACID) + " (Li et al., 2023) generate keyphrases with a language model; they reported relative gains of 15.6% in Recall@10 over cluster-integer identifiers on a 100,000-passage MS MARCO subset. The common thread is to make identifiers out of words a query might use."])
essay('Collisions and the hourglass', 'HOURGLASS', [
 "Quantized identifiers have failure modes of their own. Two documents can receive the same code, a collision, and need an extra disambiguating token. Codebooks can collapse, with most entries unused. And as " + a('Kuai et al.', HOURGLASS) + " showed in 2024, the middle levels of residual-quantized identifiers tend to concentrate on a few tokens, an hourglass shape that they attribute to sparse, long-tailed data.",
 "These are mostly fixable with engineering: rebalancing, larger or uniform codebooks, constrained clustering. They matter more in recommendation than in document search because item catalogs are larger, more skewed and change faster.",
 "The deeper question is whether semantic structure helps at all once the model is large enough to memorize. The 2026 answers, on the next page, are mixed."])
essay('What identifiers buy, 2026', 'RANDOM|IDS', [
 a('Randrianarivo et al.', DISENTANGLE) + " (October 2026) trained autoregressive and diffusion retrievers with residual-quantized, product-quantized and random identifiers, holding length and training budget fixed. On NQ320k, every paradigm largely memorized which identifier answers which query: random identifiers kept 83 to 90% of the Hit@1 of residual-quantized ones. Autoregressive models still led diffusion in Hit@1, and the lead came from the model, not from beam search.",
 "So on in-distribution queries, structure matters less than the folklore says. It matters for new documents. " + a('Bit-factorized identifiers', BITFACT) + " (Lin et al., October 2026) compute an identifier from a document rather than memorizing it, and report Hit@10 on unseen documents more than 20 points higher than earlier numeric identifiers, with up to seven times lower latency.",
 a('Nian et al.', EVOLVE) + " searched over programs that build semantic identifiers with an evolutionary loop driven by a language model, raising NQ320k Recall@1 from 55.8 to 59.3%. That a search over identifier recipes still finds gains suggests the design space is not exhausted."])
table('Identifier families', ['Family', 'Examples', 'Good at', 'Weak at'], [
 ['Atomic', 'DSI atomic, Tied-Atomic', 'Memorized documents; equivalent to dense', 'New documents; output layer grows with corpus'],
 ['Numeric string', 'DSI naive', 'Simplicity', 'Learnability; new documents'],
 ['Hierarchical cluster', 'DSI, NCI, RIPOR', 'Coarse-to-fine search', 'Errors in early tokens'],
 ['Residual-quantized', 'TIGER, Octen-WebGR', 'Compact; shared prefixes', 'Collisions, hourglass'],
 ['Text', 'GENRE titles, TOME URLs, SEAL n-grams', 'Generalization, new documents', 'Ambiguity, length'],
 ['Learned', 'GenRet, LMIndexer, TSGen', 'Fit to retrieval task', 'Training complexity']],
 'Generalizations from the papers cited in Parts 3, 7 and 8.')
