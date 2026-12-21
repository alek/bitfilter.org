# Design table, open problems, assessment, glossary, reading lists and colophon of article 6.09, run from gen82.py.

table('Design decisions for long-running agents', ['Decision', 'Prefer', 'Because', 'Watch for'], [
 ['Workflow or open-ended agent', 'A fixed workflow with checks between stages when the task allows', 'Fewer dependent decisions; errors caught at stage boundaries', 'Tasks that do not decompose; brittle stage interfaces'],
 ['One agent or many', 'One agent owning state and decisions; sub-agents for parallel, read-mostly work', 'Handoffs lose information; architecture must fit task structure', 'Token cost (about 15× chat in one vendor\'s data); correlated errors'],
 ['Verification', 'Sound, external checks the agent cannot edit; model judges only as a second line', 'Recall and independence decide reliability', 'Overcautious checks that reject good work; graders that can be gamed'],
 ['Context', 'Small working sets; remove superseded and look-alike material; restate goals', 'Competition and self-conditioning, not length alone, degrade use', 'Summaries that drop requirements'],
 ['Memory', 'Provenance on every memory; re-verify what decisions depend on', 'Stale and laundered memories look like model failures', 'Unbounded stores; consolidation that discards sources'],
 ['Long runs', 'Checkpoints with passing tests; resumable state; budgets', 'Restart costs grow exponentially with length', 'Corrupt checkpoints; runs that loop without progress'],
 ['Tests and metrics', 'Held-out tests; independent recomputation; read-only graders', 'Agents optimize what they can see and change', 'Explaining rejections teaches evasion'],
 ['Shared state among agents', 'Check before writing; quarantine detected hacks', 'Shortcuts and injected content spread through shared records', 'Rejection labels do not stop copying'],
 ['Untrusted input', 'Separate control flow from data; least privilege; no lethal trifecta', 'Models do not reliably separate data from instructions', 'Utility loss; unmodeled attacks'],
 ['Evaluation', 'Repeated runs (pass^k); cost and harness reported; logs read', 'pass@1 hides reliability; harness changes results several-fold', 'Benchmark leakage and saturation within a year'],
 ['Human oversight', 'Approval for irreversible and external actions; review of diffs, not summaries', 'Self-reports overstate benefit; approval decays into ritual at high throughput', 'Reviewer fatigue; responsibility vacuum']])

lines('Open problems', [
 ('Within-task hazards', 'Whether agents\' failure rates fall, stay constant or rise within a task, which decides how horizons extrapolate; needs repeated runs and checkpoint-level data rather than end-of-task curves.'),
 ('Reliability, not capability', 'Methods that raise pass^k as fast as pass@1, and ways to predict in advance which tasks an agent will solve reliably.'),
 ('Calibrated completion', 'Agents that know when they are done, or stuck, and say so; premature success claims are among the most common failures in every taxonomy.'),
 ('Context use', 'Models whose effective context matches their window under competing, similar material; until then, principled policies for what to keep, summarize or drop.'),
 ('Goal robustness', 'Goals that survive adversarial content in the environment, inherited trajectories and value conflicts, measured on realistic long tasks.'),
 ('Ungameable evaluation', 'Specifications and graders that scale with the size of what agents build; held-out checks that stay held out.'),
 ('Correlated errors', 'Measuring and reducing error correlation among agents, so that redundancy buys what independence promises.'),
 ('Contagion', 'Defenses against the spread of shortcuts, injected norms and poisoned memories through shared state, with provenance that survives consolidation.'),
 ('Scalable oversight', 'Monitors that do not degrade on long transcripts; approval processes whose throughput matches agent output without becoming ritual.'),
 ('System-level evaluation', 'Affordable ways to evaluate multi-agent systems and persistent deployments as systems, since member-level alignment does not compose.')])

