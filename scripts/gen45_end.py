# Part 12 (assessment), glossary, reading list and colophon of article 3.09, run from gen45.py via exec().
opener(12, 'Assessment', 'STATE', 'What is settled, what is open.')
table('Settled and open', ['Question', 'State of evidence', 'Main sources'], [
 ['Do models do worse in unfamiliar languages?', 'Settled: yes, sharply for hostile languages, moderately for regular ones', a('MultiPL-E', MULTIPLE) + ', ' + a('EsoLang-Bench', ESOLANG) + ', part 3'],
 ['Can the gap be closed with synthetic data?', 'Largely: translation with tests and RL against a verifier work', a('MultiPL-T', MULTIPLT) + ', ' + a('Agnostics', AGNOSTICS)],
 ['Does terser syntax pay?', 'Settled: about 10% fewer tokens, small next to failed attempts', a('SimPy', SIMPY) + ', ' + a('tokenmaxxing', TOKENMAX)],
 ['Should code models see grammar?', 'Promising, few replications', a('GrammarCoder', GRAMMARCODER) + ', ' + a('TokDrift', TOKDRIFT)],
 ['Grammar-constrained decoding', 'Mature and fast; distortion understood, rarely corrected in practice', a('XGrammar', XGRAMMAR) + ', ' + a('GAD', GAD)],
 ['Type-constrained decoding', 'Works for simple type systems; hard for real ones', a('Mündler et al.', TYPECONST)],
 ['Does structured feedback help repair?', 'Yes when feedback is informative; gains vary', a('Self-repair', SELFREPAIR) + ', ' + a('RustAssistant', RUSTASSIST) + ', part 3'],
 ['Verified code generation', 'Fast progress; Dafny > Verus > Lean; vacuity is the main risk', a('Vericoding', VERICODING) + ', ' + a('Verified but Vacuous', VACUOUS)],
 ['Validating specifications', 'Open: the central problem', a('Lahiri 2026', INTENT26) + ', ' + a('DafnyCert', DAFNYCERT)],
 ['Models as compilers', 'Open: decomposition helps, end to end is unreliable', a('LEGO-Compiler', LEGO) + ', ' + a('NeuComBack', NEUCOMBACK)],
 ['Effects and labels for agents', 'Working prototypes with provable properties', a('Quasar', QUASAR) + ', ' + a('CaMeL', CAMEL) + ', ' + a('FIDES', FIDES)],
 ['Spec-as-source development', 'Early: case studies, no controlled comparisons', a('SDD', SDD) + ', ' + a('SMART', DESIGNDOCS)]])
essay('Assessment', 'ASSESSMENT', [
 "The idea of a programming language that skips human readability and maps requirements straight to executable code splits into parts that fare very differently. Skipping the source and emitting machine code is the weakest: it is verbose, hard to check and gives up the reliability of compilers. Changing only the surface syntax to save tokens is real but small. The strong parts are semantic: languages with explicit types, effects, bounded evaluation and specifications, whose checkers give the model precise feedback and give people guarantees they can rely on without reading the code.",
 "The main obstacle to a new language is familiarity, and it is large. In this article's experiment a 9B model solved 18 of 20 tasks in Python and 3 of 20 in a regular new language learned from one page, mostly failing on surface form; structured diagnostics raised that to 5. Grammar-constrained decoding addresses exactly those surface errors, and the known recipe of translated data plus reinforcement learning against the checker can close more of the gap. A new language therefore pays off when its checker can do something the incumbent's cannot, as with Quasar's effects, CaMeL's capabilities or Dafny's verifier, and not when it merely looks different.",
 "Human readability does not disappear; it moves. What people need to read is the requirement, the specification, the effects and the policy, and those should be designed to be short and clear. The unsolved problem is the one Lahiri puts at the center: knowing that a specification says what was meant. Until that is solved, \"requirements to code\" means requirements to a specification that a person has checked, and from there to code that a machine has."])
shout('Closing', 'CHECK|THE SPEC')
lines('Glossary', [
 ('AST', 'Abstract syntax tree: a program\'s structure without its surface spelling.'),
 ('Constrained decoding', 'Removing tokens at each step that would make the output invalid under a grammar or other constraint.'),
 ('Grammar-aligned decoding', 'Constrained sampling that matches the model\'s distribution conditioned on the constraint, not a locally renormalized one.'),
 ('Canonical form', 'A unique text for each program, produced by a formatter.'),
 ('Fuel', 'A budget of evaluation steps after which a program stops with a diagnostic.'),
 ('Effect', 'Something a program does besides computing a value, such as calling a tool or reading the clock.'),
 ('Information-flow control', 'Tracking labels on data to enforce where it may flow.'),
 ('Auto-active verification', 'Verification in which an automatic solver discharges obligations and the author supplies annotations.'),
 ('Vericoding', 'Generating code with a machine-checked proof that it meets a formal specification.'),
 ('Vacuous specification', 'A specification that admits wrong programs, so verifying against it proves little.'),
 ('Verified lifting', 'Translating code into a higher-level language and proving the translation equivalent.'),
 ('Typed hole', 'A placeholder in a program whose expected type the toolchain knows.'),
 ('RLVR', 'Reinforcement learning with verifiable rewards, such as tests passing.')])
