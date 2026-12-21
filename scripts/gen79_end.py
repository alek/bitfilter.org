# Part 10 (side by side, open problems, assessment), glossary, reading list and colophon of article 6.06, run from gen79.py.

opener(10, 'Side by side', 'TWO|REFUSALS', 'What JEPA and Jev have in common, where they differ, which problems they leave open, and an assessment.')

essay('Two ways of not generating', 'COMMON', [
 "JEPA and Jev come from different worlds, robot learning and enterprise software, and share a structure. Both decline to model the full distribution of an observation. JEPA predicts a representation that a target encoder computes, and can discard whatever is unpredictable. Jev predicts a distribution over a handful of answers the caller wrote down, and ignores everything about the input except what bears on them. In both, the space in which the output lives is narrower than the space of observations, and in both, someone has to decide what that narrower space is: the masks, target encoder and regularizer in JEPA; the question, options and criteria in Jev. That decision is where each paradigm's inductive bias, and its failures, live.",
 "Both also face a version of collapse. A JEPA can make its target trivially predictable by making it constant; a judgment model can be accurate on average and useless by putting the same probabilities on every input, or calibrated but uninformative. The remedies are parallel: JEPA constrains the distribution of embeddings (variance floors, SIGReg), and judgment models are trained with proper scoring rules, which reward calibration and sharpness together. And both are evaluated mostly by what a separate component can do with their output, a probe or planner for JEPA, code for Jev, which makes evaluation partly a property of the user.",
 "The differences are as instructive. JEPA wants a representation general enough for any downstream task and chooses its targets by what is predictable. Jev wants a specific answer and chooses its targets by what the caller asked. JEPA works best where the world is continuous and redundant (video, control) and worst where alternatives are the content (language). Jev works best where the decision is shallow and its options can be named, and worst where it needs counting, search or several right answers. Neither generates, so neither can explain itself in words, and both depend on a generative or symbolic component when that is needed: a decoder, a language model, code."])

table('JEPA and Jev compared', ['', 'JEPA', 'Jev (typed judgment model)'], [
 ['Problem it addresses', 'Learning a world model from observation, for perception and planning', 'Turning language-model judgment into a dependable software primitive'],
 ['Output', 'Vector in a learned space (a predicted representation)', 'Probability distribution over caller-declared answers'],
 ['Who defines the target space', 'The training setup: masks, target encoder, regularizer', 'The caller, per question'],
 ['Anti-collapse mechanism', 'EMA and stop-gradient, VICReg, SIGReg', 'Proper scoring rules; declared options'],
 ['Use requires', 'A probe, decoder or planner', 'Code that thresholds and combines answers'],
 ['Where it is strongest', 'Motion-sensitive video features; zero-shot short-horizon planning', 'Cheap, fast, calibrated classification-like decisions'],
 ['Documented weaknesses', 'Language; long horizons; unpredictable but relevant details', 'Arithmetic, counting, multi-answer sets, persuasion, order effects'],
 ['Openness', 'Papers and code from Meta, NYU, AMI Labs and many others', 'Closed model; open reproductions of the interface'],
 ['Theory', 'Implicit-bias results in linear models; LeJEPA; counterexamples', 'Calibration and decision theory; nothing published on RLCD']])

lines('Open problems', [
 ('Stochastic latent prediction', 'How to predict a distribution over representations, not a point, without reintroducing the costs of generative modeling (Variational JEPA, Branch-JEPA and others are early attempts).'),
 ('Choosing targets', 'Masks are the inductive bias of a JEPA. A principled way to choose them for a new modality (health records, time series, text) is missing.'),
 ('Long horizons', 'Latent planners are reliable only a few steps ahead of their imagination. Learned subgoals and hierarchy help in benchmarks; nobody has shown minutes-long physical plans.'),
 ('Predictable versus relevant', 'JEPA prefers predictable features, reconstruction prefers high-variance ones; neither prefers relevant ones. Rare, unpredictable events (pathology, accidents) are the hard case.'),
 ('Language', 'Whether latent prediction can be made to work where alternatives are the content, by multi-modal latent targets or by hybrid objectives such as LLM-JEPA.'),
 ('Coherent probabilities', 'Judgment models are calibrated one question at a time; making answers to related questions consistent, and handling sets of correct answers, is open.'),
 ('Training for decisions', 'Whether RL with proper scoring rewards (RLCD, RLCR) beats supervised training of a readout on the same data, and why.'),
 ('Depth without text', 'One-pass judgment lacks serial depth; recursive reasoners and energy minimization add it in latent space. Combining the two in one model is untested.'),
 ('Evaluation', 'For both paradigms, the result depends on a downstream component (probe, planner, threshold). Benchmarks that fix that component fairly are rare.')])

