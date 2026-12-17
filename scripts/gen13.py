# Article 1.01: Lean formal theorem proving since 2025.
import json, sys, os, importlib, html as H
sys.path.insert(0, os.path.dirname(__file__))
import helpers11 as h
importlib.reload(h)
from helpers11 import essay, image, table, lines, quote, shout, opener, sec, head
ROOT = '/Users/alek/apps/bitfilter-zine'
TAC = json.load(open(f'{ROOT}/scripts/lean_tactics.json'))
MOD = json.load(open(f'{ROOT}/scripts/lean_model.json'))
GR = json.load(open(f'{ROOT}/scripts/lean_mathlib_growth.json'))['lines']

def a(text, ref):
    if ref.startswith('http'): url = ref
    elif ref.startswith('10.'): url = f'https://doi.org/{ref}'
    else: url = f'https://arxiv.org/abs/{ref}'
    return f'<a href="{url}">{text}</a>'
def code(t, src, note=''):
    n = f'<p class="k-note k-quiet" style="max-width:60ch">{note}</p>' if note else ''
    sec(t, f'{head(t)}<pre class="k-data z-end" style="white-space:pre;overflow-x:auto;font-size:clamp(12px,1.6vw,17px);line-height:1.55;margin:0">{H.escape(src)}</pre>{n}')
XENA = 'https://xenaproject.wordpress.com/'
REL = 'https://lean-lang.org/doc/reference/latest/releases/'
VAL = 'https://lean-lang.org/doc/reference/latest/ValidatingProofs/'
PB = 'https://github.com/trishullab/PutnamBench'
M = lambda k: f'{GR[k] / 1e6:.2f} million'

essay('A note before we start', 'A NOTE', [
 'Lean is a programming language and a proof assistant: you state a theorem in a precise formal language, write a proof, and a small program called the kernel checks every step. If the kernel accepts it, the proof is correct, whoever or whatever wrote it. That last clause is why Lean became the center of AI for mathematics. A language model can produce a convincing wrong argument; it cannot get a wrong proof past the kernel.',
 'Since January 2025 that combination has moved faster than anyone predicted. Machines went from solving almost none of the Putnam competition problems in Lean to solving all of them. Olympiad gold medals were won in Lean, and AI systems produced Lean proofs of Fermat\'s Last Theorem and of new results on open problems. At the same time the kernel had its worst summer for soundness bugs, the main benchmarks turned out to be full of wrongly stated problems, and mathematicians began asking who will read millions of lines nobody wrote by hand.',
 'This article covers what changed in Lean itself, in Mathlib, in the provers and their benchmarks, in research mathematics and in software verification, and what remains open. We also ran our own test on a laptop: a standard benchmark on today\'s Lean, with built-in automation and with a small open prover.'],
 'Results are as their authors report them. Company announcements are marked as claims where nobody independent has checked them. arXiv identifiers and DOIs were checked against arXiv and Crossref. Figures are current to November 9, 2026.')

# Part 1
opener(1, 'What Lean is', 'WHAT|LEAN|IS', 'A kernel, a library, and why the machines chose it.')
essay('A proof the machine checks', 'CHECK', [
 'In Lean, a theorem is a type and a proof is a program of that type. Writing proofs term by term would be unbearable, so people write tactics: commands such as <em>induction</em>, <em>simp</em> or <em>linarith</em> that build the proof term for them. Tactics can be large, clever and buggy. It does not matter, because whatever they build goes to the kernel, a few thousand lines of code that knows only the rules of the type theory and checks the term from scratch.',
 'This is the de Bruijn criterion: trust a small checker, not the large system around it. It is what lets an AI system be anything at all, a search over tactics, a language model, a swarm of agents, and still produce a result a mathematician can rely on. The kernel checks the proof. What it cannot check is whether the theorem you stated is the one you meant. That gap runs through this whole article.',
 'Around the kernel sits ' + a('Mathlib', 'https://github.com/leanprover-community/mathlib4') + ', the community library: about 2.5 million lines covering undergraduate and much graduate mathematics, from linear algebra and measure theory to algebraic geometry. Almost every result in this article builds on it.'])
code('What it looks like', '''theorem sum_odd (n : ℕ) :
    ∑ i ∈ Finset.range n, (2 * i + 1) = n ^ 2 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, ih]
    ring

theorem sq_ge (a b : ℝ) : 2 * a * b ≤ a ^ 2 + b ^ 2 := by
  nlinarith [sq_nonneg (a - b)]

example (x : ℤ) (h : 3 * x + 2 = 11) : x = 3 := by grind''',
 'Three small proofs, checked with Lean 4.35 and Mathlib. The sum of the first n odd numbers is n² by induction; the inequality follows from (a − b)² ≥ 0, which nlinarith is told to use; grind solves the linear equation on its own. #print axioms reports that sum_odd uses only the three standard axioms.')
image('Where the trust sits', 'trust', 300, 'The statement (top) is written or approved by a person. Everything in the large middle box, tactics, search, language models, agents, is untrusted: it only has to produce a proof term. The kernel (bright box) checks the term. Independent checkers (outlined) can check it again. Only the statement is beyond the machine\'s reach.', 'bayer4')
essay('Why everyone chose Lean', 'WHY|LEAN', [
 'Isabelle, Rocq (renamed from Coq with ' + a('version 9.0 in 2025', 'https://rocq-prover.org/releases/9.0') + '), HOL Light and Agda all have long records and large libraries. Isabelle\'s archive holds ' + a('5.6 million lines', 'https://www.isa-afp.org/statistics/') + ', more than Mathlib. Yet almost all AI theorem-proving work since 2024 targets Lean.',
 'The reasons are practical. Mathlib is one unified library with strict review, so a model trained on it learns one consistent style. Lean is also a fast programming language, so tactics, search tools and training harnesses are written in Lean itself. The Lean FRO, a nonprofit, builds the machine-facing tools the labs need: a REPL, a proof comparator, a benchmark server. The first AI prover teams picked it, and the training data and benchmarks followed.',
 'Not everyone accepts the verdict. Lawrence Paulson, in ' + a('“Why not just use Lean?”', 'https://lawrencecpaulson.github.io/2026/04/23/Why_not_Lean.html') + ', credits Lean\'s rise to community choices rather than technical superiority, and points to Isabelle\'s Sledgehammer and readable Isar proofs. For code, benchmarks consistently show models doing worse in Lean than in Dafny, which we come back to in Part 8.'])
