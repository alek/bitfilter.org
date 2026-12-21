# Glossary, reading list and colophon of article 6.07, run from gen80.py; writes the page.

lines('Glossary', [
 ('Area chair (AC)', 'The reviewer-of-reviewers who reads reports and rebuttal and recommends a decision; senior ACs and program chairs calibrate across areas.'),
 ('Oral, spotlight, poster', 'Presentation formats; orals (about 1.4% of main-track papers) and spotlights (3.7%) reflect unusually strong reviews.'),
 ('Contribution type', 'NeurIPS 2026 main-track category (general, theory, use-inspired, concept and feasibility, negative results) that changes how criteria are applied.'),
 ('PAC learning', 'Probably approximately correct learning: with enough samples, output a hypothesis with small error with high probability.'),
 ('VC and fat-shattering dimension', 'Combinatorial measures of a function class\'s capacity, for binary and real-valued functions respectively.'),
 ('Minimum description length', 'Choose the model minimizing bits to describe the model plus bits to describe the data given the model.'),
 ('Mean-field limit', 'The infinite-width description of a network as a distribution over neurons evolving by a gradient flow.'),
 ('RLHF, DPO', 'Reinforcement learning from human feedback via a learned reward model; direct preference optimization without one.'),
 ('RLVR, GRPO', 'Reinforcement learning with verifiable (automatically checked) rewards; group-relative policy optimization, which uses within-group reward comparisons as advantages.'),
 ('On-policy distillation', 'Training a student on its own samples with token-level feedback from a teacher.'),
 ('Mixture of experts', 'A layer that routes each token to a few of many expert sub-networks.'),
 ('Muon', 'An optimizer that orthogonalizes each weight matrix\'s momentum update.'),
 ('Agent, harness', 'A model acting in a loop of actions and observations; the program that runs the loop and supplies tools.'),
 ('pass@k', 'The probability that at least one of k attempts succeeds.'),
 ('Probe, activation patching', 'A classifier on internal activations; an intervention replacing a component\'s activation to measure its causal effect.'),
 ('Sparse autoencoder, crosscoder', 'A dictionary of sparsely active features learned from activations; the same trained across layers.'),
 ('Flow matching, flow map', 'Learning the velocity field that transports noise to data; learning the field\'s solution map so sampling can jump.'),
 ('Diffusion language model', 'A text generator that unmasks or denoises many tokens in parallel over several steps.'),
 ('World model, VLA', 'A model predicting how an environment evolves; a vision-language-action model mapping images and instructions to robot commands.'),
 ('Regret, swap regret', 'Excess loss over the best fixed decision in hindsight; over the best consistent remapping of one\'s own decisions.'),
 ('Performative prediction', 'Prediction in which deployed models change the distribution of the data they are retrained on.'),
 ('Conformal prediction', 'Distribution-free prediction sets with guaranteed average coverage.'),
 ('Equivariance', 'A network property: transforming the input (rotating a molecule) transforms the output correspondingly.'),
 ('Croissant', 'MLCommons\' machine-readable metadata format for datasets, now required with responsible-AI fields in the E&D track.')])

