# Part 9 (assessment), glossary, reading list and colophon of article 4.02, run from gen50.py via exec().
opener(9, 'Assessment', 'STATE', 'What is established, what is argued, what is missing.')
table('Settled and open', ['Question', 'State', 'Main sources'], [
 ['Do prompts reveal collective demand the way search queries did?', 'Yes; provider studies show stable, interpretable patterns', a('Clio', CLIO) + ', ' + a('NBER', NBER_CHATGPT) + ', ' + a('Copilot', COPILOT_TIME)],
 ['Can usage insights be released with formal privacy?', 'Yes for common topics; the tail is lost', a('Urania', URANIA) + ', ' + a('Apple', APPLE_DP)],
 ['Are heuristic pipelines safe?', 'No, against an adversary who can inject data', a('CLIOPATRA', CLIOPATRA)],
 ['Does a prefix cache index topics?', 'No; it indexes applications and templates', a('KVCache in the Wild', KVWILD) + ', part 3'],
 ['Do cached fragments leak?', 'Yes: tokens at early layers, task and topic at all layers', a('KV-cache security', BF_KVSEC) + ', part 4'],
 ['Does model knowledge track popularity?', 'Yes, strongly, for long-tail facts', a('PopQA', POPQA) + ', ' + a('Kandpal et al.', KANDPAL)],
 ['Can confidence be read cheaply from hidden states?', 'Largely; probes generalize imperfectly', a('SEPs', SEP_PROBES) + ', ' + a('Orgad et al.', ORGAD)],
 ['Can demand and competence be joined into gap maps?', 'Prototypes only', a('LaMer', LAMER)],
 ['Can AI demand nowcast or give early warning?', 'Plausible, unvalidated', 'Part 6'],
 ['Does GEO work?', 'Contested; what the model already believes dominates', a('GEO', GEO) + ', ' + a('AI citations', AICITE)],
 ['Can ads stay out of answers, verifiably?', 'Stated by providers; not externally audited', a('OpenAI', OPENAI_ADS) + ', ' + a('LLM-Auction', LLMAUCTION)]])
essay('A research agenda', 'AGENDA', [
 "Five problems stand between today's usage reports and a mature epistemic analytics. The first is the unit of count. Trends counts entities; Clio counts clusters; caches count prefixes; SAEs count features. None is stable across model versions and providers, and series break at every release. A shared, versioned concept vocabulary, perhaps anchored in Wikidata as Trends is anchored in the Knowledge Graph, would make indexes comparable.",
 "The second is user-level contribution bounding in the serving path. Part 3 showed that request-level thresholds and request-level differential privacy publish individual sessions; caches have no notion of user. Building per-user accounting into serving systems, without storing identities next to caches, is an engineering problem with a privacy payoff. The third is validated supply signals: probes of confidence that hold across domains, and corpus counts for closed models, without which a gap map measures the probe, not the model.",
 "The fourth is ground truth for early warning: a retrospective study, like the nowcasting literature, testing whether AI demand anticipated measurable events, with the Flu Trends failure as the control. The fifth is auditing the commercial layer: methods by which outsiders can check that ads do not shape answers and that recommendation shares are not bought, given only black-box access. Each of these has a NeurIPS-sized paper in it, and the first three have been only partly attempted."])
essay('Assessment', 'ASSESSMENT', [
 "The idea in this article's title has moved from speculation to practice in two years. Providers now read their own traffic with models, publish usage studies and economic indexes, and target ads by conversation topic; Google and Apple have shown that such reading can carry formal privacy guarantees; and the knowledge side, what models know, how confident they are and where they learned it, is measurable with tools that run in the same forward pass. A Trends for AI exists inside each provider. What does not exist is a public one, or a public index of what models do not know.",
 "The KV cache, which motivated the question, turned out to be a narrower instrument than hoped and a sharper risk than expected. Its statistics are an excellent index of applications and templates and of which retrieved documents are reused, and a poor index of topics; and its contents leak task and topic even when compressed and noised. The cache belongs inside the operator's boundary, as a source of aggregates computed under privacy, never as a dataset.",
 "The most valuable signal is the one only an assistant can compute: demand for knowledge set against the model's competence in it. It points to where human questions outrun machine knowledge, which is where publishers should write, researchers should look and users should be warned. It also points to where advertisers will bid and optimizers will push. Which of those uses dominates is being decided now, mostly in providers' terms of service, and research on private release, user-level accounting and external audit is what will keep it from being decided by default."])
