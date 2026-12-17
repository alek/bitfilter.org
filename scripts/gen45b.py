# Part 3 (an experiment with Tern) of article 3.09, run from gen45.py via exec().
import tern as TERN
PT = D['per_task']; GT = D['gen_tokens']; FE = D['tern_first_errors']
def g(k, f): return G[k][f]

opener(3, 'An experiment', 'TERN', 'A local model learns a new language from one page.')
essay('Method', 'METHOD', [
 f"Tern is a toy language written for this article to embody the checklist above. Its syntax is S-expressions, so the grammar has one rule for every form. Every parameter, return value and anonymous function has an explicit type. There are no loops or assignment, only recursion, map, filter and fold, and evaluation is bounded by fuel and a depth limit. The checker reports every error as a JSON object with a code, a location, the offending form, the expected and actual types and, where it can, a hint. The implementation (scripts/tern.py) is about 300 lines of Python.",
 f"The model is {D['model']}, a 9-billion-parameter open model served by ollama on the laptop, at temperature 0 with its thinking mode off. It had never seen Tern. Its only instruction was the one-page specification on the next page, including three example definitions. It was asked to write {N} small functions (sums, list reversal, Fibonacci, primality, merging sorted lists, binary representation and similar), each with three to five hidden tests, once in Python and once in Tern.",
 "After a failed attempt the model got up to two repair rounds, in one of two conditions. With structured feedback it received Tern's JSON diagnostic, or for a failed test the call, the expected value and the actual value. With bare feedback it received only \"The program does not compile\" or \"Wrong answer on a hidden test.\" Python got the same treatment, with Python's own error line as structured feedback. Every reply is cached in scripts/demo45_runs.json, so the results can be reproduced exactly."])
code('The whole specification', TERN.SPEC, 'This text, verbatim, was the model\'s system prompt for every Tern task (scripts/tern.py, SPEC).')
table('Results', ['Condition', 'Passed first try', 'After one repair', 'After two repairs', 'First try: did not compile', 'First try: wrong answer'], [
 [lbl, f"{g(k, 'first')}/{N}", f"{g(k, 'after1')}/{N}", f"{g(k, 'after2')}/{N}", str(g(k, 'compile_fail_first')), str(g(k, 'wrong_first'))]
 for lbl, k in (('Python, structured feedback', 'python/rich'), ('Python, bare feedback', 'python/bare'), ('Tern, structured feedback', 'tern/rich'), ('Tern, bare feedback', 'tern/bare'))],
 f"{D['model']}, temperature 0, one sample per task and condition (scripts/demo45.py, A). First attempts are identical within each language, since the prompt is the same; the conditions differ only in the feedback after a failure.")
image('Repair rounds', 'repair', 480, f"Tasks passed (of {N}) after zero, one and two repair rounds. Bright: Python with structured feedback. Mid gray: Tern with structured diagnostics. Dashed: Tern with bare feedback.")
exec(open(f'{ROOT}/scripts/gen45b_text.py').read())
