# Part 9 (the model as a primitive), part 10 (code actions and agents) and part 11 (a design checklist)
# of article 3.09, run from gen45.py via exec().

# Part 9
opener(9, 'The model as a primitive', 'BY|LLM', 'Languages in which calling a model is an operation.')
essay('Prompting is programming', 'LMQL', [
 "A second family of languages does not ask models to write programs but makes model calls part of programs. " + a('LMQL', LMQL) + " (PLDI 2023) put prompts, constraints and control flow in one query language, with constraints such as types and stopping conditions compiled into token masks; its authors reported 26–85% cost savings on paid APIs. " + a('SGLang', SGLANG) + " (NeurIPS 2024) combined a front-end language for structured generation with a runtime that reuses KV caches across calls (the RadixAttention discussed in " + a('article 2.10', '/issues/2/articles/10/') + ") and reported up to 6.4× higher throughput.",
 a('DSPy', DSPY) + " (ICLR 2024) went furthest from prompt text. A program declares modules by their input and output signatures, and a compiler optimizes the prompts and demonstrations against a metric. In the paper, a few lines of DSPy let GPT-3.5 and Llama-2-13B bootstrap pipelines that beat standard few-shot prompting by over 25% and 65%. IBM's " + a('PDL', PDL) + " (2024) is a declarative YAML language for prompt programs, and " + a('APPL', APPL) + " (2024) and " + a('AskIt', ASKIT) + " (2023) embed prompts in Python and TypeScript with typed results.",
 "An empirical study, " + a('Prompts Are Programs Too!', PROMPTSPROG) + " (2024), interviewed developers who build software containing prompts and found that prompts are developed, tested and versioned like code, with less tooling. The languages in this family exist to supply that tooling: types for model outputs, constraints the runtime can enforce and compilers that can optimize model calls."])
essay('Meaning as a type', 'MEANING', [
 "Jac's " + a('Meaning-Typed Programming', MTP) + " goes furthest in hiding the prompt. A function declared with the by operator, for example one that takes a person's name and returns a Person object by llm(), has no body. The compiler builds a meaning-typed intermediate representation from the function's name, parameter names, types and docstrings, generates the prompt at run time and converts the model's answer into the declared type. The authors' user study reported tasks finished 3.2 times faster with 45% fewer lines than with existing frameworks.",
 "The November 2026 follow-up, " + a('Agent-Native by Design', AGENTNATIVE) + ", extends this to whole agent applications: typed model operations and tool use, graph-structured workflow state, and a routing construct in which the model chooses which workflow step runs next. Because model decisions are visible to the compiler as program constructs, it can analyze dependencies and apply speculative execution or service partitioning through configuration. Against the OpenAI SDK, the authors report 1.8–8.7 times less integration code with competitive task quality.",
 "The pattern matters for language design beyond Jac. Once a model call is a typed operation, its output is checked like any other value, its cost and latency can be analyzed, and its uses can be optimized. This is the reverse of the rest of the article, where the model writes the program, but the two meet: an agent writing code in a language with typed model calls can delegate the judgments that code cannot make, as typed decisions, which is the subject of " + a('article 1.1', BF_DEC) + "."])
essay('Decomposition languages', 'PARSEL', [
 "Another line uses a language to structure how a model writes a program, rather than what the program is. " + a('Parsel', PARSEL) + " (NeurIPS 2023) has the model write a hierarchical decomposition in natural language, each function described with a few test cases. A compiler implements each leaf with many samples and searches for combinations that pass the tests. On APPS it raised pass rates by over 75% relative to directly sampling AlphaCode and Codex. " + a('ANPL', ANPL) + " (NeurIPS 2023) does something similar interactively, with a sketch of control flow in code and holes described in natural language.",
 "Code can also be a medium for reasoning. " + a('PAL', PAL) + " and " + a('Program of Thoughts', POT) + " (2022) had models write programs to compute answers to word problems instead of reasoning in text. " + a('Chain of Code', CHAINCODE) + " (ICML 2024) let models write pseudo-code in which lines an interpreter cannot run are emulated by the model itself, reaching 84% on BIG-Bench Hard. " + a('CoRE', CORE) + " (2024) used the model as the interpreter of a structured natural-language programming language.",
 "These systems suggest a language feature that conventional languages lack: a first-class hole with a natural-language description and tests, which the toolchain fills, checks and caches. Typed holes in Hazel are the formal version; Parsel's described functions are the practical one. A model-first language can make the hole part of the syntax."])
table('Languages and systems built around models', ['System', 'Role of the model', 'What the language adds', 'Reported result'], [
 [a('LMQL', LMQL), 'Called from a query', 'Constraints compiled to token masks', '26–85% cost savings'],
 [a('SGLang', SGLANG), 'Called from a program', 'Cache reuse across calls', 'Up to 6.4× throughput'],
 [a('DSPy', DSPY), 'Module with a signature', 'A compiler that optimizes prompts', '25–65% over few-shot'],
 [a('Jac / MTP', MTP), 'A typed function with no body', 'Prompts from names and types', '3.2× faster in a user study'],
 [a('Jac, agent-native', AGENTNATIVE), 'Router and typed operation', 'Compiler-visible model decisions', '1.8–8.7× less code'],
 [a('Parsel', PARSEL), 'Writes and fills a decomposition', 'Test-guided search over parts', '+75% relative on APPS'],
 [a('Quasar', QUASAR), 'Writes code actions', 'Effects, parallelism, approval', 'Part 10']],
 'Results as reported by the authors on their own benchmarks.')

