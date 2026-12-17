# Note, chronology and part 1 (the tradition: Gardner, Conway, Knuth, Berlekamp and Guy) of article 4.12, run from gen60.py via exec().
G = D['grundy']; HB = D['hackenbush']; LF = D['life']; LS = D['look_and_say']; PE = D['pentomino']; PZ = D['puzzle']; KC = D['claude_cycles']; LM = D['llm']

essay('A note before we start', 'A NOTE', [
 "This article is about a kind of mathematics that began as play and kept turning out to be serious: games you can analyze to the last move, cellular automata that compute, tilings that refuse to repeat, puzzles whose difficulty is itself a theorem. Its patron saints are John Horton Conway, who invented half of it, Donald Knuth, who wrote the algorithms for the other half, and Martin Gardner, who told the world about both. The question here is what that tradition looks like in 2026, after SAT solvers settled problems with proofs measured in petabytes, a volunteer collaboration pinned down the fifth Busy Beaver number in a proof assistant, and language models began to solve problems that Knuth and Erdős had posed.",
 "It is written to sit beside earlier bitfilter articles and not to repeat them. " + a('3-SAT and the exponential time hypothesis', BF_SAT) + " (0.04) covered complexity and games that take exponential time; " + a('NP-hard problems in AI agents', BF_NPHARD) + " (0.06) covered the Tower of Hanoi controversy, FunSearch and AlphaEvolve; " + a('Unsolved problems in computer science', BF_UNSOLVED) + " (1.04) covered the Busy Beaver and Ramsey theory in depth; " + a('Formal theorem proving in Lean', BF_LEAN) + " (0.13) covered olympiad results and machine-checked proofs. Where those topics come up, the text links back.",
 "Everything that can be computed cheaply is computed (scripts/demo60.py, a few minutes on a laptop): nim-values of classic games and their periods, Hackenbush values checked against brute-force play, Life's glider and gun, Gardens of Eden on a small torus, Conway's constant from the look-and-say sequence, all 2,339 pentomino rectangles by Knuth's Algorithm X, Claude's construction from Knuth's 2026 note checked for every odd size up to 41, and a small local language model on altered classic puzzles. One puzzle is new, composed for this article, with its answer in the appendix."])
lines('Play, proof and computation in eighteen dates', [
 ('1901', 'Charles Bouton solves Nim; Sprague (1935) and Grundy (1939) extend the theory to all impartial games.'),
 ('1956', 'Martin Gardner\'s Mathematical Games column begins in Scientific American; Guy and Smith compute the values of octal games.'),
 ('1967', 'Conway and Michael Paterson invent Sprouts in Cambridge.'),
 ('1970', 'Gardner publishes Conway\'s Game of Life; Bill Gosper\'s glider gun shows a pattern can grow forever.'),
 ('1974', 'Knuth\'s novelette Surreal Numbers names Conway\'s numbers; Gale publishes Chomp.'),
 ('1976', 'Conway\'s On Numbers and Games.'),
 ('1982', 'Berlekamp, Conway and Guy, Winning Ways for Your Mathematical Plays.'),
 ('1987', 'Conway\'s FRACTRAN and audioactive decay.'),
 ('1988', 'Connect Four solved: the first player wins.'),
 ('2000', 'Knuth\'s Dancing Links paper.'),
 ('2007', 'Checkers solved: a draw.'),
 ('2016', 'The Boolean Pythagorean triples problem falls to a 200-terabyte SAT proof.'),
 ('2020', 'Conway dies, April 11; Piccirillo shows the Conway knot is not slice.'),
 ('2023', 'The hat and spectre monotiles; Life proved omniperiodic; Othello claimed solved, a draw.'),
 ('2024', 'BB(5) = 47,176,870, checked in Coq; the empty hexagon theorem; R(5,5) ≤ 46.'),
 ('2025', 'AlphaEvolve\'s 593 spheres in 11 dimensions; lonely runner proved for eight runners; the GPT-5 Erdős episode.'),
 ('2026', 'Knuth\'s "Claude\'s Cycles"; an AI model disproves the Erdős unit distance conjecture; ARC-AGI-3.'),
 ('Now', 'Grundy\'s game, Sylver coinage after 16, Antihydra and the Collatz problem remain open.')])