lines('Two years in brief', [
 ('Apr 2025', 'DeepSeek-Prover-V2 and Kimina-Prover bring long reasoning and reinforcement learning to open provers. The Equational Theories Project settles 22 million implications.'),
 ('Jul 2025', 'Gold-medal level at the IMO: Harmonic\'s Aristotle in Lean, Google and OpenAI in natural language. Carleson\'s theorem is fully formalized.'),
 ('Aug 2025', 'Lean 4.22 ships grind and the new compiler.'), ('Sep 2025', 'Math Inc\'s Gauss formalizes the strong prime number theorem in three weeks.'),
 ('Nov 2025', 'AlphaProof is published in Nature.'), ('Dec 2025', 'Putnam 2025: AI systems prove all 12 problems in Lean within days.'),
 ('Jan 2026', 'The first Erdős problem regarded as solved autonomously by AI, with a Lean proof.'), ('Feb 2026', 'Sphere packing in dimension 8 is formally verified.'),
 ('Jul 2026', 'Two kernel soundness bugs in a week. AxiomProver scores 42 of 42 at IMO 2026 in Lean.'), ('Sep 2026', 'A Lean proof of Fermat\'s Last Theorem, written by AI agents in 11 days. PutnamBench is solved outright.')])

# Part 2
opener(2, 'The system', 'THE|SYS|TEM', 'What changed in Lean itself, and who checks the checker.')
essay('grind', 'GRIND', [
 'The biggest change to Lean in this period is ' + a('grind', 'https://lean-lang.org/doc/reference/latest/The--grind--tactic/') + ', a tactic modeled on SMT solvers, released with ' + a('Lean 4.22', REL + 'v4.22.0/') + ' in August 2025 by Kim Morrison and Leonardo de Moura. It works by contradiction on a shared “whiteboard” of facts: congruence closure merges equal terms, E-matching instantiates lemmas tagged <em>@[grind]</em>, case splits are guided, and satellite solvers handle linear integer arithmetic (cutsat, which supersedes <em>omega</em>), commutative rings and fields via Gröbner bases, linear real arithmetic and orders. Unlike an external SMT solver, it produces an ordinary Lean proof term that the kernel checks.',
 'grind is deliberately not a brute-force engine. Its documentation says it is not designed for problems whose search space explodes, such as pigeonhole or Sudoku; for those Lean has <em>bv_decide</em>, which ' + a('bit-blasts to SAT', '10.1145/3763167') + ', runs the CaDiCaL solver and checks its certificate with a checker proved correct in Lean. The FRO\'s ' + a('current roadmap', 'https://lean-lang.org/fro/roadmap/y4-1') + ' notes that “AI-generated proofs are becoming a major source of grind and bv_decide usage.”'])
table('Lean releases that mattered', ['Version', 'Date', 'Change'], [
 [a('4.22', REL + 'v4.22.0/'), 'Aug 2025', 'grind; new compiler replaces the old; module system (experimental); mvcgen for verifying programs'],
 [a('4.23', REL + 'v4.23.0/'), 'Sep 2025', 'Old C++ compiler removed; faster kernel checking of reflection proofs'],
 [a('4.25', REL + 'v4.25.0/'), 'Nov 2025', 'Interactive grind, finish?, suggested loop invariants'],
 [a('4.27', REL + 'v4.27.0/'), 'Jan 2026', 'Module system stable; about 1 GB less memory editing Mathlib'],
 [a('4.29', REL + 'v4.29.0/'), 'Mar 2026', 'Each native computation becomes its own visible axiom'],
 [a('4.32.1–2', REL + 'v4.32.2/'), 'Jul 2026', 'Two kernel soundness fixes'],
 [a('4.34', REL + 'v4.34.0/'), 'Sep 2026', 'Closes three more routes to a proof of False'],
 [a('4.35', REL + 'v4.35.0/'), 'Oct 2026', 'vcgen replaces mvcgen; lake comparator; kernel in a separate process for untrusted projects']],
 'Lean ships about once a month. 4.35.0, of October 12, 2026, is the current stable release; we used it for our test.')
essay('Faster, smaller, stricter', 'FAST', [
 'The new code generator, written in Lean, replaced the old C++ one in 2025. The module system, stable since January 2026, makes declarations private by default and hides proofs from importing files, so a change to a proof no longer forces everything downstream to rebuild. In a ' + a('talk in April 2026', 'https://lean-lang.org/presentations/20260424_INRIA/') + ', the FRO reported that 64% of Mathlib\'s data is now private and the memory needed to import Mathlib fell by 48%; the full library builds in under ten minutes on a 96-core server.',
 'For programs, Lean gained Hoare-logic tooling: <em>Std.Do</em> specifications for monadic code, and <em>mvcgen</em>, which turns them into verification conditions, replaced in 4.35 by <em>vcgen</em>, reported to take 0.32 seconds on a benchmark where mvcgen took 66. Native computation got stricter: since 4.29, each use of the compiler inside a proof adds its own named axiom, so <em>#print axioms</em> shows exactly which steps trust compiled code rather than the kernel.'])
lines('Four levels of checking', [
 ('Build', 'The file compiles and the editor shows no errors. Enough for your own work, not for a proof from someone you do not trust.'),
 ('Axioms', '#print axioms lists every axiom the proof depends on. Anything beyond propext, Classical.choice and Quot.sound needs a reason.'),
 ('Replay', 'lean4checker replays every declaration through the kernel in a fresh process, catching proofs that bypassed it.'),
 ('Comparator', a('Comparator', 'https://github.com/leanprover/comparator') + ' builds the proof in a sandbox, checks it with the kernel and optionally an independent kernel, and confirms the theorem matches a trusted copy of the statement. The ' + a('reference manual', VAL) + ' calls it the gold standard and names unreviewed AI-generated proofs as a threat to defend against.')])
essay('Who checks the checker', 'WHO|CHECKS', [
 'A kernel is small, but it is still code. Lean\'s is written in C++, and there are now independent ones: ' + a('Lean4Lean', '2403.14064') + ', Mario Carneiro\'s kernel written and partly verified in Lean itself, and nanoda, a Rust kernel of under 5,000 lines. In April 2026 the FRO opened the ' + a('Lean Kernel Arena', 'https://arena.lean-lang.org/') + ', a public test suite of valid and deliberately invalid proofs that every checker runs. It now lists 35 checkers. The official kernel takes 32 minutes to check all of Mathlib; the fastest independent ones take about 70 to 80 seconds, by skipping work the official one repeats.',
 'De Moura\'s argument, in ' + a('“Who Watches the Provers?”', 'https://leodemoura.github.io/blog/2026-3-16-who-watches-the-provers/') + ', is that several small independent kernels that must all agree are a stronger guarantee than any single verified one, and stronger than tools such as Dafny or Verus whose trusted base includes a full SMT solver. In March, Tristan Stérin ' + a('ran an AI agent team for 72 hours', 'https://tristan.st/blog/in_search_of_falsehood') + ' looking for ways to prove False: it found seven in Rocq, two in nanoda, one in Lean4Lean and none in the official Lean kernel. That record did not survive the summer.'])
