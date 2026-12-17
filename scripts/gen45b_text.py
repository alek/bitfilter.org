# Analysis pages of part 3 of article 3.09, run from gen45b.py via exec(). Numbers from scripts/demo45_out.json.
RX = D['repair_example']
essay('What the results show', 'RESULTS', [
 f"The familiarity penalty dominated. The model solved {g('python/rich', 'first')} of {N} tasks in Python on the first try and {g('tern/rich', 'first')} in Tern. Repairs barely moved Python, whose failures were wrong answers on edge cases rather than errors. In Tern, structured diagnostics raised the total to {g('tern/rich', 'after2')} after two rounds, and bare feedback to {g('tern/bare', 'after2')}. Structured diagnostics recovered two tasks and bare feedback one: a difference in the expected direction, too small to mean much on its own, and in either case only a small part of the gap.",
 f"The failures were almost all about form, not logic: {g('tern/rich', 'compile_fail_first')} of the {N - g('tern/rich', 'first')} failed first attempts did not compile. The model wrote / for division, the Lisp quote '() for an empty list, and let*, all features of languages it knows and none in the specification. Several replies began with a correct definition and then rambled into commentary and second attempts until they hit the output limit, leaving unbalanced parentheses. When the model did produce a program that compiled on the first try, it passed the tests in 3 of 5 cases.",
 "Three readings follow. A small model does not learn even a regular new language reliably from one page; its priors from Lisp and Python win. Grammar-constrained decoding would have removed most of these failures outright, since unbalanced parentheses, quotes and unknown operators are exactly what a parser rejects, which is the argument of part 5. And the diagnostics matter only once the model is close: hints such as 'integer division is (div a b)' fixed programs that were one token away from correct, but did not rescue programs that were structurally confused."])
code('A repair that worked', f"""; attempt 1 (status: {RX[0]['status']})
{RX[0]['src']}

; diagnostic returned to the model
{json.dumps(json.loads(RX[0]['feedback']), indent=1)}

; attempt 2 (status: {RX[-1]['status']})
{RX[-1]['src']}""",
 'max_list in Tern (scripts/demo45_runs.json). The model wrote a literal in call position, borrowed from its idea of a minimum integer; the diagnostic named the form and said an Int is not a function, and the model replaced it with the first element.')
table('First-attempt errors in Tern, by code', ['Diagnostic code', 'Count', 'Typical cause'], [
 [k, str(v), {'E_SYNTAX': "Quote '() or brackets from other languages", 'E_PARSE': 'Unbalanced parentheses, often after rambling past the output limit',
  'E_TYPE': 'Bool used as Int, Str used as a list', 'E_UNBOUND': 'Operators such as / that Tern lacks', 'E_ARITY': 'Variadic calls such as (+ a b c)',
  'E_NOT_FN': 'A literal in call position', 'E_TYPE_SYNTAX': 'A type written in an unsupported form', 'wrong answer': 'Compiled, failed a test'}.get(k, '')]
 for k, v in sorted(FE.items(), key=lambda kv: -kv[1])],
 f'Classification of the first failed attempt for each of the {N - g("tern/rich", "first")} failing tasks, by Tern\'s diagnostic code.')
essay('Limits of the experiment', 'CAVEATS', [
 f"This is a small test: one 9B model, {N} short tasks, one sample each, at temperature 0. Differences of one or two tasks are within noise, and the comparison of structured and bare feedback ({g('tern/rich', 'after2')} against {g('tern/bare', 'after2')}) is suggestive, not established. Frontier models learn in context far better, as the library and agent-language studies in part 2 suggest; the result here is a lower bound on what a specification alone achieves.",
 "Two things were changed during the work, and both are disclosed. The first run had a bug in the test harness: replies with an unclosed code fence were passed to the checker with the fence, so seven programs failed for a reason that had nothing to do with the model. The fixed harness reused the cached replies, so first attempts are unchanged. Second, after reading the first run's errors I added hints for the commonest borrowed constructs (/, %, quote, let*, car and similar). That is ordinary language design, learning from users' errors, but it means the repair rounds used a checker tuned on these tasks. Repair replies were also capped at 400 tokens rather than 700, to keep the run within its time budget.",
 "Even so, the shape of the result is clear and matches the literature: a new language costs a great deal of accuracy at first, mostly through surface errors; enforcing the grammar and giving precise diagnostics address exactly those; and closing the rest of the gap takes data or training, as in MultiPL-T and Agnostics."])