opener(1, 'The tradition', 'PLAY|IS PROOF', 'Gardner\'s column, Conway\'s games, Knuth\'s algorithms.')
essay('A column that made mathematicians', 'GARDNER', [
 "For twenty-five years, from 1956 to 1981, Martin Gardner wrote Scientific American's Mathematical Games column. He was not a research mathematician, and that was the point: he chose problems for how much fun they were to think about, explained them without jargon, and printed readers' replies, so the column worked as a slow-motion research seminar with a million members. Hexaflexagons, polyominoes, Penrose tiles, public-key cryptography and the Game of Life all reached a general audience there first.",
 "The " + a('October 1970 column', GARDNER_LIFE) + " introduced Conway's Life and offered Conway's prize of fifty dollars for a pattern that grows without limit; within weeks Bill Gosper's group at MIT had the glider gun. That pattern of a problem in print, answered by an amateur with a computer, is the template for much of what follows, from the bbchallenge collaboration that settled the fifth Busy Beaver to the Erdős problems website.",
 "Gardner's spirit survives in the biennial " + a('Gathering 4 Gardner', G4G) + " and in " + a("Siobhan Roberts's biography of Conway", ROBERTS) + ", Genius at Play, which shows how much of Conway's work began as a game at the Cambridge common-room table."])
essay('Conway', 'CONWAY', [
 "John Horton Conway (1937–2020) moved between the deepest and the most playful mathematics without seeming to notice the boundary. He found the Conway group in the symmetries of the Leech lattice and, with Simon Norton, named " + a('monstrous moonshine', MOONSHINE) + " (1979), the conjectured link between the Monster group and modular functions. He also invented Sprouts, Phutball, the Doomsday rule for computing the day of the week in your head, and the Game of Life, which for years he said he had come to dislike because it overshadowed everything else.",
 "His " + a('On Numbers and Games', ONAG) + " (1976) showed that one recursive definition, a game is a pair of sets of games, produces both the theory of two-player games and a number system containing the reals, the ordinals and infinitesimals. With Elwyn Berlekamp and Richard Guy he wrote " + a('Winning Ways for Your Mathematical Plays', WINNING_WAYS) + " (1982), the bible of combinatorial game theory, full of puns and of theorems.",
 "Late in life he even reached physics: the " + a('free will theorem', FREEWILL) + " with Simon Kochen (2006) argues that if experimenters' choices are not determined by the past, neither are particles' responses. He died of COVID-19 in April 2020. The problems he left, some with his own cash prizes attached, run through this article."])
essay('Conway\'s constant', 'AUDIOACTIVE', [
 "Start with 1 and read it aloud: one 1, written 11. Read that: two 1s, 21. Then 1211, 111221, 312211, and so on (" + a('OEIS A005150', OEIS_LAS) + "). In " + a('The weird and wonderful chemistry of audioactive decay', CONWAY_AUDIO) + " (1987) Conway proved that every string eventually splits into a compound of 92 'elements', which he named after the chemical elements from hydrogen to uranium, plus two transuranic ones that appear only in strings containing digits above 3. The lengths grow by a factor that tends to " + a("Conway's constant", OEIS_CONWAYC) + ", " + tex(r'\lambda \approx 1.303577') + ", the unique positive real root of a polynomial of degree 71.",
 "Our computation runs the sequence for 55 steps: the length reaches " + f"{LS['lengths'][-1]:,}" + " digits, only the digits " + ', '.join(LS['digits_ever']) + " ever appear from the start at 1, and the ratios of successive lengths oscillate around λ, the last three being " + ', '.join(f'{r:.5f}' for r in LS['ratios_last'][-3:]) + ".",
 "The theorem is a model of Conway's style: a silly game whose analysis needs a finite but large case check (Conway and Richard Parker did it by hand; the written proof was lost, and Shalosh B. Ekhad and Doron Zeilberger rechecked the theorem by computer in 1997), giving a precise algebraic number. The polynomial's degree, 71, is the number of 'common' elements that a long string eventually contains in fixed proportions."])
image('Look-and-say ratios', 'lookandsay', 300, f"Ratio of successive lengths of the look-and-say sequence from 1, for {len(LS['lengths']) - 1} steps (bright line), against Conway's constant λ ≈ 1.303577 (gray). The early ratios swing widely; after about 30 steps they stay within a fraction of a percent of λ. Computed by scripts/demo60.py.")
essay('Programs made of fractions', 'FRACTRAN', [
 "Conway's " + a('FRACTRAN', FRACTRAN) + " (1987) is a programming language whose programs are lists of fractions. Start with an integer n; find the first fraction f in the list with nf an integer; replace n by nf; repeat. Exponents of primes act as registers, and multiplication by a fraction adds to some registers while subtracting from others. Conway's fourteen-fraction PRIMEGAME, run from 2, produces exactly the powers of 2 whose exponents are the primes, in order. FRACTRAN is Turing complete.",
 "Behind the joke is a theorem. In 1972 Conway showed that generalized Collatz maps, which multiply n by a rational number depending on n mod m, can simulate any computation, so whether such a map eventually reaches 1 is undecidable in general; " + a('Kurtz and Simon', KURTZ_SIMON) + " (2007) proved that even the universally quantified version is undecidable. The original 3n+1 problem (" + a("Lagarias's survey", LAGARIAS) + ") is one instance of this class, which is why its resistance is not surprising: it sits in a family where no general method can exist.",
 "Terence " + a("Tao's 2019 theorem", TAO_COLLATZ) + " is the strongest result: almost all Collatz orbits, in the sense of logarithmic density, attain almost bounded values. It is a statement about typical numbers. A single number could still escape to infinity, or a second cycle could exist, and part 3 shows that the Busy Beaver hunt keeps running into Collatz-like machines whose fate nobody can decide."])