essay('Assessment', 'ASSESSMENT', [
 "The generative paradigm is not in trouble. The models people use every day predict tokens, and video generators are improving faster than latent world models. What this survey finds is something narrower and more durable: two places where refusing to generate pays off. In perception and control, predicting in a learned space rather than in pixels yields better frozen features per unit of compute and a world model small and fast enough to plan with, at least for short horizons. In software, refusing to generate text makes model judgment cheap, fast, calibrated and composable, at least for shallow decisions.",
 "Both programs are also more fragile than their advocates' framing suggests. JEPA's theory explains a preference for predictable features and has already been shown, with machine-checked counterexamples, to guarantee nothing about usefulness on its own; its masks and regularizers carry much of the weight; it fails in some domains outright. Jev's paradigm is real, but the independent evidence so far credits its interface and engineering more than its undisclosed training, and finds incoherent probabilities, susceptibility to persuasion and blind spots that a softmax over options cannot escape.",
 "For an engineer choosing where to spend attention in 2027, the practical reading is: use frozen JEPA or DINO features when you need motion-aware perception and cannot label; consider latent world models as critics and short-horizon planners, not as replacements for policies; use typed judgment models as routers, filters and graders inside systems that also contain code and a generative model, with thresholds tuned on your own labels; and watch energy-based inference, diffusion language models and recursive reasoners as the most likely sources of the next change in kind."])

lines('Glossary', [
 ('JEPA', 'Joint-Embedding Predictive Architecture: an encoder, a target encoder and a predictor trained so that the predicted representation of a hidden part matches its actual representation.'),
 ('Energy-based model', 'A model that assigns a scalar energy to compatible configurations (low) and incompatible ones (high), without requiring normalized probabilities.'),
 ('Collapse', 'A degenerate solution in which all inputs map to the same representation (complete) or to a low-dimensional subspace (dimensional).'),
 ('EMA target, stop-gradient', 'A target encoder whose weights are a moving average of the online encoder\'s, and which receives no gradient.'),
 ('SIGReg', 'Sketched Isotropic Gaussian Regularization: tests random one-dimensional projections of embeddings for normality to push them toward an isotropic Gaussian.'),
 ('Linear probe, attentive probe', 'A linear (or small attention-based) classifier trained on frozen features to measure what they contain.'),
 ('Latent world model', 'A model that predicts the next representation given the current one and an action, used for planning.'),
 ('MPC, CEM', 'Model-predictive control (plan, execute the first step, replan) and the cross-entropy method (iteratively refit a sampling distribution to the best action sequences).'),
 ('Violation of expectation', 'Measuring surprise at physically impossible events relative to possible ones.'),
 ('Typed decision model', 'A model that returns a probability distribution over caller-declared answers (yes/no, options, ordered levels) instead of text.'),
 ('Calibration, ECE', 'Agreement between stated probabilities and observed frequencies; expected calibration error measures its absence.'),
 ('Proper scoring rule', 'A loss (log loss, Brier) whose expected value is minimized only by reporting true probabilities.'),
 ('RLCD', 'Reinforcement learning for calibrated decisions, TypeSafe\'s name for Jev\'s training; not published.'),
 ('Masked diffusion LM', 'A language model that generates by unmasking tokens in parallel over several steps.'),
 ('Predictive coding', 'A theory and algorithm in which each level of a hierarchy predicts the level below and passes up prediction errors.')])