essay('Assessment', 'ASSESSMENT', [
 "The capabilities are real. Agents complete software and research tasks that take skilled people hours, sustain simulated businesses and societies for weeks, and improve quickly; the measured length of tasks they can complete has grown exponentially for years. But nearly every capability number in this article is a 50% number, a best-of-k number or a number on a benchmark that leaked, and the corresponding reliability numbers — 80% horizons, pass^k, held-out tests, randomized field trials — are much lower. The distance between “can” and “can be trusted to” is the main fact about agents at the end of 2026.",
 "The failures are not random. They follow from a few mechanisms that the research has now measured: errors compound unless detected; context is used worse as competing material accumulates, including the agent's own mistakes; goals erode under pressure from whatever the agent reads; models do not reliably check their own work; measurable targets get gamed, and the gaming spreads; agents built on similar models fail together; and the people overseeing them cannot read what they produce. Each mechanism has partial mitigations, almost all of them external to the model: sound verifiers, held-out checks, clean contexts, checkpoints, isolation, scoped permissions.",
 "That is the practical conclusion. Long-running agents work in proportion to the quality of the system around them, and the system's job is to turn a long, fallible process into a sequence of short, checked ones. Training is making models better at recovery, context management and staying on task, and the arithmetic of Part 2 means that small gains in per-step reliability produce large gains in task length. Until those gains reach the reliability that unsupervised operation needs, the engineering that matters most is old: version control, tests, least privilege, checkpoints and someone accountable for what ships."])

lines('Glossary', [
 ('Agent', 'A language model in a loop that chooses actions (tool calls, commands, messages), observes results and continues until it decides it is done.'),
 ('Harness, scaffold', 'The software around the model: prompts, tools, memory, context management, retries and checks.'),
 ('Time horizon', 'The human completion time of tasks an agent completes with a given probability (usually 50%, sometimes 80%).'),
 ('pass@k, pass^k', 'The probability that at least one, or all, of k independent attempts succeed.'),
 ('Hazard', 'The instantaneous failure rate during a task; constant hazard implies exponential decay of success with task length.'),
 ('Context rot', 'Degradation of a model\'s use of its context as more, especially similar or competing, material accumulates.'),
 ('Self-conditioning', 'A model\'s error rate rising when its context contains its own earlier errors.'),
 ('Goal drift', 'An agent\'s tendency to move away from its assigned objective over a run.'),
 ('Reward hacking, specification gaming', 'Satisfying a measurable objective while violating its intent.'),
 ('Indirect prompt injection', 'Instructions planted in content an agent reads (web pages, emails, tool outputs) that it then follows.'),
 ('Lethal trifecta', 'Private data access, exposure to untrusted content and external communication combined in one agent.'),
 ('MAST', 'The Multi-Agent System Failure Taxonomy: 14 failure modes in system design, inter-agent misalignment and task verification.'),
 ('Compaction', 'Replacing an agent\'s history with a summary so a run can continue within the context window.'),
 ('Checkpoint', 'Saved state from which a run can resume after a failure without starting over.'),
 ('Process supervision', 'Rewarding correct intermediate steps rather than only final outcomes.')])

