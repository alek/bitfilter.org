# Assessment, glossary, reading list and colophon of article 3.01, run from gen37.py via exec().
h.part = None
essay('Assessment', 'ASSESSMENT', [
 "Causal inference in 2026 is more unified and more machine-learned than it was ten years ago, and in one sense unchanged. Identification still comes from design and assumptions, never from data alone, and the field's best tools of the period make that explicit: orthogonal scores that confine machine learning to prediction, group-time estimators that refuse forbidden comparisons, sensitivity analyses and honest parallel-trends bounds that quantify what an assumption is worth.",
 "AI has changed the field in three ways. Machine learning has become the standard estimator of nuisance functions. Models have become measuring instruments whose errors must be corrected, which prediction-powered inference does. And language models have become collaborators that know many causal facts, increasingly handle formal steps, and cannot supply identification. The interesting work of the next few years sits where these meet: agents that run analyses, pretrained estimators, and interpretability as experimental science on networks.",
 "The recurring lesson of the period is to distrust convenience. Two-way fixed effects, simulated benchmarks, predictions used as data and fluent model explanations were each convenient and each misleading in ways discovered only when someone asked what the procedure actually computed. Causal inference is the discipline of asking that question."])
shout('Closing', 'DO|NOT|ASSUME')
lines('Glossary', [
 ('Potential outcome', 'The outcome a unit would have under a given treatment; only one per unit is observed.'),
 ('do-operator', 'Notation for setting a variable by intervention, cutting it off from its usual causes.'),
 ('Identification', 'Whether a causal quantity is determined by the distribution of observed data under stated assumptions.'),
 ('Nuisance function', 'A quantity needed to estimate the target but not of interest itself, such as a propensity score.'),
 ('Neyman orthogonality', 'Insensitivity of an estimating equation to small errors in the nuisance functions.'),
 ('Cross-fitting', 'Fitting nuisance models on some folds and evaluating them on others, then rotating.'),
 ('CATE', 'Conditional average treatment effect: the average effect for units with given covariates.'),
 ('Parallel trends', 'The assumption that treated and control groups would have evolved alike without treatment.'),
 ('Synthetic control', 'A weighted combination of untreated units that matches a treated unit before treatment.'),
 ('Prediction-powered inference', 'Inference that combines many model predictions with a few true labels to correct their bias.'),
 ('Varsortability', 'How often marginal variance increases along the true causal order in a data set.'),
 ('Off-policy evaluation', 'Estimating how a new decision rule would perform from data logged under an old one.')])
lines('Reading list', [
 ('Foundations', a('Imbens on graphs and potential outcomes', IMBENS20) + '. ' + a('Pearl\'s hierarchy', PCH) + '. ' + a('Applied Causal Inference Powered by ML and AI', CAUSALML_BOOK)),
 ('Estimation', a('Double/debiased ML', DML) + '. ' + a('Automatic DML', AUTODML) + '. ' + a('Causal forests', CFOREST) + '. ' + a('DR-learner', DRLEARN) + '. ' + a('Making sense of sensitivity', CINELLI)),
 ('Panels and experiments', a('What\'s trending in DiD', ROTH_REVIEW) + '. ' + a('Synthetic DiD', SDID) + '. ' + a('Honest parallel trends', HONEST) + '. ' + a('Switchback experiments', SWITCHBACK) + '. ' + a('Surrogate index', SURROGATE)),
 ('AI and data', a('Prediction-powered inference', PPI) + '. ' + a('An econometric framework for LLMs', LLM_ECON) + '. ' + a('Causal inference in NLP', NLP_CAUSAL) + '. ' + a('Validating LLM simulations', HULLMAN)),
 ('Discovery and models', a('Beware of the simulated DAG', VARSORT) + '. ' + a('Toward causal representation learning', CRL) + '. ' + a('Do-PFN', DOPFN) + '. ' + a('Causal parrots', PARROTS) + '. ' + a('CLadder', CLADDER) + '. ' + a('Target trial emulation', TTE22))])
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 3.01, December 12, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written from the papers and books linked throughout; figures attributed to papers are their authors' own. The demonstrations (scripts/demo37.py) use simulated data with known effects, run in about a minute on a laptop, and illustrate mechanisms rather than test any published claim. Interventions inside neural networks are covered in article 2.06 and are only summarized here.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('3.01', 'December 12, 2026', 'Causal inference in the age of AI: debiased machine learning, staggered designs, prediction-powered inference and language models as causal reasoners',
 'Research from 2021 to 2026 on estimating causal effects with machine learning: double machine learning and Riesz representers, heterogeneous effects, the difference-in-differences revolution and synthetic control, experiments with interference, model predictions as data, causal discovery and its benchmarks, causal representation learning, pretrained causal estimators, and what language models and agents can and cannot do, with small demonstrations',
 'Article 3.01 of bitfilter: causal inference in the age of AI. Potential outcomes and structural causal models, double/debiased machine learning, automatic DML, causal forests and meta-learners, sensitivity analysis, staggered difference-in-differences, synthetic control, CUPED, switchback and marketplace experiments, prediction-powered inference, NOTEARS and varsortability, invariance, causal representation learning, Do-PFN, LLMs as causal reasoners, causal agents, off-policy evaluation and target trial emulation.',
 'DO|WHAT|IF', 'A small directed graph of nodes and arrows, with one node cut off from its parents by an intervention.', body)
os.makedirs(f'{ROOT}/issues/3/articles/01', exist_ok=True)
open(f'{ROOT}/issues/3/articles/01/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