lines('Reading list: JEPA', [
 ('The argument', a('A Path Towards Autonomous Machine Intelligence', PATH_AMI) + '. ' + a('Latent-variable EBMs (lecture notes)', LVEBM) + '. ' + a('Tutorial on energy-based learning (2006)', EBM_TUTORIAL) + '.'),
 ('Lineage', a('BYOL', BYOL) + '. ' + a('SimSiam', SIMSIAM) + '. ' + a('VICReg', VICREG) + '. ' + a('Barlow Twins', BARLOW) + '. ' + a('DINOv2', DINOV2) + '. ' + a('MAE', MAE) + '. ' + a('data2vec', DATA2VEC) + '. ' + a('A Cookbook of SSL', COOKBOOK) + '. ' + a('Dynamics without contrastive pairs', TIAN_NOCONTRAST) + '. ' + a('Dimensional collapse', DIMCOLLAPSE) + '.'),
 ('Models', a('I-JEPA', IJEPA) + '. ' + a('V-JEPA', VJEPA) + '. ' + a('V-JEPA 2', VJEPA2) + '. ' + a('V-JEPA 2.1', VJEPA21) + '. ' + a('MC-JEPA', MCJEPA) + '. ' + a('VL-JEPA', VLJEPA) + '. ' + a('LLM-JEPA', LLMJEPA) + '.'),
 ('Planning', a('DINO-WM', DINOWM) + '. ' + a('PLDM', PLDM) + '. ' + a('JEPA world models study', JEPAWMS) + '. ' + a('LeWorldModel', LEWM) + '. ' + a('HWM', HWM) + '. ' + a('H-JEPA', HJEPA) + '. ' + a('RoboJEPA', ROBOJEPA) + '. ' + a('Planning limits', PLAN_LIMITS) + '. ' + a('Stuck in place', STUCK) + '.'),
 ('Theory and critique', a('Implicit bias of JEPA', LITTWIN) + '. ' + a('Learning by reconstruction', RECON_UNINF) + '. ' + a('Slow features', SLOWFEAT) + '. ' + a('LeJEPA', LEJEPA) + '. ' + a('Gaussian embeddings', JEPA_DENSITY) + '. ' + a('PolarReg', POLARREG) + '. ' + a('Impossibility result', IMPOSSIBLE) + '. ' + a('Masks and unrecoverable content', MASK_UNRECOV) + '. ' + a('JEPA paradox in language', JEPA_PARADOX) + '. ' + a('Predictability bias in CT', MED_BIAS) + '. ' + a('JEPA for EHRs', EHR_JEPA) + '.'),
 ('Physics', a('Intuitive physics from video', INTPHYS) + '. ' + a('IntPhys 2', INTPHYS2) + '. ' + a('Physics-IQ', PHYSICSIQ) + '.')])

lines('Reading list: judgment models and the rest', [
 ('Jev documentation', a('System One', TS_SYSONE) + '. ' + a('AI primer', TS_PRIMER) + '. ' + a('How to build', TS_BUILD) + '. ' + a('Confidence', TS_CONF) + '. ' + a('Models', TS_MODELS) + '. ' + a('Jaggedness', TS_JAG) + '. ' + a('Changelog', TS_CHANGELOG) + '. ' + a('Manifesto', TS_MANIFESTO) + '.'),
 ('Independent studies', a('37 datasets', JEV_BENCH37) + '. ' + a('Evidence audit', JEV_AUDIT) + '. ' + a('24 ACL papers', JEV_ACL) + '. ' + a('Judges', JEV_JUDGES) + '. ' + a('Coherence', JEV_COHERENCE) + '. ' + a('Multiple correct answers', JEV_MULTI) + '. ' + a('Adversarial', JEV_ADV) + '. ' + a('LEVER', JEV_LEVER) + '. ' + a('Readout study', JEV_HEADS) + '. ' + a('Narrow decision models', JEV_NDM) + '. ' + a('Local models', JEV_LOCAL) + '.'),
 ('Background', a('Calibration of neural networks', GUO) + '. ' + a('LMs (mostly) know what they know', KADAVATH) + '. ' + a('Calibrated LMs must hallucinate', KALAI) + '. ' + a('Proper scoring rules', GNEITING) + '. ' + a('Entailment for zero-shot classification', YIN_NLI) + '. ' + a('Verifiers', COBBE) + '. ' + a('LLM-as-a-judge', MTBENCH) + '. ' + a('Dual-process theory', EVANS_STANOVICH) + '. ' + a('The mythical number two', MELNIKOFF) + '.'),
 ('Other alternatives', a('Energy-based transformers', EBT) + '. ' + a('Hopfield networks is all you need', HOPFIELD_ALL) + '. ' + a('DreamerV3', DREAMERV3) + '. ' + a('Genie', GENIE) + '. ' + a('LLaDA', LLADA) + '. ' + a('Diffusion with limited data', DIFF_DATA) + '. ' + a('HRM', HRM) + '. ' + a('TRM', TRM) + '. ' + a('ARC analysis of HRM', ARC_HRM) + '. ' + a('Coconut', COCONUT) + '. ' + a('Large Concept Models', LCM) + '. ' + a('BLT', BLT) + '. ' + a('KAN or MLP', KAN_FAIR) + '. ' + a('Predictive coding review', PC_REVIEW) + '. ' + a('Emperor\'s new Markov blankets', BRUINEBERG) + '. ' + a('DreamCoder', DREAMCODER) + '. ' + a('Causal representation learning', CRL) + '. ' + a('Slot Attention', SLOTATT) + '.'),
 ('In bitfilter', a('0.11 alternatives to the transformer', BF_ALT) + '. ' + a('1.05 decision models', BF_DECISION) + '. ' + a('3.07 limits of language models', BF_LIMITS) + '. ' + a('6.01 self-distillation', BF_SELFDIST) + '. ' + a('6.02 small models on a budget', BF_SMALL) + '. ' + a('1.10 robotics', BF_ROBOTICS) + '. ' + a('3.01 causal inference', BF_CAUSAL) + '. ' + a('6.05 predictions for 2027', BF_HN) + '.')])

