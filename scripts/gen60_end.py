# Part 10 (assessment), glossary, reading list, puzzle answers and colophon of article 4.12, run from gen60.py via exec().
opener(10, 'Assessment', 'STATE', 'What changed, what did not, and what to play with next.')
table('Settled and open', ['Question', 'State in December 2026', 'Main sources'], [
 ['Can computers settle famous finite problems?', 'Settled: yes, with checkable certificates (Pythagorean triples, Schur 5, Keller 7, empty hexagon, BB(5))', a('Heule', PYTH) + ', ' + a('bbchallenge', BB5)],
 ['Should we trust 200-terabyte proofs?', 'Mostly settled: trust moves to small verified checkers and proof assistants', a('Schur 5', SCHUR5) + ', ' + a('Coq BB5', BB5)],
 ['Is Life omniperiodic?', 'Settled 2023', a('Brown et al.', OMNI)],
 ['Is there an aperiodic monotile?', 'Settled 2023, with and without reflections', a('hat', HAT) + ', ' + a('spectre', SPECTRE)],
 ['Is Gerver\'s sofa optimal?', 'Claimed proof (2024), not yet published in a journal as far as we found', a('Baek', SOFA)],
 ['Can AI produce research-level proofs?', 'Yes, occasionally, as of 2026; checked by experts', a('unit distance', UNIT_ABW) + ', ' + a("Knuth's note", KNUTH_CYCLES)],
 ['Are "open problem" lists good AI benchmarks?', 'Contested: many problems are open through obscurity', a('Feng et al.', ERDOS_GEMINI) + ', ' + a('The Decoder', ERDOS_DECODER)],
 ['Can superhuman game AIs be made robust to adversaries?', 'Open; defenses so far fail', a('Tseng et al.', ROBUST_GO)],
 ['Do interactive puzzle benchmarks measure reasoning?', 'Contested: ARC-AGI-3 near saturation and rated flawed', a('ARC Prize', ARC_ASTRA) + ', ' + a('Epoch', ARC3_EPOCH)],
 ['Grundy\'s game, Collatz, BB(6)', 'Open, with no plausible method in sight', a('Flammenkamp', FLAMMENKAMP) + ', ' + a('Antihydra', ANTIHYDRA)]])
essay('Assessment', 'ASSESSMENT', [
 "The tradition Conway and Knuth built has had its best decade. Problems that had been open for forty to ninety years fell to the combination they pioneered: a precise statement, a clever reduction to a finite search, and a computer. What changed in the 2020s is the scale of the search, the standard of evidence, with certificates checked by small trusted programs and proof assistants, and the size of the community, which now includes volunteers coordinating on wikis and Discord servers as often as professors.",
 "What changed in 2025–26 is the arrival of a new kind of participant. Language models first embarrassed their makers by mistaking literature search for discovery, then produced genuine constructions that Knuth, Gowers and Alon checked and admired. The honest summary is that these systems are now good at the parts of the tradition that reward broad knowledge, tireless exploration and precise checking, and they remain fragile where a surface pattern points the wrong way: altered classics, adversarial positions, problems whose famous version they have memorized.",
 "The problems that resist are the ones that always did: questions equivalent to deep facts about arithmetic or computation, which no search can settle and no amount of literature contains. Grundy's game is still a game a child can play whose infinite behavior nobody understands. Conway would have found that reassuring. Knuth ended his 2026 note by asking readers to keep him out of the loop so he could get back to writing The Art of Computer Programming, which is where the next generation of these puzzles will come from."])
shout('Closing', 'PLAY|ON')
lines('Glossary', [
 ('Impartial game', 'Both players have the same moves from every position (Nim, Kayles).'),
 ('Partizan game', 'Left and Right have different moves (Hackenbush, Go, chess).'),
 ('Normal and misère play', 'The player who cannot move loses (normal) or wins (misère).'),
 ('Grundy value', 'The size of the Nim heap equivalent to an impartial position, computed by the mex rule.'),
 ('Nim-sum', 'Bitwise exclusive-or; the Grundy value of a sum of games.'),
 ('Octal game', 'A take-and-break game coded by digits saying what removing k tokens may leave.'),
 ('Surreal number', 'A number built by Conway\'s rule {L | R}; includes reals, ordinals and infinitesimals.'),
 ('Temperature', 'How much a player gains by moving first in a hot game.'),
 ('Strategy stealing', 'A proof that the first player wins, by contradiction, without exhibiting the strategy.'),
 ('Garden of Eden', 'A cellular-automaton configuration with no predecessor.'),
 ('Omniperiodic', 'Having oscillators of every period.'),
 ('Busy Beaver S(n)', 'The longest running time of a halting n-state, two-symbol Turing machine from a blank tape.'),
 ('Cryptid', 'A Busy Beaver candidate whose halting depends on an open mathematical problem.'),
 ('DRAT proof', 'A certificate of unsatisfiability: clauses each derivable by a simple rule, checkable by a small program.'),
 ('Exact cover', 'Choosing rows of a 0–1 matrix that cover every column exactly once; solved by Algorithm X.'),
 ('Einstein', 'A single tile that tiles the plane only aperiodically.')])
