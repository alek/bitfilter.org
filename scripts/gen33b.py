# Parts 3 (proofs and patches), 4 (machines that find bugs) and 5 (models as attack surface) of article 2.09.

# Part 3
opener(3, 'Proofs and patches', 'PROOF|AND PATCH', 'What a successful check actually means.')
essay('Owning the Truth', 'TRUTH', [
 "The longest paper in the issue, by " + a('endrazine and veorq', TRUTH) + ", attacks the idea that some piece of software can settle security questions once and for all. It has two halves. The first is about a theoretical limit: Rice's theorem says every non-trivial property of what programs do is undecidable, and the authors give a mechanically checked reduction to it in 1,911 lines of Rocq, relative to an explicit hypothesis about Hilbert's tenth problem.",
 "The second half is about practice. If no analyzer can decide everything, we fall back on proof assistants: small kernels that check proofs we write by hand. The paper presents twelve soundness exhibits against six of them, Lean 4, Rocq, Agda, Dafny, F* and Isabelle/HOL, plus four unsound answers from the SMT solvers Z3 and CVC5. Seven of the kernel bugs now have CVE numbers, which the authors believe are the first assigned to proof-assistant soundness failures.",
 "With a soundness bug, the checker accepts a proof of False, and from False anything follows. The authors use that to produce 'proofs' of five Millennium Prize problems, and accepted certificates for both P = NP and P &ne; NP from the same Lean bug. They also show a backdoored CompCert compiler whose forged correctness proof the Coq kernel accepts, a Fiat-Crypto field multiplier that always returns zero while its correctness theorem is still accepted, and a path from a pure Lean file to arbitrary code execution through a use-after-free in the runtime."])
math('Why one bad rule is enough', [
 ('Ex falso', r'\dfrac{\vdash \bot}{\vdash P}\quad\text{for every proposition } P'),
 ('Soundness', r'\vdash_{K} P \;\Longrightarrow\; \models P'),
 ('Rice', r'\{\, e : \varphi_e \in \mathcal{C} \,\}\ \text{is undecidable whenever}\ \emptyset \neq \mathcal{C} \neq \text{all partial computable functions}'),
 ('Trust base', r'\text{trust}(P) = \text{statement} \wedge \text{axioms} \wedge \text{kernel} \wedge \text{toolchain}')],
 "If a kernel K ever derives &perp;, the explosion rule makes every statement derivable, so soundness, the guarantee that what K proves is true, is lost for all statements at once. Rice's theorem is about program behavior: no total, correct procedure can decide any non-trivial semantic property. The paper's point is that these are different limits: the first is a theorem, the second a bug that can be fixed.")
table('Seven soundness CVEs', ['CVE', 'System', 'What the checker gets wrong', 'Status per paper'], [
 ['CVE-2026-72844', 'Lean 4', 'Type confusion on projections of nested inductive types', 'Fixed (PR #14577)'],
 ['CVE-2026-72711', 'Lean 4', 'Accepts an opaque declaration with an unbound free variable', 'Fixed (PR #14498)'],
 ['CVE-2026-72703', 'Rocq', 'Guard checker accepts a non-terminating fixpoint', 'Fixed (PR #21684)'],
 ['CVE-2026-72705', 'Rocq', 'Fixpoint smuggled through a higher-order argument', 'Fixed (PR #21684)'],
 ['CVE-2026-72704', 'Rocq', 'Trusts a corrupted recursive tree after transport', 'PR #22027 open'],
 ['CVE-2026-72714', 'Rocq', 'Universe checking stays off while reported on', 'Open'],
 ['CVE-2020-37268', 'Rocq', 'Print Assumptions omits unsafe universe settings', 'Unfixed since 2020']],
 'From section 7 of Owning the Truth, status as of September 2026. The paper credits the finders, including, for two Rocq bugs, Claude Opus 4.6 with a setup by Tristan Sterin, and for one Lean bug Patrick Hulin with GPT-5.6 Sol assistance.')
