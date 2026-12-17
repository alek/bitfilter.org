# The generation experiment in part 3 of article 4.01, run from gen49b_guide.py via exec(). Data: D['llm'] (scripts/demo49.py, A).
from collections import Counter
LM = D['llm']; RW = LM['rows']; N = LM['n']
def passed_by(k): return sum(1 for r in RW if r['passed_at'] is not None and r['passed_at'] <= k)
P0, P1, P2 = passed_by(0), passed_by(1), passed_by(2)
FIRST_COMPILE_FAIL = sum(1 for r in RW if r['rounds'][0]['status'] == 'compile')
FIRST_TEST_FAIL = sum(1 for r in RW if r['rounds'][0]['status'] == 'test')
ALL_ATTEMPTS = [h for r in RW for h in r['rounds']]
CODES = Counter(cd for h in ALL_ATTEMPTS if h['status'] == 'compile' for cd in h['codes'])
TRUNC = sum(1 for h in ALL_ATTEMPTS if h['status'] == 'compile' and 'unclosed delimiter' in h['first'])
FINAL = [r['rounds'][-1] for r in RW if r['passed_at'] is not None]
SM = Counter(); [SM.update(h['smells']) for h in FINAL]
UNSAFE_ANY = [r['name'] for r in RW if any(h['smells']['unsafe'] for h in r['rounds'])]
CLIPPY = Counter(l for r in RW for l in r['clippy'])
BYNAME = {r['name']: r for r in RW}
PS = BYNAME['parallel_sum'].get('extra', {'failed': 0, 'cases': 0})
R1 = D['llm_run1']['passed_at']; R1P = [sum(1 for v in R1.values() if v is not None and v <= k) for k in (0, 1, 2)]

essay('An experiment: a small model writes Rust', 'EXPERIMENT', [
 f"To see these failure patterns first-hand, part A of scripts/demo49.py asked {LM['model']}, a 9-billion-parameter open model running locally through ollama (temperature 0, thinking mode off), to write {N} small Rust functions chosen to exercise ownership rather than algorithms: returning the longer of two string slices, a word iterator that yields slices of its input, a function returning two mutable references into one slice, a parallel sum over standard-library threads, get-or-insert into a HashMap, a memoizing cache that returns references into itself, a linked-list reversal, a tree walk, a parser with error handling and a breadth-first search.",
 "Each prompt gave the function's signature and a one-paragraph description, and asked for standard-library code only, with no main function. The harness appended hidden tests, compiled with rustc 1.93 and ran them. On failure, the model got up to two repair rounds, shown rustc's complete error output or the failing test's message, the same loop a coding agent runs. Every reply is cached in scripts/demo49_runs.json.",
 "This is a small, weak model by 2026 standards, and the point is not its score. Frontier models do far better on tasks like these. The point is to see, in plain view, the kinds of mistakes the literature describes and the kinds of fixes a model chooses when the compiler objects."])
table('Results', ['Task', 'First try', 'After 1 repair', 'After 2 repairs', 'First error'], [
 [r['name'].replace('_', ' '),
  *[('pass' if (r['passed_at'] is not None and r['passed_at'] <= k) else
     ({'compile': 'no compile', 'test': 'test failed'}[r['rounds'][min(k, len(r['rounds']) - 1)]['status']])) for k in (0, 1, 2)],
  (', '.join(sorted(set(r['rounds'][0]['codes']))) if r['rounds'][0]['status'] == 'compile' else ('—' if r['rounds'][0]['status'] == 'pass' else 'wrong answer'))]
 for r in RW] + [['Total passed', f'{P0}/{N}', f'{P1}/{N}', f'{P2}/{N}', '']],
 f"{LM['model']}, temperature 0, one sample per task (scripts/demo49.py, part A; tasks in scripts/demo49_tasks.py). \"other\" is a compiler error without an error code, usually a syntax error.")
essay('What went wrong', 'RESULTS', [
 f"The model passed {P0} of {N} tasks on the first try, {P1} after one repair and {P2} after two. {FIRST_COMPILE_FAIL} of the {N - P0} first-try failures did not compile and {FIRST_TEST_FAIL} compiled but gave wrong answers. Across all {len(ALL_ATTEMPTS)} attempts, the compiler errors were, by code: " + ', '.join(f'{k} ({v})' for k, v in CODES.most_common(8)) + f". {TRUNC} of the failed compilations were cut off mid-function because the model filled its output budget with comments arguing with itself about the borrow checker before finishing the code.",
 "The fixes followed the patterns described above. Asked for " + c('longest') + ", the model's first answer returned " + c("&'static str") + ", the 'static shortcut, and in its last repair defined the function twice. On " + c('two_mut') + " it wrote paragraphs of comments arguing that two mutable references into one slice cannot be had without unsafe code (they can, with " + c('split_at_mut') + "), then cast a read-only pointer from " + c('as_ptr()') + " into mutable references, which is undefined behavior, and ran out of output; its repaired version passed the tests with two unsafe blocks, although the prompt said not to use unsafe. On " + c('parallel_sum') + " the compiler rejected a borrowed slice escaping into " + c('thread::spawn') + " (E0521); the model fixed that by copying every chunk into a new vector with " + c('to_vec()') + " instead of using scoped threads. On " + c('concurrent_count') + " it chose " + c('Arc<Mutex<_>>') + ", then dropped the vector of thread handles before joining them (E0382) and could not untangle it.",
 f"Passing the hidden tests was not the same as being right. The parallel_sum that passed computes chunk boundaries wrongly at the end of the slice; on {PS['cases']} further combinations of length and thread count that the model never saw, it returned the wrong sum in {PS['failed']}. The compiler had removed every memory error and data race, and the program was still wrong a third of the time. Clippy, run on the passing code, flagged only style (" + ', '.join(sorted(CLIPPY)) + ").",
 f"One more lesson came from a mistake in the harness. The first run added the task's use line even when the model had already written it, so one task failed on a duplicate import (E0252); after the fix, the line numbers in every compiler message shifted by one, and with nothing else changed the repair rounds went differently: the first run passed {R1P[0]}, {R1P[1]} and {R1P[2]} tasks, the second {P0}, {P1} and {P2}. The first attempts were identical, but which repairs succeeded depended on details as small as that. For a small model, one run is a sample, not a measurement."])