lines('Reading list', [
 ('The classics', a('Winning Ways', WINNING_WAYS) + '. ' + a('On Numbers and Games', ONAG) + '. ' + a('Genius at Play', ROBERTS) + '. ' + a('Unsolved Problems in Number Theory', GUY_UPINT) + '. ' + a('Gardner on Life', GARDNER_LIFE)),
 ('Knuth', a('TAOCP', TAOCP) + '. ' + a('Dancing Links', DLX) + '. ' + a("Claude's Cycles", KNUTH_CYCLES) + '. ' + a('Twenty questions for ChatGPT', KNUTH_GPT)),
 ('Games', a('Siegel, Combinatorial Game Theory', SIEGEL_CGT) + '. ' + a('Mathematical Go', BERLEKAMP_WOLFE) + '. ' + a('Misère quotients', PLAMBECK_SIEGEL) + '. ' + a('Hex, Inside and Out', HEX_BOOK) + '. ' + a('Adversarial policies in Go', ADV_GO)),
 ('Life and machines', a('Omniperiodicity', OMNI) + '. ' + a('Rendell', RENDELL) + '. ' + a('BB(5)', BB5) + '. ' + a('BusyBeaverWiki', BB6_WIKI) + '. ' + a('Rule 110', COOK110)),
 ('Search and proof', a('Pythagorean triples', PYTH) + '. ' + a('Schur five', SCHUR5) + '. ' + a('Keller', KELLER) + '. ' + a('Empty hexagon', HEXAGON) + '. ' + a('R(5,5) ≤ 46', R55)),
 ('Shapes', a('The hat', HAT) + '. ' + a('The spectre', SPECTRE) + '. ' + a("Gerver's sofa", SOFA) + '. ' + a('AlphaEvolve', ALPHAEVOLVE) + '. ' + a('Lonely runners', LONELY8)),
 ('Complexity', a('Games, Puzzles, and Computation', HEARN_DEMAINE) + '. ' + a('Nintendo', NINTENDO) + '. ' + a('Baba Is You', BABA) + '. ' + a('Magic', MTG) + '. ' + a('Sudoku', SUDOKU17)),
 ('Machines', a('Unit distance remarks', UNIT_ABW) + '. ' + a('Gemini on Erdős', ERDOS_GEMINI) + '. ' + a('ARC-AGI-3', ARC3) + '. ' + a('Alice in Wonderland', AIW) + '. ' + a('Quanta on Erdős and AI', ERDOS_Q)),
 ('In bitfilter', a('0.04 3-SAT and ETH', BF_SAT) + '. ' + a('0.06 NP-hard problems in AI agents', BF_NPHARD) + '. ' + a('0.08 Circle packing', BF_CIRCLES) + '. ' + a('0.13 Lean', BF_LEAN) + '. ' + a('1.04 Unsolved problems', BF_UNSOLVED) + '. ' + a('2.11 Limits of LLMs', BF_LIMITS))])
_wm = PZ['winning_moves_5_6_7']
def _desc(m):
    if m['move'] == 'remove': return f"remove {m['k']} from the heap of {m['heap']}, leaving {', '.join(map(str, m['result']))}"
    return f"split the heap of {m['heap']} into {m['k']} and {m['heap'] - m['k']}, leaving {', '.join(map(str, m['result']))}"
essay('Answers to the puzzle', 'ANSWERS', [
 f"Question 1. The Grundy values of single heaps start {', '.join(map(str, PZ['first'][:13]))}. The smallest heap with value 0, a second-player win, is {PZ['a1']}: from 3 you can move to 2, to 1, or split into 1 and 2, and those have values {PZ['first'][2]}, {PZ['first'][1]} and {PZ['first'][1]} ⊕ {PZ['first'][2]} = {PZ['first'][1] ^ PZ['first'][2]}, so 0 is missing. The next second-player heaps are {', '.join(map(str, PZ['second_player_wins_upto_399'][1:8]))}.",
 f"Question 2. The heaps 5, 6 and 7 have values {PZ['grundy_5_6_7'][0]}, {PZ['grundy_5_6_7'][1]} and {PZ['grundy_5_6_7'][2]}, with nim-sum {PZ['xor']}, so the player to move wins. There are exactly {len(_wm)} winning moves: " + '; '.join(_desc(m) for m in _wm) + ". Each leaves a position of nim-sum 0.",
 "Question 3 is open as far as we know. If you prove the values unbounded, the sequence cannot be periodic; if you find a period, write to us."])
sec('Colophon', f'''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 4.12, December 15, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written from the papers and pages linked throughout. DOIs were checked against Crossref and arXiv identifiers against the arXiv API; web pages returned a live page, except the ConwayLife wiki, which refuses automated requests and was checked through Internet Archive snapshots from 2025–26. Claims about recent AI results are reported from the announcements and from the mathematicians who checked them; we read Knuth's note and the ARC Prize and Epoch pages directly. The Busy Beaver and Ramsey material is treated in depth in article 1.08, olympiad results in 0.13, and FunSearch and the Tower of Hanoi debate in 0.06. Records are as of December 2026 and change quickly.</dd>
    <dt>Computations</dt><dd>scripts/demo60.py computes Grundy sequences and periods, Hackenbush values with a brute-force check on {HB['checked']:,} random sums, Life's glider and gun, the Gardens of Eden of the 3 × 3 and 4 × 4 tori, look-and-say lengths, all {PE['solutions_with_X_in_quarter']:,} pentomino rectangles by Algorithm X ({PE['seconds']:.0f} s), the new puzzle to 4,000 heaps, and Claude's construction for m = 3 to 41. The local-model probe used {LM['model']} through ollama with reasoning off, 30 replies in about a minute, cached in scripts/demo60_llm_cache.json; a scoring bug that accepted prefix matches was found and fixed before the results were tabulated, as described in part 7. Figures: scripts/art60.py.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('4.12', 'December 15, 2026', TITLE, SUBTITLE, DESC, 'PUZZLES|AND PLAY', 'A field of gliders drifting across a dark grid above four blue-and-red Hackenbush stalks rising from a ground line.', body)
os.makedirs(f'{ROOT}/issues/4/articles/12', exist_ok=True)
open(f'{ROOT}/issues/4/articles/12/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