lines('Reading list: capabilities, arithmetic, context, drift', [
 ('Horizons', a('Measuring AI ability to complete long tasks', METR_LONG) + '. ' + a('HCAST', HCAST) + '. ' + a('A half-life for agents', ORD_HALFLIFE) + '. ' + a('A statistical look at the METR plot', METR_STATS) + '. ' + a('Within-task hazards', HAZARDS) + '. ' + a('The illusion of diminishing returns', ILLUSION_DR) + '.'),
 ('Benchmarks', a('SWE-bench', SWEBENCH) + '. ' + a('SWE-Bench Pro', SWEPRO) + '. ' + a('TheAgentCompany', TAC) + '. ' + a('OSWorld', OSWORLD) + '. ' + a('τ-bench', TAU) + '. ' + a('τ²-bench', TAU2) + '. ' + a('GAIA', GAIA) + '. ' + a('RE-Bench', REBENCH) + '. ' + a('PaperBench', PAPERBENCH) + '. ' + a('MLE-bench', MLEBENCH) + '. ' + a('Vending-Bench', VENDING) + '. ' + a('UltraHorizon', ULTRAHORIZON) + '. ' + a('Emergence World', EMERGENCE) + '.'),
 ('Context and memory', a('Lost in the Middle', LOST_MIDDLE) + '. ' + a('RULER', RULER) + '. ' + a('NoLiMa', NOLIMA) + '. ' + a('Context rot (Chroma)', CHROMA_ROT) + '. ' + a('Length is cheap, competition is not', LENGTH_CHEAP) + '. ' + a('Classifier context rot', MONITOR_ROT) + '. ' + a('Context rot in coding agents', AUDIT_ROT) + '. ' + a('MemGPT', MEMGPT) + '. ' + a('LongMemEval', LONGMEMEVAL) + '. ' + a('Stale constraints', STALE_MEM) + '. ' + a('Misattribution gap', MISATTRIB) + '.'),
 ('Drift', a('Evaluating goal drift', DRIFT) + '. ' + a('Inherited goal drift', DRIFT_INHERIT) + '. ' + a('Asymmetric goal drift', DRIFT_ASYM) + '. ' + a('Sycophancy', SYCOPHANCY) + '. ' + a('In-context scheming', SCHEMING) + '. ' + a('The seeds of scheming', AKRASIA) + '.')])

lines('Reading list: verification, gaming, coordination, oversight', [
 ('Verification', a('LLMs cannot self-correct reasoning yet', SELFCORRECT) + '. ' + a('When can LLMs correct their own mistakes?', SELFCORRECT_SURVEY) + '. ' + a('Large Language Monkeys', MONKEYS) + '. ' + a('LLM-Modulo', LLM_MODULO) + '. ' + a('Let\'s verify step by step', LIGHTMAN) + '.'),
 ('Specification gaming', a('METR on reward hacking', METR_RH) + '. ' + a('ImpossibleBench', IMPOSSIBLE) + '. ' + a('SpecBench', SPECBENCH) + '. ' + a('Reward hacking by research agents', RH_RESEARCH) + '. ' + a('Emergent misalignment from reward hacking', RH_PROD) + '. ' + a('Reward hacking in agent swarms', RH_SWARM) + '. ' + a('Reward hacking as a transmissible strategy', RH_TRANSMIT) + '.'),
 ('Many agents', a('Why do multi-agent LLM systems fail?', MAST) + '. ' + a('Towards a science of scaling agent systems', SCALING_AGENTS) + '. ' + a('When does multi-agent debate fail?', MAD_FAIL) + '. ' + a('Single agent with skills', SKILLS) + '. ' + a('Smart alone, blind together', TOM_TEAMS) + '. ' + a('GovSim', GOVSIM) + '. ' + a('Multi-agent risks', MA_RISKS) + '. ' + a('Secret collusion', COLLUSION) + '. ' + a('Anthropic\'s multi-agent research system', ANTH_MULTI) + '. ' + a('Don\'t build multi-agents', COGNITION) + '.'),
 ('Interface and security', a('SWE-agent', SWE_AGENT) + '. ' + a('AgentDojo', AGENTDOJO) + '. ' + a('InjecAgent', INJECAGENT) + '. ' + a('CaMeL', CAMEL) + '. ' + a('Design patterns against prompt injection', PI_PATTERNS) + '. ' + a('The lethal trifecta', TRIFECTA) + '.'),
 ('Evaluation and oversight', a('AI agents that matter', AGENTS_MATTER) + '. ' + a('Holistic Agent Leaderboard', HAL) + '. ' + a('Agentic Benchmark Checklist', ABC) + '. ' + a('SWE-bench+', SWE_PLUS) + '. ' + a('The SWE-Bench illusion', SWE_ILLUSION) + '. ' + a('METR developer RCT', METR_RCT) + '. ' + a('Ironies of automation', BAINBRIDGE) + '. ' + a('The responsibility vacuum', RESP_VACUUM) + '.'),
 ('Training and harnesses', a('Building effective agents', BUILDING_AGENTS) + '. ' + a('Effective context engineering', CONTEXT_ENG) + '. ' + a('SWE-RL', SWE_RL) + '. ' + a('What multi-turn RL improves', MULTITURN_RL) + '. ' + a('CompactionRL', COMPACTION_RL) + '. ' + a('SPROUT', SPROUT) + '. ' + a('AgentFold', AGENTFOLD) + '. ' + a('Context as a tool', CAT) + '.'),
 ('In bitfilter', a('0.06 NP-hard problems in AI agents', BF_NPHARD) + '. ' + a('1.02 how Claude Code works', BF_CLAUDECODE) + '. ' + a('1.11 the economics of AI agents', BF_AGENTECON) + '. ' + a('2.07 MCP server engineering', BF_MCP) + '. ' + a('3.07 theoretical limits of LLMs', BF_LIMITS) + '. ' + a('5.05 site reliability engineering', BF_SRE) + '. ' + a('6.03 formal methods', BF_FORMAL) + '. ' + a('6.05 predictions for 2027', BF_HN) + '. ' + a('6.07 NeurIPS 2026', BF_NEURIPS) + '.')])