lines('Reading list', [
 ('Syntax and tokens', a('SimPy', SIMPY) + '. ' + a('TokDrift', TOKDRIFT) + '. ' + a('GrammarCoder', GRAMMARCODER) + '. ' + a('Tokenmaxxing', TOKENMAX)),
 ('Familiarity and data', a('MultiPL-E', MULTIPLE) + '. ' + a('MultiPL-T', MULTIPLT) + '. ' + a('Agnostics', AGNOSTICS) + '. ' + a('EsoLang-Bench', ESOLANG) + '. ' + a('When Names Disappear', NAMES)),
 ('Decoding', a('SynCode', SYNCODE) + '. ' + a('XGrammar', XGRAMMAR) + '. ' + a('DOMINO', DOMINO) + '. ' + a('Grammar-Aligned Decoding', GAD) + '. ' + a('Type-constrained decoding', TYPECONST)),
 ('Feedback', a('Self-Debugging', SELFDEBUG) + '. ' + a('Self-repair', SELFREPAIR) + '. ' + a('RLEF', RLEF) + '. ' + a('Typed holes', HOLES)),
 ('Specifications and verification', a('Intent formalization', INTENT26) + '. ' + a('nl2postcond', NL2POST) + '. ' + a('Clover', CLOVER) + '. ' + a('AlphaVerus', ALPHAVERUS) + '. ' + a('Vericoding', VERICODING) + '. ' + a('Verified but Vacuous', VACUOUS) + '. ' + a('DafnyCert', DAFNYCERT)),
 ('Below the source', a('LLM Compiler', LLMCOMPILER) + '. ' + a('LEGO-Compiler', LEGO) + '. ' + a('SuperCoder', SUPERCODER) + '. ' + a('LLMLift', LLMLIFT)),
 ('Models in programs', a('LMQL', LMQL) + '. ' + a('DSPy', DSPY) + '. ' + a('SGLang', SGLANG) + '. ' + a('MTP', MTP) + '. ' + a('Agent-Native by Design', AGENTNATIVE) + '. ' + a('Parsel', PARSEL)),
 ('Agents', a('CodeAct', CODEACT) + '. ' + a('Quasar', QUASAR) + '. ' + a('CaMeL', CAMEL) + '. ' + a('FIDES', FIDES))])
sec('Colophon', f'''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 3.09, December 14, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written from the papers and documentation linked throughout; reported numbers are the authors' own. The Tern language (scripts/tern.py) was written for this article. The generation experiment (scripts/demo45.py) used {D['model']} through ollama on an Apple M4 laptop, at temperature 0 with thinking disabled, one sample per task and condition, on {N} tasks with tests (scripts/demo45_tasks.py); with so few tasks, differences of one or two tasks are not meaningful. Token counts use tiktoken and the Qwen2.5 tokenizer. The decoding example is an exact enumeration over a toy model.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('3.09', 'December 14, 2026', 'Programming languages for language-model authors: syntax, constrained decoding, types, specifications and code without human readers',
 'What to know to design a language that models write and machines check: the training-data gradient, token costs and canonical syntax, grammar- and type-constrained decoding, compiler feedback, verification-aware languages and vacuous proofs, models as compilers, languages with model calls as primitives, and code actions with effects and security labels, with an experiment in which a local model learns a new language from a one-page specification',
 'Article 3.09 of bitfilter: programming languages designed for LLM authors. SimPy, TokDrift, GrammarCoder, MultiPL-E, MultiPL-T, Agnostics, EsoLang-Bench, SynCode, XGrammar, DOMINO, grammar-aligned decoding, type-constrained decoding, typed holes, self-repair, RLEF, intent formalization, nl2postcond, Dafny, Verus, Lean, vericoding, Verified but Vacuous, DafnyCert, LLM Compiler, LEGO-Compiler, SuperCoder, verified lifting, LMQL, DSPy, SGLang, Jac and Meaning-Typed Programming, Parsel, CodeAct, Quasar, CaMeL and FIDES.',
 'CODE|FOR MODELS', 'A syntax tree whose branches end in a row of tokens, some of them masked out.', body)
os.makedirs(f'{ROOT}/issues/3/articles/09', exist_ok=True)
open(f'{ROOT}/issues/3/articles/09/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