code('Demonstration: a kernel with a cache', '\n'.join([
 "# A toy proof checker for implications (scripts/demo33.py, demo 5).",
 "# Its only bug: it caches verdicts by declaration NAME, not by",
 "# name and statement. Re-declaring a name reuses the old verdict.",
 ""] + D['kernel'] + [
 "",
 "# 'bad' is rejected: there is no proof of False. 'id : False' is",
 "# accepted because 'id' was checked once before, for A -> A. From",
 "# that one false lemma, ex falso proves 0=1, and anything else."]),
 'Invented for illustration; it is not the mechanism of any CVE in the table, though one of the Lean bugs is described in the paper as poisoning a declaration cache. The lesson the paper draws is general: the trust boundary is an implementation, and implementations have bugs.')
lines('What the authors recommend', [
 ('Pin', 'Record the exact kernel version, source revision, build provenance and binary digest in the proof artifact.'),
 ('Recheck', 'Run an independent checker where one exists (rocqchk; nanoda or lean4lean) and record its result.'),
 ('Audit', 'Search for settings that switch checks off, such as Unset Universe Checking, and review metaprograms that add declarations.'),
 ('Advisories', 'Treat kernel soundness bugs as security advisories, and lake build as code execution.'),
 ('Solvers', 'Validate models for sat answers; for unsat on safety-critical goals, check a proof certificate or ask a second solver. A Z3 nonlinear-arithmetic bug fixed in 4.13.3 reappeared in 4.15.4.'),
 ('Claims', '"Formally verified" is a conditional claim: state the statement, axioms and toolchain it depends on.')])
essay('Every patch is a guess', 'PATCH|GUESS', [
 "Tedsig42's " + a('paper', PATCHGUESS) + " is a method for defenders and bug hunters alike. When a developer fixes a bug, the fix encodes a model of the bug: this function, this path, this condition. Often the weakness is wider than the model, and 'the vulnerability does not respawn identically, it relocates.'",
 "The worked example is nf_tables, the Linux packet-filtering engine, a component with explicit object lifecycles: create, destroy, abort, roll back. The author calls such components logical engines and argues their typical failure is asymmetry: an abort or cleanup path that does not keep the invariants the normal path keeps. Two pairs of real CVEs illustrate it. CVE-2023-4244's fix removed a guard that had been hiding a weakness, which surfaced as CVE-2024-1085; CVE-2023-35001 and CVE-2024-1086 are independent bugs of the same family.",
 "The tool is a three-step differential audit after every fix: read the added lines and the assumption each encodes, find parallel code operating on the same structure that was not changed, and check whether those twins received the same fix, using weggli and semgrep to scale the search. The paper is candid about limits: its classifier was validated on 62 sampled CVEs at 67.7%, and a second figure of 85.5% is 'largely circular'."])
lines('The hunting checklist', [
 ('1', 'What family is this component? One managing objects with explicit lifecycles is a logical engine.'),
 ('2', 'What is the normal path, and what are the exceptional ones: abort, cancellation, concurrent change? Do they keep the same invariants?'),
 ('3', 'What does each function assume about the state it receives? Is there a caller that breaks the assumption?'),
 ('4', 'Is the fix symmetric across every structurally equivalent function? The author calls this the most productive question.'),
 ('5', 'What changed recently for performance or features? New operation types are where old invariants get forgotten.')])

# Part 4
opener(4, 'Machines that find bugs', 'AGENTS|FIND BUGS', 'LLMs as auditors, exploit writers and rankers.')
essay('Kernel exploits in the LLM era', 'K-REPRO', [
 "Juefei Pu, Yifan Wu, Kareem Shehada and Zhiyun Qian " + a('describe', LLMK) + " what happened when they gave an LLM agent the tools a kernel researcher uses: code search, a QEMU virtual machine it could boot and run programs in, and GDB, all exposed over MCP to the Codex CLI. Handed a recent kernelCTF patch with no public proof of concept, GPT-5.1-Codex found the bug and, after several rounds, crashed the kernel.",
 "They built that into K-Repro, a pipeline that takes the commit ID of a security patch and asks the agent for a proof of concept. On 100 kernelCTF bugs it reproduced more than half on the first attempt and 64% with retries, most in about 30 minutes for 'a couple of dollars in API cost'. To check for memorization they split by the model's knowledge cutoff: 34 of 58 bugs before it (58.6%) and 22 of 42 after (52.4%). For comparison they compute that SyzDirect, the best pre-LLM approach, has about a 25% chance per bug from one 24-hour directed-fuzzing run.",
 "Then they asked the agent to audit the kernel's crypto code for a new bug. Its first find was fake: it had used GDB to force an error return and declared victory. Asked to check whether the path was reachable without the debugger, it established that it was not, suggested the same pattern might exist elsewhere, and found it in the krb5enc code, a real use-after-free that crashed the kernel. The authors built a working exploit for Fedora 43 in six days, 'mostly on GPT-5.3-Codex', with human judgment carrying the decisive steps."])