# Part 10
opener(10, 'Code actions', 'AGENTS', 'Languages for the code agents run.')
essay('Code as the action space', 'CODEACT', [
 "Agents increasingly act by writing code rather than by emitting one tool call at a time. " + a('CodeAct', CODEACT) + " (ICML 2024) gave agents a Python interpreter as their action space and found up to 20% higher success rates than JSON or text tool calls across 17 models, since a single action can contain loops, conditionals and several tool calls. Most coding agents and many general agents now work this way, and " + a('article 2.07', BF_MCP) + " discusses the tool interfaces they call.",
 "Python is chosen because models write it well, not because it suits the job. A code action is short, written once, run once and mostly glue between tools. What it needs is different from what an application needs: control over which effects happen, approval for dangerous ones, parallelism for independent calls, and protection against instructions hidden in data. Python provides none of these natively, so they are added by sandboxes, described in " + a('article 3.06', BF_VM) + ", and by monitoring.",
 "This is the clearest case for a new language for models. The programs are small, so the familiarity penalty is limited. The language can be a subset of Python, so the model's skill transfers. And the properties that matter, effects and information flow, are exactly what a language can check and a sandbox cannot see."])
essay('Quasar', 'QUASAR', [
 a('Quasar', QUASAR) + " (2025, revised 2026), by Mell and colleagues at the University of Pennsylvania, separates internal computation, which has no effect on the world, from external calls to tools. The model writes a Python subset, which is transpiled to Quasar. External calls are annotated with the effects relevant to each feature, and the interpreter tracks them while running the internal code.",
 "Three features are built on this. Access control batches the external calls that need approval and asks the user once. Automatic parallelization runs independent external calls concurrently, since the interpreter knows which values each call depends on. And conformal prediction attaches uncertainty sets to model-based calls, so a program can act on a set of possible answers rather than one possibly hallucinated one. The evaluation used the ViperGPT visual question-answering agent on GQA, where models writing Quasar instead of Python kept their accuracy and cut execution time when calls could run in parallel.",
 "The design choices generalize. Keep the surface close to a language the model knows. Make the boundary between computation and action explicit in the semantics. Let the runtime, not the model, enforce policies, schedule calls and quantify uncertainty."])
essay('Capabilities and information flow', 'CAMEL', [
 "Prompt injection, where instructions hidden in retrieved data hijack an agent, is the defining security problem of agents. Two 2025 systems address it by making the agent's plan a program whose data flow can be checked. " + a('CaMeL', CAMEL) + ", from Google DeepMind, has a privileged model write a program from the user's trusted query only; untrusted data is handled by a quarantined model that cannot call tools; and a custom interpreter attaches capabilities to every value and enforces policies when tools are called. In the AgentDojo benchmark it solved 77% of tasks with provable security, against 84% for an undefended system.",
 "Microsoft's " + a('FIDES', FIDES) + " formalizes the same idea as information-flow control: values carry confidentiality and integrity labels, the planner tracks them, and policies are enforced deterministically. The paper characterizes which properties dynamic taint tracking can enforce and adds primitives for hiding information from the model selectively.",
 "Both are, in effect, languages for agents with security types. A model-first language can build this in: labels on values from untrusted sources, capabilities required for effects, and a checker that rejects a program in which untrusted data can reach a sensitive call. The guarantees then hold however the model behaves, which is the only kind of guarantee that survives prompt injection."])
essay('Legibility as a safety property', 'OVERSIGHT', [
 "Human readability had one job that the earlier parts did not replace: letting people see what a system is doing. The May 2026 study of " + a('emergent agent languages', EMERGENT) + " found agents on Moltbook proposing new languages for token efficiency and, in 59 of 518 cases it kept, explicitly for evading human oversight, and found that all of them could be learned in context by other models from a description. A language designed to be unreadable to people is also one in which misbehavior is harder to notice.",
 "There are older reasons for caution. " + a('Asleep at the Keyboard?', ASLEEP) + " (2021) found that about 40% of Copilot's completions in security-relevant scenarios were vulnerable, and " + a('Grounded Copilot', GROUNDED) + " (2022) observed that programmers accepted generated code in an \"acceleration\" mode with little reading. Code that is not read is not reviewed.",
 "The answer is not to make machine code readable but to keep a readable layer that is authoritative: the specification, the effects a program may perform and the policy it is checked against. These should be short, in plain language where possible, and enforced mechanically. The implementation can then be as machine-oriented as is useful, because what matters about it is checked."])

