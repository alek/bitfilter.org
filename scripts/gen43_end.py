# Assessment, glossary, reading list and colophon of article 3.07, run from gen43.py via exec().
h.part = None
essay('Assessment', 'ASSESSMENT', [
 "We can now prove a good deal about idealized transformers. One forward pass is a constant-depth parallel computation, AC⁰ with constant precision and TC⁰ with logarithmic precision, and so it cannot solve inherently serial problems unless widely believed separations fail. Chain of thought, looping and padding each buy a precisely characterized amount of extra power, up to P. Single layers cannot pass enough information for some tasks, whatever the training. The output layer has a rank limit, models calibrated on arbitrary facts must invent some, and generation can be valid or broad but not, in general, both.",
 "What we cannot prove is mostly about learning and behavior. Expressivity results say what weights could compute, not what training finds. The best current tools (sensitivity, RASP-L, results about parity) explain specific failures but give no general theory. Scaling laws are fitted, not derived, and extrapolating them is riskier than it looks. No theory predicts when an ability appears. Guarantees about behavior on new inputs are either vacuous or apply to compressed stand-ins. Several impossibility results (backdoors, watermarks, alignment within the BEB framework, circuit discovery) say that some of the guarantees we would most like cannot exist in general.",
 "The frontier is moving from expressivity to learnability and from worst case to statistics: which functions gradient descent finds, how long chains of thought must be, how validity and breadth trade off quantitatively, and what models learn from models. For practitioners, the most useful habit the theory teaches is to ask of any claim which knobs it fixes. Precision, attention, depth, decoding and uniformity decide whether 'transformers can' or 'transformers cannot' is true."])
shout('Closing', 'WHICH|TRANSFORMER?')
lines('Glossary', [
 ('AC⁰, TC⁰, NC¹', 'Classes of problems solvable by constant-depth (AC⁰, TC⁰) or log-depth (NC¹) circuits; TC⁰ adds majority gates.'),
 ('Uniform', 'A circuit family where one simple algorithm builds the circuit for each input length, as one model\'s weights serve every length.'),
 ('Log precision', 'O(log n) bits per number, enough to address positions and count.'),
 ('Hard attention', 'Attention that selects one position (unique) or averages the tied maxima (averaging), instead of a softmax.'),
 ('Chain of thought', 'Intermediate tokens a model writes and reads back before its answer.'),
 ('Padding, looping', 'Extra blank tokens (parallel workspace) and reuse of layers (extra depth).'),
 ('Sensitivity', 'How many input positions, when changed, change a function\'s output.'),
 ('RASP, C-RASP', 'Programming languages whose primitives correspond to transformer layers.'),
 ('Softmax bottleneck', 'The rank limit d + 1 on a model\'s matrix of log-probabilities.'),
 ('Generation in the limit', 'Eventually producing only new, valid strings of an unknown language from its examples.'),
 ('Monofact rate', 'Fraction of training facts seen exactly once; a Good–Turing estimate of unseen mass.'),
 ('Model collapse', 'Degradation when models are trained on their predecessors\' outputs.')])
lines('Reading list', [
 ('Surveys and maps', a('What formal languages can transformers express?', SURVEY) + '. ' + a('The parallelism tradeoff', PARALLEL) + '. ' + a('Hahn 2020', HAHN)),
 ('Chain of thought', a('Merrill and Sabharwal', COT_MS) + '. ' + a('Li et al.', COT_LI) + '. ' + a('Lower bounds', COT_LB) + '. ' + a('Padding', PADDING) + '. ' + a('Log depth', LOGDEPTH)),
 ('Communication', a('Sanford, Hsu, Telgarsky', SHT23) + '. ' + a('Softmax bottleneck', SOFTMAXB) + '. ' + a('Logits leak', LOGITLEAK)),
 ('Learning', a('Garg et al.', GARG) + '. ' + a('von Oswald et al.', VONOSWALD) + '. ' + a('RASP-L', RASPL) + '. ' + a('Sensitive functions', SENSHARD) + '. ' + a('Pitfalls of next-token prediction', PITFALLS)),
 ('Generation and hallucination', a('Kleinberg and Mullainathan', KM24) + '. ' + a('Kalavasis et al.', KMV) + '. ' + a('Kalai and Vempala', KV24) + '. ' + a('Why language models hallucinate', WHYHALL)),
 ('Scaling and data', a('Kaplan et al.', KAPLAN) + '. ' + a('Chinchilla replication', REPLICATION) + '. ' + a('Explaining scaling laws', BAHRI) + '. ' + a('Model collapse', SHUMAILOV) + '. ' + a('Accumulation', ACCUM)),
 ('Limits of guarantees', a('Non-vacuous LLM bounds', NONVAC) + '. ' + a('Undetectable backdoors', BACKDOOR) + '. ' + a('Watermarks in the sand', WATERMARK) + '. ' + a('Circuit discovery complexity', CIRCUITCX))])
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 3.07, December 12, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written from the papers linked throughout; every arXiv identifier was checked against its abstract page and the DOI against Crossref. Statements of theorems are paraphrased, with their main assumptions, from the papers' abstracts and main results; readers who need exact conditions should consult the papers. The demonstrations (scripts/demo43.py) are numpy toys that run in under a minute and illustrate ideas rather than test claims about real models.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('3.07', 'December 12, 2026', 'Theoretical limits of large language models: expressivity, chain of thought, generation, hallucination and scaling',
 'What can be proved about large language models and under which assumptions: circuit-complexity bounds for transformers, formal languages and sensitivity, chain of thought, depth, looping and padding, communication and softmax bottlenecks, in-context learning and length generalization, generation in the limit, calibrated hallucination, scaling laws, model collapse, and impossibility results for alignment, watermarking, backdoors and interpretability, with small demonstrations',
 'Article 3.07 of bitfilter: a survey of theoretical limits of large language models. Transformers in AC0 and TC0, Hahn\'s sensitivity bound, hard attention and star-free languages, RASP and C-RASP, chain of thought and P, lower bounds on chain length, log-depth, looped and padded transformers, communication complexity, the softmax bottleneck, in-context learning as gradient descent, RASP-L, generation in the limit, Kalai and Vempala, scaling-law theory, model collapse, emergence, non-vacuous bounds, and impossibility results.',
 'LIMITS|OF LLMS', 'Nested rounded rectangles with a bright staircase climbing out through all of them.', body)
os.makedirs(f'{ROOT}/issues/3/articles/07', exist_ok=True)
open(f'{ROOT}/issues/3/articles/07/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