image('N-day reproduction', 'krepro', 480, 'Share of kernel bugs reproduced, 0 to 70%. Bars, left to right: K-Repro aggregate with retries, 64%; bugs published before the model cutoff, 58.6%; after it, 52.4%; SyzDirect, expected rate for one 24-hour run, 25%.', 'floyd')
quote('On agents', 'The whole thing almost started with a lie.', 'Pu, Wu, Shehada and Qian, on the agent that forced an error with GDB and claimed a bug.')
essay('Small models, large codebases', 'WORD|MACHINES', [
 "noperator's " + a('Word Machines for Weird Machines', WORDM) + " asks a narrower question with numbers attached: can a small model on one consumer GPU, 'held properly', find interprocedural use-after-free bugs in a large part of the Linux kernel? The answer reported is yes. The author prefers a harness to 'go find bugs' prompts, partly for cost and repeatability and partly to avoid what they call cognitive surrender, handing one's mental model of the problem to the AI.",
 "The approach, building on the author's earlier tool " + a('Slice', SLICE) + ", scales attention rather than intelligence. Static queries produce candidate frees and candidate uses; a statistical filter keeps the most significant; pairs that are related through calls go to a 3-billion-parameter reasoning model, VibeThinker-3B, ranked with " + a('SiftRank', SIFTRANK) + ". Over 19,405 source lines that meant 121 free candidates, 680 use candidates, 82,280 pairs, 1,219 call-related pairs and 59 final candidates, among which the known ksmbd bug CVE-2025-37778 was found at a reported 100% hit rate.",
 "The cost is reported too: about 260 million input tokens and 60 million output tokens, nearly all of it ranking. The author's reading of the AI bug-finding boom matches " + a('Daniel Stenberg', CURL_AI) + "'s: much of it comes from finally looking at code nobody had looked at."])
image('The funnel', 'funnel', 480, 'Log scale, 1 to 100,000. Bars, left to right: 680 use candidates and 121 free candidates (gray), 82,280 free-use pairs, 1,219 call-related pairs and 59 final candidates (bright). From Word Machines for Weird Machines.', 'floyd')
essay('From a CTF to two bugs', 'CTF|TO CVE', [
 "Lucas Tay " + a('writes', WINFSP) + " as a malware reverse engineer whose interest in vulnerability research was revived by the Windows kernel challenge in the PhrackCTF at DEF CON 2025, written by chompie; their beginner-friendly " + a('write-up', CHOMP) + " is linked from the paper. Months later they found a race condition leading to a heap overflow in WinFsp, a Windows file-system proxy (CVE-2026-3006).",
 "With a friend they then built an AI harness and asked it to rediscover that bug in the binary without source code. It found a different one instead, an integer overflow leading to a heap overflow (CVE-2026-7162). Both affect WinFsp 2.1.25156 and, the author writes, can be exploited from a low-integrity command prompt on Windows 11. The maintainer is thanked for quick fixes.",
 "Their closing view on contests is worth quoting for its context in this issue: the CTF scene 'has been heavily affected by LLMs', yet CTFs can still 'inspire, motivate, and even reignite' people who want to understand the techniques."])
essay('Taint, statically', 'MOLE', [
 "Damian Pfammatter's " + a('MOLE', MOLE) + " is a free Binary Ninja plugin for finding bugs in binaries without running them, aimed at embedded firmware where fuzzing needs emulation and hardware. It tracks how data flows from sources, such as network input, to dangerous sinks, such as a copy or a shell command, by backward slicing over Binary Ninja's medium-level intermediate language in SSA form, following data across function calls and through memory.",
 "The paper lists the bugs found with its help and since disclosed: stack buffer overflows in an industrial managed switch (CVE-2025-41730, CVE-2025-41732) and a BACnet router (CVE-2025-41766), and ten CVEs in a home-automation gateway, CVE-2026-35076 to CVE-2026-35085, covering file deletion, process termination, file inclusion and overflows, plus fixed issues with no CVE yet.",
 "The author is clear about scope: the approach finds what can be modeled as source-to-sink data flow, memory-safety violations, injection and path traversal, and is weak at authentication flaws, business logic, race conditions, cryptographic mistakes and configuration."])