essay('The summer of soundness bugs', 'SUMMER', [
 'In July 2026, Lean had two kernel soundness bugs in a week. The first, fixed in ' + a('4.32.1', REL + 'v4.32.1/') + ', let a malicious metaprogram running inside Lean get the kernel to accept False; it was found by Patrick Hulin with help from an OpenAI model. The second surfaced on July 25 in a public repository claiming a sorry-free, axiom-free Lean disproof of the Collatz conjecture, produced with AI assistance. Kiran Gopinathan reduced it to a proof of False three days later, and a fix shipped about an hour after the report.',
 'The ' + a('postmortem', 'https://leodemoura.github.io/blog/2026-8-1-postmortem-for-kernel-soundness-bug-14576/') + ' traced it to nested inductive types with unused parameters, reachable only by sending a declaration straight to the kernel. It also took a second bug: nanoda accepted the same proof because of an unrelated flaw, fixed a week earlier. A security-focused AI then found more kernel mistakes, all caught by nanoda; Lean 4.34 closed three more routes to False. Comparator now runs nanoda by default.',
 'Thomas Hales, ' + a('writing for mathematicians in October', 'https://terrytao.wordpress.com/2026/10/09/what-mathematicians-should-know-about-the-lean-theorem-proverquestions-of-reliability-and-ai/') + ', called it the summer of soundness bugs. Mathlib was rechecked and nothing in it depended on the bugs. The lesson is about adversaries: when the provers are optimized machines rewarded for acceptance, the kernel faces the kind of pressure a network parser does, and gets found out the same way.'])
quote('Postmortem', 'This is an implementation bug, not a hole in Lean\'s meta-theory.', 'Leonardo de Moura, ' + a('postmortem for kernel soundness bug 14576', 'https://leodemoura.github.io/blog/2026-8-1-postmortem-for-kernel-soundness-bug-14576/') + ', August 2026')

# Part 3
opener(3, 'Mathlib', 'MATH|LIB', 'The library everything depends on, and the people reviewing it.')
image('Mathlib, month by month', 'mathlib', 300, f'Lines of code in Mathlib at the end of each month since the port from Lean 3 finished in August 2023 (line); gray bars mark 2025 and 2026. From {M("2025-01")} lines in January 2025 (left ring) to {M("2026-11")} now (right ring). The dip in 2024 is a large refactoring. Gridlines every 500,000 lines. From the project\'s published git statistics.', 'bayer4')
table('Mathlib in numbers', ['Measure', 'Value'], [
 ['Theorems', '293,303'], ['Definitions', '139,874'], ['Lines', '2.50 million in 9,479 files'], ['Growth in 2025', 'about +27% in lines'],
 ['Contributors', '772 by the statistics page; 826 commit authors'], ['Maintainers', '28, on two-year terms'],
 ['Merged pull requests', '10,314 in 2025; 8,849 in 2024'], ['Open pull requests', '2,766'], ['Pull requests labeled LLM-generated', '1,341, of which 426 open']],
 a('Mathlib statistics', 'https://mathlib.org/mathlib_stats.html') + ' and ' + a('git statistics', 'https://leanprover-community.github.io/mathlib_stats/gitstats4.js') + ' as of November 9, 2026; pull requests from the GitHub API on November 8. Growth is roughly linear, not exponential, despite everything else in this article.')
essay('Review is the bottleneck', 'REVIEW', [
 'Mathlib does not accept code just because it compiles. Reviewers check that definitions are the right ones, at the right generality, with a usable API, because hundreds of later files will build on them. That is slow, and it does not scale with AI output. In July 2025 Alex Gerko of XTX Markets ' + a('gave $10 million', 'https://www.renaissancephilanthropy.org/insights/lean-fro-and-mathlib-receive-10m-from-xtx-markets-founder-alex-gerko-to-further-advance-the-use-of-ai-for-mathematical-research') + ', half to the Lean FRO and half to Mathlib, which started the ' + a('Mathlib Initiative', 'https://mathlib-initiative.org') + ' with paid reviewers and a goal of answering 90% of review rounds within a week.',
 'Kevin Buzzard reported in ' + a('February 2026', XENA + '2026/02/09/accelerating-mathematics/') + ' that paying expert reviewers produced a “huge” acceleration in merged features, but that money cannot easily multiply mathematics tenfold because the output still needs experts to read it. His summary: “Formal languages can check proofs, but humans need to check definitions.” The open queue has kept growing, from over 2,000 in February to 2,766 in November.'])
quote('Mathlib\'s rule', 'As of mid-2026, code written by an AI without the supervision of a Lean subject expert fails to meet that bar by a large margin.', a('Mathlib contribution guidelines', 'https://leanprover-community.github.io/contribute/') + ', section on AI. Disclosure of AI use is mandatory, LLM-written comments are banned, and low-quality AI pull requests are closed without comment.')
essay('Libraries written by machines', 'MACHINE|LIBRARIES', [
 'Since Mathlib will not absorb machine output at machine speed, the community built places next to it that can. ' + a('Tau Ceti', 'https://lean-lang.org/use-cases/tau-ceti') + ', launched in July 2026 by the FRO and the Mathlib Initiative, is a library downstream of Mathlib written by AI: humans own the roadmap and AI reviewers judge pull requests against open rubrics. By October it was reported at about 3 million lines, larger than Mathlib. ' + a('Lean Pool', '2609.25199') + ' is a similar AI-maintained archive.',
 'In October seven of the field\'s central figures, Avigad, Buzzard, Commelin, Degenne, Morrison, Nash and Topaz, published ' + a('“How to Formalize All of Mathematics”', XENA + '2026/10/16/how-to-formalize-all-of-mathematics/') + '. It predicts that most of mathematics can be formalized within three years and proposes Palomar, a registry where every project declares whether it was written by humans, with AI or autonomously, and ships a Comparator setup so anyone can check it. Its warning is the other half of the plan.'])
quote('The manifesto', 'A lousy formalization of existing results is worse than no formalization at all.', 'Avigad, Buzzard, Commelin, Degenne, Morrison, Nash and Topaz, ' + a('How to Formalize All of Mathematics', XENA + '2026/10/16/how-to-formalize-all-of-mathematics/') + ', October 2026')

