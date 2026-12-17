# Part 11 and colophon of article 2.05, run from gen29.py via exec().
opener(11, 'Open questions', 'OPEN|QUESTIONS', 'Twelve questions for dictionaries.')
lines('About features', [
 ('1. Units', 'Is there a set of features the model itself uses, or only useful decompositions?'),
 ('2. Size', 'Which dictionary size answers which question, and can one dictionary hold all levels?'),
 ('3. Shape', 'How should methods represent features that are circles, manifolds or subspaces?'),
 ('4. Dark matter', 'What is in the error that larger dictionaries do not remove?'),
 ('5. Controls', 'What should a random-network or random-feature baseline be for each claim?'),
 ('6. Scores', 'Can automated interpretability be made robust to shortcuts in its data?')])
lines('About use', [
 ('7. Discovery', 'How often does an unsupervised dictionary find something a probe would have missed?'),
 ('8. Steering', 'Can feature selection by output effect close the gap with supervised methods?'),
 ('9. Monitoring', 'Can feature-based monitors resist inputs designed to fool them?'),
 ('10. Diffing', 'Does comparing dictionaries across training reliably reveal what changed?'),
 ('11. Mechanism', 'Will parameter decomposition or weight sparsity scale to production models?'),
 ('12. Words', 'Can explanations in natural language be checked as rigorously as dictionaries?')])
essay('Assessment', 'ASSESSMENT', [
 "The 2023 paper made a precise claim: sparse autoencoders find features in language models that are more interpretable than neurons and than the directions other methods find. That claim has held up. Every lab and suite since has found readable features, at every scale tried.",
 "The larger hope that came with it, that dictionaries would reveal the model's own units and that reading them would be enough to understand and control it, has not held up. Features depend on dictionary size and seed, absorb and hedge, leave systematic error, and appear in untrained networks; on tasks with labels, simple supervised methods win.",
 "What remains is a mature, widely used instrument with a known range: a first look inside a model, a way to find what nobody thought to look for, the vocabulary for attribution graphs and model diffs. The research frontier has moved to transcoders, parameter decomposition and explanations in words, all of them built on what three years of sparse autoencoders taught the field about what a feature is and is not."])
shout('Closing', 'SPARSE|FEATURES')
lines('Glossary', [
 ('Feature', 'A direction in activation space that corresponds to a concept.'), ('Superposition', 'Storing more features than dimensions as nearly orthogonal directions.'),
 ('Polysemantic', 'A unit that responds to several unrelated concepts.'), ('SAE', 'Sparse autoencoder: encodes activations into many sparse latents and decodes them back.'),
 ('Latent', 'One unit of an SAE\'s hidden layer; a candidate feature.'), ('L0', 'The average number of active latents per token.'),
 ('FVU', 'Fraction of variance unexplained by the reconstruction.'), ('Loss recovered', 'Share of the model\'s performance kept when the reconstruction is spliced in.'),
 ('Transcoder', 'A sparse layer trained to imitate an MLP.'), ('Attribution graph', 'A per-prompt graph of features and their effects on the output.')])
lines('Reading list: methods', [
 ('Origins', a('Toy Models of Superposition', TOYS) + '. ' + a('Cunningham et al.', CUNNINGHAM) + '. ' + a('Towards Monosemanticity', TOWARD)),
 ('Scale', a('Scaling Monosemanticity', SCALING) + '. ' + a('Scaling and evaluating SAEs', '2406.04093') + '. ' + a('Gemma Scope', '2408.05147')),
 ('Architectures', a('Gated', '2404.16014') + '. ' + a('JumpReLU', '2407.14435') + '. ' + a('BatchTopK', '2412.06410') + '. ' + a('Matryoshka', '2503.17547')),
 ('Circuits', a('Sparse Feature Circuits', '2403.19647') + '. ' + a('Transcoders', '2406.11944') + '. ' + a('Circuit Tracing', CT) + '. ' + a('Biology', BIO))])
lines('Reading list: debate', [
 ('Evaluation', a('SAEBench', '2503.09532') + '. ' + a('Delphi', '2410.13928') + '. ' + a('Shortcuts', '2610.37676')),
 ('Pathologies', a('Absorption', '2409.14507') + '. ' + a('Dark matter', '2410.14670') + '. ' + a('Seeds', '2501.16615') + '. ' + a('Sanity checks', '2602.14111')),
 ('Usefulness', a('Sparse probing', '2502.16681') + '. ' + a('AxBench', '2501.17148') + '. ' + a('Negative results', GDM_NEG) + '. ' + a('Discover unknowns', '2506.23845')),
 ('Next', a('Hidden objectives', '2503.10965') + '. ' + a('Persona features', '2506.19823') + '. ' + a('Parameter decomposition', VPD) + '. ' + a('Critical survey', '2610.20139'))])
h.part = None
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 2.05, November 12, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written for this article from the papers, lab publications and company pages linked throughout. Papers were checked against arXiv and Crossref; other pages were fetched directly. Results from labs and companies are reported as their claims.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('2.05', 'November 12, 2026', 'Sparse autoencoders for language-model interpretability', 'Sparse autoencoders from the 2023 paper that introduced them to language models to November 2026: superposition, scaling to frontier models, architectures, transcoders and attribution graphs, evaluation, pathologies, the debate over usefulness, audits and what comes after dictionaries',
 'Article 2.05 of bitfilter: sparse autoencoders for language-model interpretability since Cunningham et al. (2023), from Scaling Monosemanticity, TopK and Gemma Scope to transcoders, attribution graphs, absorption, seed dependence, AxBench, DeepMind\'s negative results, audits and parameter decomposition.',
 'SPARSE|AUTO|ENCODERS', 'A dense column of gray bars on the left opening into a wide row of latents, almost all dark, with a few tall bright ones.', body)
os.makedirs(f'{ROOT}/issues/2/articles/05', exist_ok=True)
open(f'{ROOT}/issues/2/articles/05/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