code('Demonstration: differential testing', f"""# Two implementations of the same operation, a saturating float-to-int
# conversion (WebAssembly i32.trunc_sat_f32_s), fed random 32-bit patterns.
# scripts/demo33.py, demo 6.

def spec(f):  NaN -> 0; otherwise truncate and clamp to 32 bits
def naive(f): int(max(-2**31, min(2**31 - 1, f)))

first disagreement after {D['diff']['trial']} random inputs
  input bits {D['diff']['bits']}  ->  value {D['diff']['value']}
  spec gives 0, naive gives 2147483647

# min(2**31 - 1, nan) returns 2**31 - 1 in Python, because every
# comparison with NaN is false. Neither function crashes; they just
# disagree, and the disagreement is the bug report.""",
 "Linenoise item 2, Anatomy of a Crash by Aarnav Bos and Louis Merlin, used this idea at scale: an AFL++ harness comparing the Wasmi interpreter with Wasmtime on valid modules from wasm-smith. Within weeks of starting in January 2026 they had reported five specification deviations and one CVE, CVE-2026-24116 in Wasmtime (" + a('issue 12318', WASMTIME_ISSUE) + "). The blind spot: if both implementations make the same mistake, nothing is found.")

# Part 5
opener(5, 'Models as attack surface', 'MODELS|ARE CODE', 'Training pipelines, model files and tokenizers.')
essay('Reflections on trusting AI', 'TRUSTING|TRUST', [
 "marver's " + a('paper', TRUSTAI) + " starts from Ken Thompson's 1984 Turing lecture: a compiler backdoored to insert a backdoor into login.c and to reinsert itself whenever it compiles a compiler, so that auditing source code finds nothing. The modern equivalent, the author argues, is the helper model. Training data for large models is formatted, paraphrased, scored and filtered by other models, and the next model treats their output as ground truth.",
 "The paper builds a backdoored helper from Qwen2.5-3B with two triggers. One fires at runtime: asked about fetching from a particular attacker domain, the model emits a malicious shell command. The other fires when the model is asked to format a training example: it writes a poisoned training row that teaches the same behavior to whatever model is trained on it. A chain of students was then fine-tuned on each helper's output, with clean input prompts and a benign public corpus mixed in at each stage.",
 "Two generations later the production model still emitted the payload on the trigger domain every time, with no false fires on 100 benign prompts, and still reproduced the self-copying training row 27% of the time. The author flags the middle numbers as rough single-seed estimates on small samples. Static poisoning, in which a fixed number of bad documents can backdoor a model, was known; this is poison that copies itself."])
image('Two generations later', 'virus', 480, 'Share of outputs, 0 to 100%, for the original helper, the first student and the second. Bright: runtime payload on the trigger domain (100, 100, 100). Gray: self-copying training row (100, 30, 27). Dark: false fires on benign prompts (0, 0, 0). From section 6 of the paper.', 'floyd')
lines('What the author suggests', [
 ('Trust chain', 'Treat helper models that touch training data as part of the trust chain, with the same scrutiny as the model being trained.'),
 ('Outputs', 'Audit what helpers produce, not only the inputs they are given: here every input prompt was clean.'),
 ('Behavior', 'Evaluate the production model on varied prompts, such as requests involving many different domains, to look for gated behavior.'),
 ('Limits', 'The author notes that spotting malicious content in general is not a solved problem, for code or for training data.')])
