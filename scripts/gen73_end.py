# Part 10 (assessment), glossary, reading list and colophon of article 6.01, run from gen73.py via exec().
opener(10, 'Assessment', 'WHAT|HOLDS', 'What a year of self-teaching models established, and what is open.')

table('Where self-distillation stands, December 2026', ['Use', 'State of the evidence', 'Main sources'], [
 ['Internalizing a shared rule (system prompt, style, policy)', 'Works; the oldest and least contested use', a('Askell', ASKELL) + ', ' + a('Snell', SNELL_CTX) + ', ' + a('Zhu', MANYFACES)],
 ['Shortening reasoning at equal accuracy', 'Works, with risk on hard and out-of-domain problems', a('CRISP', CRISP) + ', ' + a('Kim and Lee', HINDSIGHT)],
 ['Safety alignment with less capability loss', 'Promising; few independent replications', a('OPSA', OPSA) + ', ' + a('ASD', ASD)],
 ['Faster sampling (diffusion, multi-token heads)', 'Works; measurable trade-off', a('Consistency', CONSIST) + ', ' + a('MTP-D', MTPD)],
 ['Teaching a model to solve problems it could not', 'Not established; audits attribute gains to compaction and thinking-mode effects', a('Qiu and Agarwal', AUDIT) + ', ' + a('Adhinarta', DOES_SD)],
 ['Dense credit for RL from rich feedback', 'Useful as a component; unstable alone', a('SDPO', SDPO) + ', ' + a('SRPO', SRPO) + ', ' + a('RLSD', RLSD)],
 ['Continual learning without forgetting', 'Contested: tuned SFT and merging compete', a('SDFT', SDFT) + ', ' + a('Joshi', JOSHI) + ', ' + a('Grafting', GRAFT)],
 ['Agents', 'No method consistently beats GRPO in controlled comparison', a('Zhong et al.', REALITY)],
 ['Thinking models, long budgets', 'Degrades with instance-specific context', a('Kaur', KAUR) + ', ' + a('Green', AUTOMAT)],
 ['Diversity and calibration', 'Both fall unless measured and protected', a('Nicolicioiu', DIVERSITY) + ', ' + a('Zhang', CALIB)]])

essay('Open problems', 'OPEN', [
 "<b>Transfer of instance-specific information.</b> Can a model learn, from being shown the solution to a problem, how to solve problems like it without the solution? The 2026 evidence says the current methods mostly do not, and part of what they transfer is a change in how much the model thinks. A method that passes the no-information control on held-out problems would be a real advance. <b>Which tokens to teach.</b> The damage is concentrated at forks and self-corrections; the gain at redundant steps. Token-level selection of where the privileged teacher may speak is the most active direction, and needs a theory of which tokens carry transferable information.",
 "<b>Diversity.</b> Self-distillation amplifies dominant modes faster than RL. Objectives that preserve ratios among correct answers, as the RL optimum does, or that explicitly protect rare strategies, would remove the main cost. <b>Calibration.</b> A model trained toward a more informed self becomes overconfident; estimating confidence from rollouts is one fix. <b>Predictability.</b> If the linear law of He, Sieber and Saponati holds at scale, it turns configuration search into a cheap measurement; it needs testing on frontier-size models and on what, not only how much, transfers.",
 "<b>Theory.</b> Mobahi's regularization theory and Allen-Zhu and Li's multi-view theory explain classical self-distillation; sharpening explains self-improvement with a verifier. There is no comparable theory of on-policy self-distillation with privileged context that predicts when the student's aggregate over contexts is a good policy. Uemura and Suzuki's graph model is a start. <b>Evaluation.</b> The field needs shared, rerun baselines, large-k pass@k, diversity and calibration as standard, and a no-information control in every paper."])

essay('Assessment', 'ASSESSMENT', [
 "Self-distillation's old results hold. A network can improve by learning from its own soft predictions, because doing so regularizes it or combines the views different starts would find; a model can move behavior from its context into its weights; a slow procedure it can run can be distilled into a fast one. None of these creates information, and none was claimed to.",
 "The 2026 wave made a larger claim, that a model shown privileged information about a specific problem could teach its uninformed self to reason better, token by token, as a cheap and dense alternative to reinforcement learning. A year later the evidence supports a smaller one. On-policy self-distillation reliably shortens reasoning, internalizes shared rules and supplies a useful per-token signal when mixed with a verifier. It does not reliably teach new problem-solving, its gains often do not depend on the content of the privileged context, and its costs, lost hesitation, lost diversity, overconfidence, are largest exactly where hard problems need what was lost.",
 "That is not a failure of the idea so much as a sharpening of it. The year produced methods that work for compression and alignment, a clear diagnosis of why instance-specific transfer fails, and an unusually rigorous critical literature, one that named its controls and ran them. The next useful paper is the one that passes those controls, on held-out problems, with thinking models at long budgets, and reports pass@k and diversity alongside the headline. The deeper question, whether a model can learn from a hint what it could not find without one, is the question of learning itself, and it stays open."])

shout('Closing', 'SELF|TAUGHT')