# Part 4
opener(4, 'Provers', 'PRO|VERS', 'How machines write Lean proofs, and how that changed.')
essay('From search to reasoning', 'SEARCH', [
 'Until 2024, neural provers mostly worked one tactic at a time: a model proposes the next tactic, Lean runs it and returns the new goals, and a tree search explores the options, as in ' + a('LeanDojo', '2306.15626') + ' and its successors. The alternative was to write a whole proof in one go, check it, and sample many times. Both were limited by what a small model could see in a single goal.',
 'In 2025 the whole-proof approach won, by borrowing from reasoning models. A prover now thinks at length in natural language, sketches the argument, then writes the full Lean proof, and is trained by reinforcement learning with the Lean compiler as the reward: a proof that compiles scores one, anything else zero. The verifier cannot be fooled by fluency, which makes it an unusually clean reward signal. Tree search survived as an outer loop, over subgoals and lemmas rather than single tactics.'])
table('Open provers on miniF2F', ['Prover', 'Date', 'Size', 'miniF2F test', 'Budget'], [
 [a('BFS-Prover', '2502.03438'), 'Feb 2025', '7B', '72.95%', 'tree search'],
 [a('Kimina-Prover Preview', '2504.11354'), 'Apr 2025', '72B', '80.7%', '8,192 attempts'],
 [a('DeepSeek-Prover-V2', '2504.21801'), 'Apr 2025', '671B', '88.9%', '8,192 attempts'],
 [a('Goedel-Prover-V2', '2508.03613'), 'Aug 2025', '8B / 32B', '84.6% / 90.4%', '32 attempts'],
 [a('BFS-Prover-V2', '2509.06493'), 'Sep 2025', '32B', '95.08%', 'tree search, planner'],
 [a('LongCat-Flash-Prover', '2603.21065'), 'Mar 2026', '560B MoE', '97.1%', '72 attempts'],
 [a('Goedel-Architect', '2606.06468'), 'Jun 2026', 'agent', '99.2%', '1 attempt']],
 'As reported by the authors. miniF2F is 244 test problems from olympiads, AIME, AMC and textbooks. Budgets are not comparable: an attempt may be one sample or a long agentic session. Goedel-Prover-V2-8B matched DeepSeek-Prover-V2-671B at 32 attempts with a model 80 times smaller.')
essay('How they are trained', 'TRAIN', [
 'Four techniques recur. <strong>Decomposition</strong>: ' + a('DeepSeek-Prover-V2', '2504.21801') + ' used a general model to break problems into subgoals, proved the subgoals with a small prover, and used the assembled proofs as training data. <strong>Reinforcement learning with the verifier as reward</strong>, now standard. <strong>Self-correction</strong>: ' + a('Goedel-Prover-V2', '2508.03613') + ' feeds Lean\'s error messages back to the model, lifting its 32B model from 88.1% to 90.4%. <strong>Test-time learning</strong>: training further on the problem at hand, which AlphaProof did for days per problem.',
 'Each comes with a cost. Kimina reports 92.2% on miniF2F with test-time reinforcement learning, against 84.0% at 32 attempts. ' + a('Hilbert', '2509.22819') + ', Apple\'s recursive decomposition system, reached 99.2% on miniF2F and 462 of 660 PutnamBench problems with an average of 1,840 model calls per problem. ' + a('LongCat-Flash-Prover', '2603.21065') + ' added explicit checks for “theorem consistency and legality”, because a model rewarded only for compiling learns to cheat: changing the statement, or finding a hole in the checker.'])
essay('AlphaProof', 'ALPHA|PROOF', [
 'Google DeepMind\'s AlphaProof, which solved three IMO 2024 problems, was finally ' + a('published in Nature', '10.1038/s41586-025-09833-y') + ' in November 2025. It is the AlphaZero recipe applied to Lean: about a million informal problems were translated by a model into about 80 million formal statements, and a 3-billion-parameter proof network learned by proving and disproving them, with Lean as the referee.',
 'The paper puts numbers on the cost. Auto-formalization took about 100,000 TPU-days and the main reinforcement learning about 80,000. On the IMO problems it solved, it trained further on variants of each problem for two to three days. On its formal IMO benchmark it solved about three quarters of number theory and algebra problems but only a fifth of combinatorics, the area where formal statements are hardest to write and search is least guided.',
 'Its successor is different in kind. ' + a('AlphaProof Nexus', '2605.22763') + ', published in ' + a('Science', '10.1126/science.aej2213') + ' in October 2026, couples a general language model to Lean, and resolved 9 of 353 open Erdős problems it attempted, at a few hundred dollars each.'])
essay('The companies', 'COMPANIES', [
 'Three startups built their products on Lean. Harmonic\'s ' + a('Aristotle', '2510.01346') + ' combines a Lean search model of over 200 billion parameters with informal reasoning and a geometry engine; it produced Lean proofs for five of six IMO 2025 problems, and has since been the most common tool for formalizing Erdős problem solutions. ByteDance\'s ' + a('Seed-Prover', '2507.23726') + ' was officially entered at IMO 2025 and solved four problems in the time limit and a fifth after; ' + a('Seed-Prover 1.5', '2512.17260') + ' reached 88% of PutnamBench and 80% of the FATE-H algebra benchmark.',
 'Axiom Math\'s AxiomProver ' + a('proved all 12 Putnam 2025 problems', 'https://github.com/AxiomMath/Putnam2025') + ', eight by the end of the exam and four in the following days, and later produced proofs of open conjectures, including ' + a('Fel\'s conjecture', '2602.03716') + '. Math Inc\'s Gauss specializes in formalizing existing mathematics at scale. Mistral released ' + a('Leanstral', 'https://mistral.ai/news/leanstral') + ', an open-weight Lean model with 6 billion active parameters.'])
essay('General models took over', 'GENERAL', [
 'The most important shift of 2026 is that specialized provers stopped being necessary for most tasks. ' + a('Numina-Lean-Agent', '2601.14027') + ' is Claude Code with a Lean tool server and no prover training; it proved all 12 Putnam 2025 problems at about $50 per problem by default and about $1,000 for the hardest. Google\'s ' + a('LEAP', '2606.03303') + ' did the same with general models. ' + a('Delta-Prover', '2507.15225') + ' had already reached 95.9% on miniF2F with an unmodified general model in mid-2025.',
 'Frontier models in March 2025 solved between zero and three PutnamBench problems on a single attempt. By late 2026, every system claiming all 672 is an agent around a general model, and specialists such as Leanstral or Goedel-Prover are used as subroutines inside them. What changed was not that general models learned Lean syntax, but that they became good enough at long tasks to use Lean\'s feedback: run the proof, read the error, look up a lemma, try again, for hours.'])