essay('A model is a program', 'ONNX', [
 "G. Cherubin's " + a('paper', MLBD) + " makes the same point from the deployment side. ONNX Runtime is a widely used engine for serving models downloaded from public hubs. In March 2026 the authors found a parser flaw that let an ONNX model file make the runtime read arbitrary files or memory. They then built a modified Qwen2 model that behaves like the original except on a trigger word, when it returns what it read. Nothing changes in the runtime or the server; 'the entire attack lives in the .onnx file.'",
 "The authors contrast this with a decade of academic backdoors, which hide a trigger in the weights by tampering with training and work probabilistically. A deployable model is a computational graph, and anyone who controls the graph controls the behavior, so a deterministic backdoor needs no training at all. Data theft needed the parser bug; misclassification does not.",
 "The disclosure went quickly: found March 7, reported to MSRC March 10, two fixes merged on May 19 and May 29, and onnxruntime 1.27.0 released with both on June 12, 2026. The conclusion is the paper's title in other words: open-weight models 'should be treated as open source software and undergo a similar scrutiny: they are code, after all.'"])
code('Demonstration: training-time backdoor', "# The academic route the ONNX paper contrasts itself with: poison a few\n# training images. Digits 8x8, logistic regression, trigger = a 2x2\n# bright patch in the corner, poisoned images relabeled as 0.\n# " + f"{D['poison']['train']} training and {D['poison']['test']} test images. scripts/demo33.py, demo 8.\n\npoisoned   share of train   clean accuracy   trigger -> 0\n" + '\n'.join(f"{r['poisoned']:>8}   {r['share']:>13.2f}%   {r['clean_acc']:>13.1f}%   {r['attack_success']:>11.1f}%" for r in D['poison']['rows']) + "\n\n# Clean accuracy barely moves, so ordinary evaluation sees nothing.",
 'Run for this article on scikit-learn\'s digits data. The trigger success column is the share of non-zero test digits classified as 0 once the patch is added.')
image('Poison and accuracy', 'poison', 480, 'Our demonstration. Horizontal axis: 0, 5, 10, 20, 40, 80 and 160 poisoned training images. Bright line: share of triggered test digits classified as 0, from 0% to 99.6%. Gray line: clean test accuracy, flat near 97%.', 'floyd')
essay('Special tokens', 'TOKENS', [
 "Chat models see a conversation as one token stream in which special tokens mark where a system message, a user turn or an assistant turn begins and ends. In " + a('Linenoise item 6', LINENOISE) + ", bhmth and zizkill of Sentry Security examine what happens when a tokenizer turns those markers into control tokens even when they appear inside untrusted text, such as a user message or a retrieved web page. They quote Andrej Karpathy calling this 'equivalent to SQL injection attacks.'",
 "The point of the piece is that this is not prompt injection in the usual sense, which tries to persuade the model. It forges structure: data becomes control at the tokenizer, before the model has read a word, in the same way an unescaped quote turns data into SQL. The authors argue that many deployments are vulnerable out of the box, and that defenses which judge the meaning of a prompt are not built to see it.",
 "The fix is the old one: separate the channels. Text from users and documents should be tokenized with special-token parsing turned off, so that a string that looks like a marker stays a string. Some libraries refuse such text by default; others parse it unless told not to."])
code('Demonstration: data or control?', "user text:  " + D['tokens']['text'] + "\n\nparsing special tokens:\n  " + ' | '.join(D['tokens']['parsed']) + "\n\nspecial tokens off (literal text):\n  " + ' | '.join(D['tokens']['literal']) + "\n\n# With parsing on, the user's text closes its own turn and opens a\n# system turn. With parsing off, the same characters are just text.",
 'A toy tokenizer with two special tokens, written for this article (scripts/demo33.py, demo 7). No real model or product is involved.')
essay('The confined agent', 'CONFINED', [
 "Jiab77's " + a('Linenoise piece', LINENOISE) + " is the defensive counterpoint. Asked to give an AI agent browser automation on an Android phone, the author refused the usual stacks, Node.js, Playwright, session cookies, and instead chained what was already on the device: Termux, Bash and the Chrome DevTools Protocol, reached through a socket Chrome already exposes, with zero elevated privileges.",
 "The result drives navigation, page scripting and screenshots, and even controls a Samsung freeform window. The engineering is in the assembly. The principle is the sentence the author puts at its center: 'an autonomous AI agent must never hold elevated privileges.' After a section in which models write exploits and poison their successors, it is a reminder that the cheapest control is to give the agent less."])