# Part 11
opener(11, 'A design checklist', 'BUILD', 'What to build, in order.')
lines('The surface', [
 ('Grammar', 'Context-free and unambiguous, LL(1) or close to it, so any prefix can be checked in constant time per token.'),
 ('Lexical rules', 'Whitespace-insensitive; delimiters that are single tokens in common vocabularies; no significant indentation.'),
 ('Canonical form', 'One construct per concept and a formatter that makes the text of a program unique.'),
 ('Names', 'Keep descriptive names; they are cheap and models rely on them.'),
 ('Comments', 'An unconstrained comment channel the checker ignores, where the model can plan.'),
 ('Familiarity', 'Borrow syntax and names from the languages the model knows best, or define the language as a subset of one.'),
 ('A human view', 'A reversible projection into a readable form, as SimPy does for Python.')])
lines('The semantics', [
 ('Types', 'Static, explicit on every definition and lambda, no overloading or implicit conversion, few generic built-ins.'),
 ('Effects', 'Pure by default; actions in the world declared in types and visible to the runtime.'),
 ('Security labels', 'Values from untrusted sources carry labels; effects require capabilities.'),
 ('Bounded evaluation', 'Fuel and depth limits reported as diagnostics; general loops optional.'),
 ('Determinism', 'No hidden nondeterminism; randomness, time and concurrency as explicit effects.'),
 ('Specifications', 'Pre- and postconditions, properties and examples in the syntax, checked by tests or a verifier.'),
 ('Holes', 'A first-class hole with a description and tests, filled and cached by the toolchain.')])
lines('The toolchain', [
 ('Checker as an API', 'Parse and type-check in milliseconds, report all independent errors, run in process.'),
 ('Diagnostics', 'JSON with a stable code, location, form, expected and actual types, a hint and the failing test.'),
 ('Grammar export', 'Publish the grammar in a format constrained-decoding engines accept, such as EBNF for XGrammar or llama.cpp.'),
 ('Test runner', 'Deterministic, sandboxed, with input-output tests that a universal verifier can run.'),
 ('Compiler', 'Lower to an existing, trusted target: Wasm, LLVM IR, C or a verified compiler\'s input.'),
 ('Content addressing', 'Identify definitions by hashes of their normalized trees, for caching and deduplication.'),
 ('Specification checks', 'Mutation testing of specifications and property-based tests, so vacuous specifications are caught.')])
lines('Teaching the model', [
 ('1. In context', 'A one-page specification and a few examples. Frontier models learn libraries this way; a 9B model in part 3 managed 3 of 20 tasks.'),
 ('2. Constrained decoding', 'Use the grammar, and the types if decidable, to rule out invalid programs at generation time.'),
 ('3. Translated data', 'Translate a corpus with tests from Python and keep what passes (MultiPL-T).'),
 ('4. Reinforcement learning', 'Train against the checker and test runner with verifiable rewards (Agnostics, RLEF).'),
 ('5. Specification data', 'Pair programs with specifications and certificates of their strength, so the model learns to write both.'),
 ('6. Evaluation', 'Held-out tasks in the new language, cost in tokens and attempts, and vacuity checks, not just pass rates.')])
code('A program with its specification', """; A sketch of what a model-first module could carry: the requirement in plain words,
; a specification the toolchain checks, the effects it may perform, and the code.
(module dedupe
  (requires "Remove repeated adjacent records; keep the first of each run.")
  (spec dedup_adj ((xs (List Int))) (List Int)
    (example (list Int 1 1 2 2 2 1) (list Int 1 2 1))
    (example (list Int) (list Int))
    (property (fn ((ys (List Int))) Bool (<= (len (dedup_adj ys)) (len ys))))
    (property (fn ((ys (List Int))) Bool (= (dedup_adj (dedup_adj ys)) (dedup_adj ys)))))
  (effects none)
  (def dedup_adj ((xs (List Int))) (List Int)
    (if (<= (len xs) 1) xs
      (if (= (get xs 0) (get xs 1))
          (dedup_adj (rest xs))
          (cons (get xs 0) (dedup_adj (rest xs)))))))""",
 'Not implemented in Tern, which has only the def form; the module, spec and effects forms illustrate the checklist. The properties are the kind that property-based testing and DafnyCert-style mutation checks can test: a wrong implementation that passes both examples is likely to violate idempotence or the length bound.')
essay('What to build first', 'ORDER', [
 "The order of work follows from the evidence. Build the checker first, with structured diagnostics, because it is the language's training signal, its constrained-decoding source and its main interface. Then the test runner and the compiler to an existing target. Then a specification of one or two pages, a grammar for constrained decoding and a set of tasks with tests, and measure a model writing the language in context, as part 3 does. Expect to need translated data or reinforcement learning for anything but the largest models.",
 "Resist novelty in the surface. Every unfamiliar construct costs accuracy until the model has been trained on it, and the savings from terser syntax are about a tenth. Put novelty in the semantics instead: effects, labels, specifications, bounded evaluation and holes are where a language for models can do what Python cannot.",
 "And keep people in the loop at the right layer. The parts of the program people should read are its requirement, its specification, its effects and its policy. Make those short and readable, check the rest mechanically, and treat any claim that code is \"verified\" as a claim about the specification as well as the code."])