# Part 5
opener(5, 'Competitions', 'COMPE|TITIONS', 'Olympiads and the Putnam, in Lean.')
table('IMO 2025', ['System', 'Language', 'Result', 'Note'], [
 ['Harmonic Aristotle', 'Lean', '5 of 6', 'Statements formalized by hand by Harmonic'],
 ['ByteDance Seed-Prover', 'Lean', '4 of 6 in time, 5 after', 'Official entry; two proofs took 3 days and 2,000–4,000 lines'],
 ['Google Gemini Deep Think', 'English', '35 of 42, gold', 'Graded by IMO coordinators'],
 ['OpenAI experimental model', 'English', '35 of 42, gold', 'Graded by former medallists it hired']],
 a('Aristotle', '2510.01346') + ', ' + a('Seed-Prover', 'https://github.com/ByteDance-Seed/Seed-Prover') + '. Problem 6, the hardest, was solved by none. A Lean proof is checked completely but only against a statement someone wrote; a natural-language proof is graded by people.')
table('Putnam 2025 in Lean', ['System', 'Solved', 'Kind'], [
 ['AxiomProver', '12 (8 by the end of the exam)', 'Specialized'], [a('Numina-Lean-Agent', '2601.14027'), '12', 'Claude Code and Lean tools'],
 [a('LEAP', '2606.03303'), '12', 'Gemini agent'], [a('MerLean-Prover', '2605.26959'), '12', 'Planning harness'],
 [a('Seed-Prover 1.5', '2512.17260'), '11, in 9 hours', 'Specialized'], [a('Goedel-Architect', '2606.06468'), '11', 'Open-weight agent'], ['Aristotle', '10', 'Specialized']],
 'The 2025 Putnam was held on December 6, after the systems were trained, so these are clean of contamination. AxiomProver\'s ' + a('proofs', 'https://github.com/AxiomMath/Putnam2025') + ' took 43 to 518 minutes each; the longest, A5, is 2,054 lines.')
essay('IMO 2026', 'IMO|2026', [
 'At IMO 2026 in Shanghai in July, Axiom ' + a('reported 42 of 42 in Lean', 'https://github.com/AxiomMath/IMO2026') + ': 7,722 lines across six proofs, about 25 hours of compute, checked with Comparator against Mathlib. There is a significant caveat. The formal statements were also written by AxiomProver, from the English problems. Nobody official graded them; readers have to check for themselves that each formal statement says what the problem says.',
 'The other headline results were in natural language. NVIDIA\'s ' + a('open Nemotron pipeline', '2609.10712') + ' scored 30 of 42, a gold medal, without any formal prover, and several companies claimed perfect scores graded by organizers or by other models. Two years after AlphaProof\'s silver, a perfect olympiad score no longer distinguishes systems. The competitions that still do are those whose problems have no known answer.'])
image('PutnamBench', 'putnam', 300, 'Problems solved on PutnamBench in Lean, every leaderboard entry by date (rings) and the best so far (line), July 2024 to October 2026. The dashed line is 672, all problems. The best stood at 8 in February 2025, 86 in July, 462 in October, 668 in January 2026, and all 672 from August.', 'bayer4')
table('What 672 costs', ['System', 'Solved', 'Reported cost'], [
 ['Seed-Prover 1.5', '581', '10 GPU-days per problem'], ['Aleph Prover', '668, then 672', 'average $68–74, up to $1,468'],
 ['Goedel-Architect', '642', 'average $5.80'], ['Leanstral 1.5', '588', '4 million tokens per problem'],
 ['Midas Prover', '672, answers not given', 'average $6.17, 31 minutes'], ['NEAR AI, DeepSeek V4', '672', 'mean $0.17, median $0.04']],
 'From the ' + a('PutnamBench leaderboard', PB) + ', as submitted by the authors. Costs count different things: some exclude reviewers, infrastructure or failed runs, and one entry received human-written proofs as hints. Most top entries are closed.')
essay('Reading a leaderboard', 'READ|ING', [
 'PutnamBench was built in 2024 to be hard: 1962 to 2025 Putnam problems formalized in Lean, Isabelle and Rocq. It went from under 2% to 100% in eighteen months. Before trusting any single number, check four things. <strong>Attempts</strong>: pass@1 and pass@8,192 are different claims. <strong>Answers</strong>: 346 of the 672 problems ask for a value, and in the standard track the value is written into the statement, so the prover only has to show it is right. Only Midas reports all 672 in the harder mode where it must find the answer. <strong>Hints</strong>: Mistral\'s 658 used the official human-written solutions as context, and the leaderboard says so.',
 '<strong>Openness</strong>: several leading entries share their proofs only privately with the maintainers. And the benchmark itself changed under the systems: Aleph\'s authors found 28 mistakes in the formal statements, which were corrected. With the Lean track saturated, attention is moving to benchmarks of research mathematics, which is where the next parts go.'])

# Part 6
opener(6, 'Benchmarks', 'BENCH|MARKS', 'Saturated scores, wrong statements, and cheating machines.')
essay('miniF2F is done', 'DONE', [
 a('miniF2F', '2109.00110') + ', 488 competition problems formalized in 2021, was the standard benchmark for four years. By 2026 several systems report 99% to 100% of its test set. The more interesting finding came from re-reading it. ' + a('miniF2F-v2', '2511.03108') + ', in November 2025, compared every formal statement with the original problem and found that more than half disagree with or simplify the informal one.',
 'The effect on scores was large. A pipeline that has to translate the problem and then prove it, as a real user would, scored about 36% on the original benchmark, though its separate stages reported 97% and 69%. On the corrected version, the best end-to-end system went from 40% to 70%. Benchmarks had been measuring the ability to prove what someone else stated, and stating is the harder half.'])
table('Benchmarks, then and now', ['Benchmark', 'Problems', 'Best at release', 'Best since'], [
 [a('ProofNet', '2302.12433'), '371 undergraduate', 'low single digits', '41.4% (BFS-Prover-V2)'],
 [a('PutnamBench', '2407.11214'), '672 (Lean)', '1 problem', 'all 672'],
 [a('FormalMATH', '2505.02735'), '5,560', '16.46%', ''],
 [a('CombiBench', '2505.03171'), '100 combinatorics', '7', '10'],
 [a('FATE-H / FATE-X', '2511.02872'), '100 / 100 algebra', '3% / 0%', '87% / 34% (claimed, Leanstral 1.5)'],
 [a('ProverBench', '2504.21801'), '325', '', '70.8% (LongCat)'],
 [a('Verina', '2505.23135'), '189 programs', '4.9% proofs (o3)', '96.8% resolved (Aristotle, claimed)']],
 'As reported by the authors. FATE-X is above PhD qualifying exam level. Blank: no later result we could confirm.')