shout('Closing', 'ASKED|AND|KNOWN')
lines('Glossary', [
 ('KV cache', 'The keys and values a transformer computes for each token at each layer, kept to avoid recomputation.'),
 ('Prefix caching', 'Reusing the KV cache of a shared beginning of a prompt across requests.'),
 ('Chained block hash', 'A cache block identifier that depends on the block and every block before it.'),
 ('Position-independent caching', 'Reusing a chunk\'s cache wherever it appears in a prompt, with partial recomputation.'),
 ('Nowcasting', 'Estimating the present state of a variable before official statistics are released.'),
 ('k-anonymity', 'Each released record is indistinguishable from at least k−1 others.'),
 ('Differential privacy', 'A release whose output distribution changes by at most a factor e^ε when one person is added or removed.'),
 ('Partition selection', 'Releasing only the keys whose noisy counts clear a threshold, so rare keys are never revealed.'),
 ('Facet', 'In Clio, an attribute extracted from a conversation by a model, such as topic or language.'),
 ('Semantic entropy', 'Uncertainty over the meanings of sampled answers, not their wordings.'),
 ('SAE feature', 'A direction in a model\'s activations found by a sparse autoencoder, often interpretable as a concept.'),
 ('Knowledge gap', 'Demand for a concept weighted by the model\'s probability of failing on it.'),
 ('GEO', 'Generative engine optimization: writing content so that AI answers cite it.'),
 ('Agentic Commerce Protocol', 'An open specification from OpenAI and Stripe for purchases initiated by AI agents.'),
 ('Purpose limitation', 'The GDPR principle that data collected for one purpose may not be reused for incompatible ones.')])
lines('Reading list', [
 ('Query logs', a('Trends FAQ', TRENDS_FAQ) + '. ' + a('Choi and Varian', CHOI_VARIAN) + '. ' + a('Lazer et al.', LAZER14) + '. ' + a('Narayanan and Shmatikov', NARAYANAN) + '. ' + a('Korolova et al.', KOROLOVA)),
 ('Usage studies', a('Clio', CLIO) + '. ' + a('Economic Index', AEI) + '. ' + a('How People Use ChatGPT', NBER_CHATGPT) + '. ' + a('Copilot usage', COPILOT_TIME) + '. ' + a('TnT-LLM', TNT) + '. ' + a('WildChat', WILDCHAT)),
 ('Private insights', a('Urania', URANIA) + '. ' + a('Apple', APPLE_DP) + '. ' + a('CLIOPATRA', CLIOPATRA) + '. ' + a('Trust No Bot', TRUSTNOBOT) + '. ' + a('Aug-PE', AUGPE)),
 ('Caches', a('KVCache in the Wild', KVWILD) + '. ' + a('Mooncake', MOONCAKE) + '. ' + a('CacheBlend', CACHEBLEND) + '. ' + a('KVzip', KVZIP) + '. ' + a('Lookback Lens', LOOKBACK) + '. ' + a('KBLaM', KBLAM)),
 ('Fragments', a('Auditing prompt caching', AUDIT) + '. ' + a('vec2text', VEC2TEXT) + '. ' + a('vec2vec', VEC2VEC) + '. ' + a('Language model inversion', LMINV) + '. ' + a('KV-cache security', BF_KVSEC)),
 ('Model knowledge', a('LAMA', LAMA) + '. ' + a('Dissecting recall', GEVA23) + '. ' + a('PopQA', POPQA) + '. ' + a('Long-tail knowledge', KANDPAL) + '. ' + a('Semantic entropy probes', SEP_PROBES) + '. ' + a('OLMoTrace', OLMOTRACE)),
 ('Concepts', a('Scaling Monosemanticity', MONOSEM) + '. ' + a('Gemma Scope', GEMMASCOPE) + '. ' + a('HypotheSAEs', HYPOTHESAES) + '. ' + a('SAE data analysis', SAEEMB)),
 ('Markets', a('Ad auctions via RAG', HAJI) + '. ' + a('LLM-Auction', LLMAUCTION) + '. ' + a('GEO', GEO) + '. ' + a('What drives AI citations', AICITE) + '. ' + a('What is your AI agent buying', ACES) + '. ' + a('Testing ads in ChatGPT', OPENAI_ADS))])
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 4.02, December 15, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written from the papers, documentation and announcements linked throughout; arXiv identifiers were checked against the arXiv API and DOIs against Crossref. Descriptions of proprietary systems (usage studies, advertising, caching) are the companies' own. Security research is summarized at survey level, without attack code. The demonstrations (scripts/demo50.py) use the public Mooncake FAST'25 traces, Databricks Dolly with Qwen2.5-0.5B, PopQA with Qwen2.5-1.5B-Instruct, and OpenAlex counts; each runs in minutes on a laptop. Two disclosures: the tool-and-agent trace file contains requests matching the conversation trace, which we excluded; and the Wikimedia pageview API rate-limited our client, so current pageviews cover only 20 of 120 subjects.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('4.02', 'December 15, 2026', TITLE, SUBTITLE,
 'Article 4.02 of bitfilter: epistemic analytics, the analysis of knowledge derived from the work of AI systems. Google Trends and query-log privacy, Clio, the Anthropic Economic Index, How People Use ChatGPT, Copilot usage, TnT-LLM, WildChat, Urania and differential privacy, KV caches and prefix caching as a popularity index, Mooncake traces, CacheBlend, KVzip, prompt and embedding inversion, PopQA and long-tail knowledge, semantic entropy probes, sparse autoencoders, knowledge-gap maps, retrieval indexes, ads in ChatGPT and AI Overviews, LLM ad auctions, generative engine optimization, agentic commerce, GDPR purpose limitation.',
 'ASKED|AND KNOWN', 'A dense field of faint points, a few bright clusters, and a dark band where questions outrun answers.', body)
os.makedirs(f'{ROOT}/issues/4/articles/02', exist_ok=True)
open(f'{ROOT}/issues/4/articles/02/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