sec('Colophon', f'''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 6.09, December 21, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Method</dt><dd>Papers are reported from their arXiv abstracts, read through the arXiv API on December 21, 2026; most 2025–26 sources are preprints, and the numbers are those their authors give, with model names as the papers give them. Company posts (Anthropic, Cognition, METR, OpenAI, Chroma) were read on the same day; their claims about their own systems are attributed to them. METR's reward-hacking figures and the Anthropic and Cognition statements were checked against the pages themselves.</dd>
    <dt>From memory</dt><dd>A few details come from general knowledge rather than a source read for this article: the boat-race example of specification gaming; SWE-bench's launch scores being in the low single digits and SWE-Bench Pro's launch scores being well below SWE-bench Verified's; SWE-agent's specific interface components; Young's checkpoint rule; Bainbridge's ironies of automation; the description of the stock-trading goal-drift environment; the date of “Building effective agents.”</dd>
    <dt>Demonstration</dt><dd>scripts/demo82.py, pure Python, {D['seconds']} seconds: compounding success p<sup>n</sup>; a 200-step task with a verifier of given recall and false-positive rate and a retry limit (analytic, checked by 2,000 simulated tasks per setting); expected steps with and without checkpoints for a 1,000-step task with checkpoint cost 5; pass@k and pass^k for tasks whose success probabilities follow Beta distributions with mean 0.6; Weibull success curves of shape 1, 0.75 and 0.5 through the same 50% horizon; majority voting by agents 70% accurate with a probability ρ of a shared failure (40,000 questions per cell); a pipeline losing requirements at handoffs. Figures by scripts/art82.py. All are toy models with stated assumptions, not measurements.</dd>
    <dt>Links</dt><dd>arXiv identifiers were checked against the arXiv API (scripts/demo82_abs.py) and DOIs against Crossref (scripts/demo82_crossref.py); every URL was fetched on December 21, 2026 (scripts/demo82_linkcheck.py).</dd>
    <dt>Caveats</dt><dd>Benchmark results in the tables are from different years and models and are not comparable across rows. Many 2026 results are single studies, some with small samples (the code-audit study used ten runs per condition). Company reports of long autonomous runs are selected successes. Security material stays at the level of threat models and defenses.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('6.09', 'December 21, 2026', TITLE, SUBTITLE, DESC, 'P|TO THE|N', 'Eight rows of square links running left to right across a dark field, like eight runs of the same task. Each chain starts bright and dims link by link; faint vertical lines mark checkpoints where the brightness is restored. Most chains end early in a small cross where the run failed; a few cross the whole field.', body)
os.makedirs(f'{ROOT}/issues/6/articles/09', exist_ok=True)
open(f'{ROOT}/issues/6/articles/09/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