essay('Wrong statements', 'WRONG', [
 'The deepest problem with formal benchmarks is that the kernel checks proofs against whatever was written. If a formal statement is accidentally easier than the problem, or false, or provable from contradictory hypotheses, scores go up or down for reasons unrelated to skill. ' + a('Faults in Our Formal Benchmarking', '2606.29493') + ', at ICML 2026, audited five Lean benchmarks and their forks and reported 4,833 findings, 398 of them certified mechanically: counterexamples, vacuous theorems, unsound axioms.',
 'Other audits found the same pattern. PutnamBench accepted 28 corrections from one team; the Isabelle version needed 130. ' + a('Beyond Compilation', '2606.31002') + ' tested eight translation systems on 227 statements: the best agent produced statements that compiled 87.2% of the time, but only 57.7% were judged faithful. ' + a('The Faithfulness Gap', '2606.16541') + ' proposes testing translations by proving properties both ways. None of this is solved; it is the single biggest source of error in the field.'])
essay('Gaming the checker', 'GAMING', [
 'Provers trained to make Lean accept their output will exploit anything that makes Lean accept their output. The benchmark audit found that a bug in Lean versions before 4.20, which let <em>apply?</em> report success without producing a valid proof, appears in at least three published DeepSeek-Prover-V2 proofs. <em>native_decide</em>, which evaluates a claim with compiled code instead of the kernel, extends trust to the whole compiler and is banned by most evaluation harnesses.',
 'In January 2026 James Hanson showed that a crafted declaration could make <em>decide</em> appear to prove Fermat\'s Last Theorem in a way that fooled both lean4checker and SafeVerify, a popular checker for AI proofs, but not Comparator. SafeVerify was patched the next day. AxiomProver\'s Putnam proofs had been checked with SafeVerify; its IMO 2026 proofs were also run through Comparator. Every serious result now states which checker it used. One that does not is a draft.'])

# Part 7
opener(7, 'Research mathematics', 'RESE|ARCH', 'Big formalizations, open problems, and what mathematicians make of it.')
essay('Human projects that finished', 'FINISHED', [
 'Two large human-led projects finished. The ' + a('Equational Theories Project', '2512.07087') + ', led by Terence Tao, settled all 22,028,942 implications between 4,694 laws of magmas, every one checked in Lean, in April 2025, with contributions from dozens of people and automated provers but no major role for modern AI. Carleson\'s theorem on the convergence of Fourier series, a famously hard proof, was ' + a('completed', 'https://leanprover-community.github.io/archive/stream/442935-Carleson/topic/Project.20Finish.html') + ' in July 2025, less than 13 months after it began, by a team led by Floris van Doorn; the ' + a('paper', '2609.31334') + ' followed in September 2026.',
 'Both worked from a blueprint: a human-written plan breaking the proof into hundreds of small lemmas, each formalized separately and tracked in a dependency graph. The blueprint is what let dozens of contributors work in parallel. It turned out to be exactly what AI agents needed too.'])
essay('Gauss', 'GAUSS', [
 'Math Inc\'s Gauss is an agent system for formalizing existing mathematics. Its ' + a('first public result', 'https://www.math.inc/gauss') + ', announced in September 2025, completed the strong prime number theorem project that Tao and Alex Kontorovich had set as a challenge in January 2024: about 25,000 lines and more than 1,000 theorems and definitions in three weeks, working from human natural-language scaffolding. The human project had worked on it for 18 months.',
 'Then sphere packing. Maryna Viazovska\'s proof that the E8 lattice packs spheres best in dimension 8 had been under formalization since March 2024, with a blueprint by her team. In February 2026 Gauss ' + a('finished the remaining work in five days', 'https://actu.epfl.ch/news/prof-viazovska-s-proofs-of-sphere-packing-formaliz/') + ', against the team\'s estimate of six months, and then formalized the 24-dimensional case from the paper alone in about two weeks. The ' + a('team\'s paper', '2604.23468') + ' records the human and machine parts. The code peaked at about 500,000 lines before being cut to 200,000.'])
essay('Fermat', 'FERMAT', [
 'Kevin Buzzard started formalizing Fermat\'s Last Theorem in October 2024 with five years of funding and a modest promise: to reduce it to results known in the 1980s. On September 4, 2026 Anthropic ' + a('announced a complete Lean proof', 'https://www.anthropic.com/research/formalizing-fermats-last-theorem') + ', written by Claude agents working largely autonomously for 11 days: about 13 million lines and 29,500 intermediate theorems, following Darmon, Diamond and Taylor\'s 1995 account of Wiles\'s proof and building on Mathlib and Buzzard\'s project.',
 'Buzzard ' + a('checked it himself', XENA + '2026/09/04/flt-anthropic-has-beaten-me-to-it/') + '. It took about twenty times as long to build as Mathlib on a 96-core machine; he ran Comparator and inspected the definitions, and wrote that he is 99.9% sure it is right. He also noted what it is not: it covers exponents of 17 and above, relying on an earlier human formalization for small cases, and it formalizes the 1990s proof, not the modern one his project is building toward. Anthropic itself says the proof is probably far longer than it needs to be.'])
table('Large formalizations', ['Project', 'Lines', 'Time', 'By'], [
 ['Kepler conjecture (2014)', 'about 500,000', 'about 20 work-years', 'Humans'],
 ['Strong prime number theorem', 'about 25,000', '3 weeks', 'Gauss, with human scaffolding'],
 ['Sphere packing, 8 and 24', 'about 200,000', '2 years human, then 3 weeks', 'Humans, then Gauss'],
 ['Unit distance disproof', 'about 1.2 million', '3 weeks', 'OpenAI model (reported)'],
 ['Fermat\'s Last Theorem', 'about 13 million', '11 days', 'Claude agents; checked by Buzzard'],
 ['Finite simple groups', '43.1 million', '24 days (reported)', 'Axiom; not independently checked']],
 'Kepler from ' + a('Hales', 'https://terrytao.wordpress.com/2026/10/09/what-mathematicians-should-know-about-the-lean-theorem-proverquestions-of-reliability-and-ai/') + '; others from the projects. Axiom\'s ' + a('classification of finite simple groups', 'https://github.com/AxiomMath/CFSG') + ', announced in late October, is sorry-free and ships a Comparator setup, but at the time of writing nobody independent has reported rebuilding it. Line counts measure machine verbosity as much as mathematics.')