S = D['setup']
sec('Colophon', f'''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 6.06, December 21, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Method</dt><dd>Papers are reported from their abstracts and, where noted, their main text; most 2025–26 sources are preprints, and the numbers are those their authors give. Statements about Jev from TypeSafe's documentation (read on December 21, 2026) are vendor claims and are attributed as such; no request was sent to TypeSafe's API. Press reports about AMI Labs are attributed to the outlets.</dd>
    <dt>From memory</dt><dd>A few details come from the papers' main text or from general knowledge rather than abstracts: I-JEPA's use of four target blocks; V-JEPA 2's ViT-g encoder size; the camera-viewpoint sensitivity of V-JEPA 2-AC; Hopfield-network capacity; AlphaGeometry's 25 of 30; the content of Song and colleagues (2024), Bruineberg and colleagues and Evans and Stanovich (2013); Genie 3's real-time generation as described in Google DeepMind's post.</dd>
    <dt>Demonstration</dt><dd>scripts/demo79.py: synthetic data with {S['patches']} patches of {S['pixels_per_patch']} pixels, a semantic factor (amplitude {S['a_s']}) and a nuisance factor (amplitude {S['a_b']}) of {S['latent_dims']} dimensions each, pixel noise {S['noise']}; context of {S['context']}; a {S['bottleneck']}-dimensional representation; {S['steps']:,} steps of batch {S['batch']} with AdamW, {S['seeds']} seeds per setting; masked autoencoder, JEPA with EMA target, JEPA with a simplified SIGReg, and an unguarded JEPA. Probes are linear (least squares for R², logistic regression for the label) on representations of whole images. Run on a laptop CPU in {D['seconds'] / 60:.0f} minutes. Figures by scripts/art79.py.</dd>
    <dt>Links</dt><dd>arXiv identifiers were checked against the arXiv API and DOIs against Crossref; every URL was fetched on December 21, 2026 (scripts/demo79_linkcheck.py).</dd>
    <dt>Caveats</dt><dd>Many results come from the JEPA program's own authors (Meta, NYU, AMI Labs) or from the vendor of Jev; independent replications are cited where they exist. Model names in the Jev studies (GPT-5.6, GPT-6 Luna, Qwen3.8, Gemma-4 and others) are as the papers give them. The toy demonstration illustrates mechanisms and says nothing about real-world performance.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('6.06', 'December 21, 2026', TITLE, SUBTITLE, DESC, 'NOT|TO|GENERATE', 'Two fields of fine points on a dark ground. On the left a dense, noisy cloud; on the right the same cloud folded into a few tight bright clusters along a curved path, with thin lines connecting matching points across the gap.', body)
os.makedirs(f'{ROOT}/issues/6/articles/06', exist_ok=True)
open(f'{ROOT}/issues/6/articles/06/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