essay('Knuth', 'KNUTH', [
 "Donald Knuth's " + a('The Art of Computer Programming', TAOCP) + " turned recreational mathematics into a branch of computer science. Volume 4A (2011) and Volume 4B (2022), on combinatorial algorithms, are as much puzzle books as textbooks: their exercises include Langford pairs, polyomino packings, word rectangles, knight's tours and thousands more, each solved and timed. Volume 4B is devoted to backtracking, dancing links and satisfiability, the three tools that settled many of the problems in part 4.",
 "His " + a('Dancing Links', DLX) + " paper (2000) made a small trick famous: to undo the removal of an element x from a doubly linked list you only need x's own pointers, so a backtracking search can delete and restore choices in constant time. Algorithm X, the generic search for exact covers built on it, solves Sudoku, pentomino packings and N-queens with the same forty lines. Knuth also gave the surreal numbers their name, in a 1974 novelette in which two people rediscover Conway's theory on a beach.",
 "In April 2023 Knuth " + a('posed twenty questions to ChatGPT', KNUTH_GPT) + " through a graduate student and published the answers, concluding that he would leave such research to others and devote his time to 'concepts that are authentic and trustworthy'. Three years later he published the note discussed in part 7, which begins with 'Shock! Shock!'."])
code('Algorithm X, in Python', '''def solve(X, Y, solution):
    """X: column -> set of rows covering it; Y: row -> list of columns."""
    if not X:
        yield list(solution); return
    c = min(X, key=lambda c: len(X[c]))     # fewest choices first
    for r in list(X[c]):
        solution.append(r)
        removed = cover(X, Y, r)
        yield from solve(X, Y, solution)
        uncover(X, Y, r, removed)             # the "dancing" step
        solution.pop()

def cover(X, Y, r):
    cols = []
    for j in Y[r]:
        for i in X[j]:
            for k in Y[i]:
                if k != j: X[k].remove(i)
        cols.append(X.pop(j))
    return cols

def uncover(X, Y, r, cols):
    for j in reversed(Y[r]):
        X[j] = cols.pop()
        for i in X[j]:
            for k in Y[i]:
                if k != j: X[k].add(i)''', f"Knuth's Algorithm X with dictionaries of sets in place of linked lists. Columns are the 60 cells plus the 12 piece names; rows are the {PE['rows']:,} placements, with the X pentomino restricted to one quarter of the box so that each of the four symmetric copies of a solution is counted once. It finds all {PE['solutions_with_X_in_quarter']:,} ways to tile a 6×10 rectangle in {PE['seconds']:.0f} seconds of pure Python.")
image('Pentominoes in a box', 'pentomino', 300, f"The first of the {PE['solutions_with_X_in_quarter']:,} 6×10 pentomino rectangles found by Algorithm X, each of the twelve pieces a different gray. The count, known since computer searches of the 1960s, is a standard benchmark for exact-cover solvers.")
essay('Berlekamp and Guy', 'WINNING', [
 "Elwyn Berlekamp (1940–2019) was a coding theorist (his algorithm for decoding Reed–Solomon codes, the codes used on compact discs, is still taught) who spent much of his life on games. He turned Go endgames into exact arithmetic, played dots-and-boxes at a level nobody else could, and co-founded the theory of hot games described in part 2.",
 "Richard Guy (1916–2020), who kept doing mathematics past his hundredth birthday, wrote " + a('Unsolved Problems in Number Theory', GUY_UPINT) + ", a catalog of open questions that has outlived several generations of the problems in it. With Cedric Smith he computed, in " + a('1956', GUY_SMITH) + ", the values of a whole family of 'octal' games, and found that many of them become periodic after a long irregular start, the first sign that simple rules hide long transients.",
 "Together with Conway they made combinatorial game theory a field, and the field now has its textbooks (" + a("Siegel's Combinatorial Game Theory", SIEGEL_CGT) + ", 2013), its open-problem lists and its computers. Part 2 works through its central ideas with code."])