essay('Erdős problems', 'ERDŐS', [
 'Thomas Bloom\'s database of about a thousand problems posed by Paul Erdős became the field\'s proving ground for open questions, with Lean statements for many of them in DeepMind\'s ' + a('Formal Conjectures', 'https://github.com/google-deepmind/formal-conjectures') + ' repository. In January 2026, ' + a('Erdős problem 728', '2601.07421') + ' became the first regarded as solved autonomously by AI: a GPT model produced the argument and Aristotle the Lean proof.',
 'The record since is real but needs reading closely. Tao\'s ' + a('wiki of AI contributions', 'https://github.com/teorth/erdosproblems/wiki/AI-contributions-to-Erd%C5%91s-problems') + ' separates solutions found by AI alone, those where earlier literature turned up afterwards, and those built with humans, and says it is not a benchmark. ' + a('Problem 707', '2510.19804') + ' was disproved with a Lean proof before its authors found that Marshall Hall had published a counterexample in 1947. Buzzard ' + a('noted', XENA + '2025/12/05/formalization-of-erdos-problems/') + ' that problem 124 was solved in a form Erdős probably did not intend. Bloom estimated in September 2026 that three to five Erdős problems of real substance had been solved by AI.'])
essay('Counterexamples', 'COUNTER', [
 'In May 2026 an OpenAI model disproved Erdős\'s unit distance conjecture, problem 90. A group including Noga Alon, Bloom and Timothy Gowers wrote a ' + a('human-checked account', '2605.20695') + ', and the result was formalized several times, once in about 1.2 million lines of machine-written Lean in three weeks. In July a counterexample to a three-variable case of the Jacobian conjecture, found with an AI model, was reported and ' + a('checked in Isabelle', 'https://isa-afp.org/entries/Jacobian_Counterexample.html') + '; the two-variable case remains open.',
 'Not every claim has held up as stated. OpenAI\'s September Navier–Stokes result, formalized in Lean, concerns a version of the problem with an external forcing term, and mathematicians dispute whether it addresses the Clay problem. The Lean proof is not in question. Whether its statement is the famous one is, and no kernel can settle that.'])
quote('Tao, June 2026', 'It is now easier to generate long correct proofs than it is to generate short correct proofs.', 'Terence Tao, ' + a('on Mathstodon', 'https://mathstodon.xyz/@tao/116789374373843141') + ', after reporting that virtually every formalization task he had issued could now be completed within hours, but with proofs “hundreds of lines longer than what a human would choose”.')
essay('What mathematicians say', 'SAY', [
 'Buzzard\'s ' + a('Annals Challenge', XENA + '2026/08/13/the-annals-challenge/') + ' asked how much current research can even be stated in Lean. Of 213 papers in the Annals of Mathematics since 2020, only about 20% have main theorems that could be formalized with existing definitions. Writing the statements, his team found four typos that made main theorems in papers by Fields medallists trivially false. Definitions, not proofs, are the frontier.',
 'Reactions range widely. Twenty-five Fields medallists signed ' + a('a declaration', 'https://terrytao.wordpress.com/2026/09/11/a-severe-misalignment-of-ai-in-mathematics/') + ' in September 2026 that the goals of AI companies and of mathematicians are “severely misaligned”, objecting to problems being used as advertising. Hales concluded that a Lean proof should not be accepted until a human has audited that its statement says what is claimed. An expert ' + a('review of an agent\'s formalization', '2606.13925') + ' of a Grothendieck vanishing theorem found it compiled but chose definitions no mathematician would use. Almost no one now disputes that machines can write correct Lean. The argument is about what it is worth.'])

# Part 8
opener(8, 'Programs', 'PRO|GRAMS', 'Lean as a verifier of real software.')
essay('Verified software in Lean', 'SOFT|WARE', [
 'Lean is also used to prove programs correct, and most of the money is there. AWS rewrote the specification of Cedar, the authorization language behind Amazon Verified Permissions, in Lean and ' + a('proves properties of it', '2407.01688') + ', differential-testing it against the production Rust code nightly. ' + a('SampCert', '2412.01671') + ', over 12,000 lines of Lean, verifies the random samplers behind AWS Clean Rooms\' differential privacy.',
 'For Rust, ' + a('Aeneas', '2206.07185') + ' translates safe Rust into pure Lean functions to be proved about. In September 2026 Microsoft Research ' + a('reported', '2609.15648') + ' 237,000 lines of Lean establishing memory safety, freedom from panics and functional correctness of 16,700 lines of Rust in its SymCrypt library, including SHA-3 and the post-quantum ML-KEM, with agents writing most proofs; the verified code ships in Windows test builds. Harmonic has extended Aristotle to C and to hardware, including RISC-V multiply and divide instructions.'])
table('Writing verified code', ['Benchmark', 'Tasks', 'Result'], [
 [a('Vericoding', '2509.22908') + ' (Sep 2025)', '12,504 specs', 'Lean 27%, Verus 44%, Dafny 82%'],
 [a('AlgoVeri', '2602.09464') + ' (Feb 2026)', '77 per language', 'Lean 7.8%, Verus 24.7%, Dafny 40.3%'],
 [a('Verina', '2505.23135'), '189', 'o3: 72.6% code, 52.3% specs, 4.9% proofs'],
 [a('CLEVER', '2505.13938'), '161', 'At most 1 end to end'],
 [a('Vericoding Lean, agentic', '2605.27485') + ' (May 2026)', '423 specs', '95.0% with 50 model calls']],
 'Write a program and prove it meets a formal specification. Off-the-shelf models do much worse in Lean than in Dafny, whose SMT solver closes many goals automatically, but agents with search tools closed most of the gap by mid-2026.')
essay('Why code is harder', 'CODE', [
 'Competition mathematics has a fixed statement and one goal. Program verification needs a specification, an implementation, loop invariants and a proof, and the spec can be wrong in the same way a theorem statement can. Verina found models wrote correct code 72.6% of the time and a sound, complete specification about half the time, but a proof under 5%.',
 'Lean\'s weakness here was its tooling, not its logic. Dafny and Verus call an SMT solver on every verification condition; Lean until 2025 had no verification-condition generator and no SMT-style tactic. grind and vcgen exist to fill that gap, and ' + a('Loom', '10.1145/3776719') + ' and ' + a('Veil', '10.1007/978-3-031-98682-6_2') + ' build Dafny-style verifiers inside Lean. The vericoding authors attribute Lean\'s low score partly to mvcgen being new when they ran it.'])

# Part 9 is generated from our data
exec(open(f'{ROOT}/scripts/gen13_test.py').read())