lines('Reading list', [
 ('The conference', a('NeurIPS 2026', NEURIPS) + '. ' + a('Main-track review report', B_MAIN) + '. ' + a('E&D track report', B_ED) + '. ' + a('Position track report', B_PPT) + '. ' + a('AI-generated position papers', B_PPT_AI) + '. ' + a('Best papers', B_AWARDS) + '. ' + a('Test of time', B_TOT) + '. ' + a('Sejnowski-Hinton Prize', B_SH) + '. ' + a('Invited speakers', B_SPEAKERS) + '. ' + a('Workshops', B_WORKSHOPS) + '. ' + a('Journal track', B_JOURNAL) + '. ' + a('Contribution types', B_TYPES) + '. ' + a('Initial meta-reviews', B_ACPILOT) + '. ' + a('Multi-site registration', B_SITES) + '. ' + a('Reproducibility track', B_MLRC) + '. ' + a('Paper data', VDATA) + '.'),
 ('Peer review', a('NeurIPS 2014 experiment', CONSIST14) + '. ' + a('NeurIPS 2021 consistency experiment', CONSIST21) + '. ' + a('RAMP assignment', RAMP) + '. ' + a('Scores across areas', SCORES_AREA) + '. ' + a('Staged funnel', FUNNEL) + '. ' + a('Isotonic mechanism for awards', ISOTONIC) + '. ' + a('Historical statistics', CSCONF) + '.'),
 ('Training and reasoning', a('Kaplan', KAPLAN) + '. ' + a('Chinchilla', CHINCHILLA) + '. ' + a('PPO', PPO) + '. ' + a('InstructGPT', INSTRUCTGPT) + '. ' + a('DPO', DPO) + '. ' + a('GRPO (DeepSeekMath)', GRPO) + '. ' + a('DeepSeek-R1', R1) + '. ' + a('Test-time compute', SNELL) + '. ' + a('Muon at scale', MUON) + '. ' + a('Poisoning with 250 documents', POISON) + '.'),
 ('Generative models', a('DDPM', DDPM) + '. ' + a('Score SDEs', SCORESDE) + '. ' + a('Flow matching', FM) + '. ' + a('Rectified flow', RECTFLOW) + '. ' + a('Consistency models', CM) + '. ' + a('Flow maps', FLOWMAP) + '. ' + a('MDLM', MDLM) + '. ' + a('LLaDA', LLADA) + '.'),
 ('Interpretability and representations', a('Sparse autoencoders', SAE_CUNNINGHAM) + '. ' + a('CKA', CKA) + '. ' + a('RSA', RSA) + '. ' + a('The dead salmon', SALMON) + '.'),
 ('Theory', a('Fat-shattering (Alon et al.)', FATSHATTER) + '. ' + a('Mean field (Mei, Montanari, Nguyen)', MEANFIELD_MMN) + '. ' + a('Chizat and Bach', MEANFIELD_CB) + '. ' + a('Rotskoff and Vanden-Eijnden', MEANFIELD_RV) + '. ' + a('Equality of opportunity', HARDT) + '. ' + a('Elastic weight consolidation', EWC) + '.'),
 ('World models and robots', a('DreamerV3', DREAMER) + '. ' + a('Genie', GENIE) + '. ' + a('V-JEPA 2', VJEPA2) + '. ' + a('RT-2', RT2) + '. ' + a('OpenVLA', OPENVLA) + '. ' + a('π0', PI0) + '.'),
 ('Science and evaluation', a('GraphCast', GRAPHCAST) + '. ' + a('MACE', MACE) + '. ' + a('Occupancy modeling', OCCUPANCY) + '. ' + a('Statistical precipice', PRECIPICE) + '. ' + a('Leakage in ML-based science', LEAKAGE) + '. ' + a('Emergence as mirage', MIRAGE) + '. ' + a('Chatbot Arena', ARENA) + '. ' + a('The Leaderboard Illusion', ILLUSION) + '. ' + a('Croissant', CROISSANT) + '.'),
 ('In bitfilter', a('6.01 self-distillation', BF_SELFDIST) + '. ' + a('6.02 small models on a budget', BF_SMALL) + '. ' + a('6.03 formal methods', BF_FORMAL) + '. ' + a('6.05 predictions for 2027', BF_PRED) + '. ' + a('5.12 the 2026 proofs', BF_MATH) + '. ' + a('5.06 accelerators', BF_ACCEL) + '. ' + a('3.07 limits of language models', BF_LIMITS) + '. ' + a('3.01 causal inference', BF_CAUSAL) + '. ' + a('2.05 sparse autoencoders', BF_SAE) + '. ' + a('2.06 mechanistic interpretability', BF_MECHINTRO) + '. ' + a('0.05 models that read weights', BF_WEIGHTS) + '. ' + a('0.11 alternatives to the transformer', BF_ALT) + '. ' + a('1.10 robotics', BF_ROBOT) + '. ' + a('0.10 time-series foundation models', BF_TSFM) + '. ' + a('2.03 multiphysics simulation', BF_MULTIPHYS) + '.')])

sec('Colophon', f'''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 6.07, December 21, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Sources</dt><dd>The conference's public paper data and paper pages on neurips.cc, the program chairs' and track chairs' posts on the NeurIPS blog, and the papers linked throughout. Results are reported as the authors' claims, from their abstracts on the NeurIPS virtual site; they have not been reproduced here, and most have not yet been independently replicated. Paper links go to the NeurIPS virtual-site pages, which link to OpenReview.</dd>
    <dt>Selection</dt><dd>Papers were chosen from the {D['abstracts_fetched']['with_text']} orals and spotlights and the award list, plus a few posters, for importance to their area and for teaching value; many excellent papers are not covered. Selection is the editor's judgment.</dd>
    <dt>Demonstration</dt><dd>scripts/demo80.py: counts by track, decision and site from the NeurIPS virtual-site data for 2024, 2025 and 2026 ({', '.join(f"{v:,}" for v in D['corpus_sizes'].values())} main-track and E&D titles); keyword-pattern shares of titles; a 24-topic NMF model of 2026 titles (scikit-learn, TF-IDF of words and bigrams); papers per organization and crude affiliation flags by keyword matching on authors' listed institutions; submission history from csconfstats. Abstracts of orals and spotlights were downloaded one request at a time by scripts/demo80_fetch.py. Figures by scripts/art80.py. Keyword and affiliation matching are approximate: institution strings are self-reported and inconsistent, titles are a coarse signal, and the 2024 and 2025 data use different subject taxonomies.</dd>
    <dt>Links</dt><dd>arXiv identifiers were checked against the arXiv API (scripts/demo80_arxiv.py) and every other URL was fetched on December 21, 2026 (scripts/demo80_linkcheck.py); two DOIs whose publishers refuse automated requests (ACM, Ecological Society of America) were checked against Crossref instead.</dd>
    <dt>Caveats</dt><dd>OpenReview's API now requires a browser challenge, so review texts and scores were not used. Reported statistics about the review process are the program chairs' own. The AI-assisted reviewing experiment's results had not been published at the time of writing.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('6.07', 'December 21, 2026', TITLE, SUBTITLE, DESC, 'NEUR|IPS', 'Three clouds of small light dots on a dark field, the largest at the left, joined by thin faint arcs; within each cloud the dots form spokes radiating from the center.', body)
os.makedirs(f'{ROOT}/issues/6/articles/07', exist_ok=True)
open(f'{ROOT}/issues/6/articles/07/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