lines('Glossary', [
 ('Post-training', 'Everything done to a pretrained model to make it useful: fine-tuning, preference learning, RL, distillation.'),
 ('SFT', 'Supervised fine-tuning: next-token training on chosen prompt–response pairs.'),
 ('RLHF', 'Reinforcement learning from human feedback, usually via a learned reward model and PPO.'),
 ('DPO', 'Direct Preference Optimization: training on preference pairs without an explicit reward model or RL loop.'),
 ('RLVR', 'Reinforcement learning with verifiable rewards, such as checked answers or passing tests.'),
 ('GRPO', 'Group Relative Policy Optimization: RL whose advantage compares each sample with its group.'),
 ('On-policy', 'Trained on the model\'s own samples, so corrections apply to states it actually visits.'),
 ('Distillation', 'Training a student to match a teacher\'s output distribution.'),
 ('Self-distillation', 'Distillation in which the teacher is the same model or architecture, often given more information.'),
 ('Privileged information', 'Context available to the teacher during training but not to the student at test time.'),
 ('OPSD', 'On-policy self-distillation: per-token distillation from the model with privileged context to itself without it.'),
 ('Forward / reverse KL', 'Divergences that make a fitted distribution cover all modes, or lock onto one.'),
 ('pass@k', 'The probability that at least one of k samples is correct.'),
 ('Sharpening', 'Moving probability toward a model\'s own best (most likely or self-verified) outputs.'),
 ('Thinking collapse', 'Loss of hesitation, verification and backtracking in reasoning after self-distillation.'),
 ('Model collapse', 'Degradation from recursive training on generated data, starting with loss of the tails.')])

lines('Reading list', [
 ('Post-training', a('InstructGPT', INSTRUCTGPT) + '. ' + a('DPO', DPO) + '. ' + a('Constitutional AI', CAI) + '. ' + a('DeepSeekMath (GRPO)', GRPO) + '. ' + a('DeepSeek-R1', R1) + '. ' + a('Dr. GRPO', DRGRPO)),
 ('Distillation', a('Hinton et al.', HINTON) + '. ' + a('Sequence-level KD', SEQKD) + '. ' + a('GKD', GKD) + '. ' + a('MiniLLM', MINILLM) + '. ' + a('On-policy distillation (Thinking Machines)', TM_OPD) + '. ' + a('Survey of on-policy distillation', OPD_SURVEY)),
 ('Classical self-distillation', a('Born-again networks', BAN) + '. ' + a('Noisy Student', NOISY) + '. ' + a('DINO', DINO) + '. ' + a('Mobahi et al.', MOBAHI) + '. ' + a('Allen-Zhu and Li', AZL)),
 ('Self-improvement', a('STaR', STAR) + '. ' + a('ReST-EM', RESTEM) + '. ' + a('Self-rewarding', SELFREWARD) + '. ' + a('Learning by distilling context', SNELL_CTX) + '. ' + a('System 2 to System 1', SYS2) + '. ' + a('Sharpening', SHARPEN) + '. ' + a('Mind the gap', GAP)),
 ('The 2026 methods', a('OPSD', OPSD) + '. ' + a('SDFT', SDFT) + '. ' + a('SDPO', SDPO) + '. ' + a('CRISP', CRISP) + '. ' + a('SSD', SSD) + '. ' + a('SD-Zero', SDZERO) + '. ' + a('Brief overview of OPSD', OVERVIEW)),
 ('The audits', a('Kim et al.', KIM_DEGRADE) + '. ' + a('Hindsight compacts', HINDSIGHT) + '. ' + a('Many faces of OPD', MANYFACES) + '. ' + a('Rethinking OPSD for thinking models', KAUR) + '. ' + a('Does self-distillation improve reasoning?', DOES_SD) + '. ' + a('Four-stage audit', AUDIT) + '. ' + a('Thinking switches', SWITCHES) + '. ' + a('Automatization', AUTOMAT)),
 ('Limits', a('Does RL incentivize reasoning beyond the base model?', YUE) + '. ' + a('Diversity loss', DIVERSITY) + '. ' + a('Model collapse (Nature)', SHUMAILOV) + '. ' + a('Accumulating data', GERST) + ". " + a("RL's Razor", RAZOR) + '. ' + a('SFT forgets less', JOSHI) + '. ' + a('Grafting', GRAFT)),
 ('In bitfilter', a('3.07 Theoretical limits of LLMs', BF_LIMITS) + '. ' + a('2.08 Generative retrieval', BF_GENRET) + '. ' + a('3.09 Languages for LLM authors', BF_PL) + '. ' + a('4.03 Memory techniques', BF_MEM) + '. ' + a('5.06 AI accelerators', BF_ACCEL) + '. ' + a('5.12 Human and AI proofs', BF_MATH))])

sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 6.01, December 18, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Papers were found through arXiv API searches for self-distillation with language models, reasoning, reinforcement learning, privileged information and continual learning, covering roughly 250 papers from July 2025 to December 2026, of which about sixty are discussed. Every arXiv identifier was checked against the arXiv API and the one DOI against Crossref; code and project pages were checked for a live response on December 18, 2026. Results are reported as their authors state them, from abstracts and, where noted, from the papers' own summaries; we did not rerun any of them, and benchmarks, models and baselines differ between papers. Most 2026 sources are preprints. The descriptions of Qwen3's distillation and of Thinking Machines' post summarize those documents. The monthly counts come from arXiv's phrase search over abstracts and are approximate. The demonstrations (scripts/demo73.py; figures scripts/art73.py) are numerical toys that run in seconds from cached counts; the sharpening toy's self-distillation rule is a simplified rendering of a published analysis, not an independent model of a language model.</dd>
    <dt>Left out</dt><dd>Most of the 2026 applications to vision, video, speech, medicine, driving and robotics are mentioned only as a group, as are many method variants. Self-distillation for model compression and quantization recovery is touched on once. No local language-model experiment was run.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('6.01', 'December 18, 2026', TITLE, SUBTITLE, DESC, 'SELF|DISTILLATION', 'A faint branching tree of possible continuations, with one path through it traced brightly.', body)
os.makedirs(f'{ROOT}/issues/6/articles/01', exist_ok=True)
open(f'{ROOT}/issues/6/articles/01/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