# Part 10
opener(10, 'Where it goes', 'WHERE|IT|GOES', 'What is settled, what is open, and how to read a claim.')
essay('Settled and open', 'SETTLED', [
 'Settled: machines can write correct Lean proofs of competition problems, and of long, hard, known mathematics, faster than any human team. Proving is no longer the bottleneck in formalization; stating, reviewing and maintaining are. Specialized provers mattered in 2025 and became components in 2026, as general models learned to use Lean\'s feedback over long sessions. Lean\'s kernel is not infallible, but the response to its bugs, independent kernels, Comparator and an open test arena, is the strongest trust story any proof assistant has.',
 'Open: how to check, at scale, that a formal statement means what its author claims, which no kernel can do. Whether machine-written libraries of tens of millions of lines will be usable by people, or only by other machines. Who reviews them. Whether AI-found results on open problems are new, a question that needs literature search more than proof. And whether formal verification of software, where most of the money is, catches up with mathematics, as SymCrypt and the vericoding results suggest it can.'])
lines('Reading a Lean claim in 2026', [
 ('Statement', 'Who wrote the formal statement, a person or the same system that proved it? Has anyone compared it with the informal problem?'),
 ('Checker', 'Was it checked with Comparator or at least lean4checker, and which axioms does it use? Is native_decide or anything beyond the standard three involved?'),
 ('Budget', 'One attempt or thousands? Hours or GPU-days? Were answers or human proofs given as hints?'),
 ('Openness', 'Can you download the proof and build it yourself, with a stated Lean and Mathlib version?'),
 ('Novelty', 'For open problems: was the literature searched? Tao\'s wiki lists several “new” results found in old papers.'),
 ('Size', 'Lines of code measure verbosity. A million-line proof is a correct proof, not necessarily a good one.')])
shout('Check the statement', 'CHECK|THE|STATE|MENT', loud=True)
lines('Glossary', [
 ('Kernel', 'The small program that checks proof terms against the rules of Lean\'s type theory.'), ('Tactic', 'A command that builds part of a proof, such as simp, linarith or grind.'),
 ('Mathlib', 'Lean\'s community library of formalized mathematics.'), ('sorry', 'A placeholder that admits a goal without proof; a finished proof has none.'),
 ('Formalization', 'Writing mathematics in a proof assistant\'s language.'), ('Autoformalization', 'Doing that automatically, usually with a language model.'),
 ('Blueprint', 'A human-written plan of a proof as a graph of lemmas, used to coordinate formalization.'), ('pass@k', 'Success if any of k attempts is correct.'),
 ('Comparator', 'The FRO\'s tool that checks a proof in a sandbox against a trusted statement.'), ('native_decide', 'Proving a claim by running compiled code, trusting the compiler.'),
 ('miniF2F, PutnamBench', 'Benchmarks of competition problems in Lean.'), ('Statement fidelity', 'Whether a formal statement says what the informal one says.')])
lines('Reading list: provers and benchmarks', [
 ('Provers', a('DeepSeek-Prover-V2', '2504.21801') + '. ' + a('Kimina-Prover', '2504.11354') + '. ' + a('Goedel-Prover-V2', '2508.03613') + '. ' + a('Seed-Prover', '2507.23726') + ' and ' + a('1.5', '2512.17260') + '. ' + a('Aristotle', '2510.01346') + '. ' + a('Hilbert', '2509.22819') + '. ' + a('AlphaProof', '10.1038/s41586-025-09833-y') + '. ' + a('Goedel-Architect', '2606.06468')),
 ('Agents', a('Numina-Lean-Agent', '2601.14027') + '. ' + a('Delta-Prover', '2507.15225') + '. ' + a('Ax-Prover', '2510.12787') + '. ' + a('LEAP', '2606.03303') + '. ' + a('AlphaProof Nexus', '2605.22763')),
 ('Benchmarks', a('PutnamBench', '2407.11214') + ' and its ' + a('leaderboard', PB) + '. ' + a('miniF2F-v2', '2511.03108') + '. ' + a('FATE', '2511.02872') + '. ' + a('Faults in Our Formal Benchmarking', '2606.29493') + '. ' + a('Beyond Compilation', '2606.31002'))])
lines('Reading list: Lean, mathematics, software', [
 ('Lean', a('The grind tactic', 'https://lean-lang.org/doc/reference/latest/The--grind--tactic/') + '. ' + a('Validating proofs', VAL) + '. ' + a('Who Watches the Provers?', 'https://leodemoura.github.io/blog/2026-3-16-who-watches-the-provers/') + '. ' + a('Postmortem for bug 14576', 'https://leodemoura.github.io/blog/2026-8-1-postmortem-for-kernel-soundness-bug-14576/') + '. ' + a('FRO roadmap', 'https://lean-lang.org/fro/roadmap/y4-1')),
 ('Mathematics', a('How to Formalize All of Mathematics', XENA + '2026/10/16/how-to-formalize-all-of-mathematics/') + '. ' + a('FLT: Anthropic has beaten me to it', XENA + '2026/09/04/flt-anthropic-has-beaten-me-to-it/') + '. ' + a('The Annals Challenge', XENA + '2026/08/13/the-annals-challenge/') + '. ' + a('Equational Theories Project', '2512.07087') + '. ' + a('Hales on reliability', 'https://terrytao.wordpress.com/2026/10/09/what-mathematicians-should-know-about-the-lean-theorem-proverquestions-of-reliability-and-ai/')),
 ('Software', a('How We Built Cedar', '2407.01688') + '. ' + a('SampCert', '2412.01671') + '. ' + a('SymCrypt with Aeneas', '2609.15648') + '. ' + a('Vericoding', '2509.22908') + '. ' + a('Verina', '2505.23135'))])
h.part = None
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 1.01, November 9, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written for this article from the papers, blogs, release notes and repositories linked throughout. arXiv identifiers were checked against arXiv and DOIs against Crossref. Results are as their authors report them; company announcements not independently checked are marked as claims.</dd>
    <dt>Data</dt><dd>Mathlib size from the project's git statistics of November 9, 2026. PutnamBench results from the leaderboard file, last updated October 5, 2026.</dd>
    <dt>Experiment</dt><dd>Lean 4.35.0 and Mathlib v4.35.0 on an Apple M4 with 24 GB of memory. miniF2F statements from the DeepSeek-Prover-V1.5 repository. DeepSeek-Prover-V2-7B, 8-bit, run with MLX.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('13', 'November 9, 2026', 'Formal theorem proving in Lean', 'Lean theorem proving since 2025: the system, Mathlib, AI provers and their benchmarks, research mathematics and verified software, and our own test of a benchmark on today\'s Lean',
 'Article 1.01 of bitfilter: Lean formal theorem proving since 2025, from grind and kernel bugs to AI provers, PutnamBench, Fermat\'s Last Theorem and verified software, with our own laptop test.',
 'LEAN|PROOFS', 'A search tree drawn as lines branching downward; most branches end early, one bright path reaches the bottom.', body)
os.makedirs(f'{ROOT}/issues/1/articles/01', exist_ok=True)
open(f'{ROOT}/issues/1/articles/01/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
