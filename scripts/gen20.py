# Article 1.08: the top unsolved problems in computer science, as of November 2026.
import json, sys, os, importlib
sys.path.insert(0, os.path.dirname(__file__))
import helpers11 as h
importlib.reload(h)
from helpers11 import essay, image, table, lines, quote, shout, opener, sec, head
ROOT = '/Users/alek/apps/bitfilter-zine'
CD = json.load(open(f'{ROOT}/scripts/cs_data.json'))

def a(text, ref):
    if ref.startswith('http'): url = ref
    elif ref.startswith('10.'): url = f'https://doi.org/{ref}'
    else: url = f'https://arxiv.org/abs/{ref}'
    return f'<a href="{url}">{text}</a>'
n0 = lambda x: f'{x:,}'
pc = lambda x: f'{100 * x:.0f}%'
ANT_ETH = 'https://github.com/anthropics/formal-math/blob/main/eth/paper.pdf'
OAI_ETH = 'https://github.com/openai/math/blob/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/paper.pdf'
OAI_MATH = 'https://github.com/openai/math'
AARONSON_UGC = 'https://scottaaronson.blog/?p=10232'

essay('A note before we start', 'A NOTE', [
 "Every field has a list of problems it cannot solve. Computer science's is unusual in two ways. Its central problem, whether P equals NP, is a question about the limits of the field's own tools: whether finding is harder than checking. And many of its other open problems are nodes in a web of implications: solving one would settle dozens of others.",
 "This article is a map of that list as it stands in November 2026, a moment when it is changing faster than at any time in decades. In September and October, papers posted by people and by machines claimed to settle several famous conjectures: the 3SUM and APSP hypotheses fell, the Exponential Time Hypothesis was claimed refuted by two AI labs independently, and a proof of the Unique Games Conjecture is being checked by the people who formulated it. Most of the list is still open, including everything at the top.",
 "We go through complexity theory, algorithms, combinatorics, cryptography, quantum computing, learning theory and the theory of programs, stating each problem precisely, giving the best known results and the barriers, and saying plainly which recent claims have been verified and which have not. We also ran two small experiments, on where hard instances of satisfiability live and on the Busy Beaver function."],
 "Claims released by AI labs are reported as claims, with their formalization status, until experts have reviewed them. arXiv identifiers were checked against arXiv and DOIs against Crossref; other primary documents were fetched directly. Figures are current to November 9, 2026.")

# Part 1
opener(1, 'The situation', 'THE|SITUA|TION', 'An old list, and an autumn of claims.')
lines('Autumn 2026', [
 ('Feb 2025', 'Ryan Williams shows any time-t computation can be simulated in about √t space, the first big advance in 50 years.'),
 ('Sep 2025', 'The bbchallenge collaboration publishes a computer-verified proof that BB(5) = 47,176,870.'),
 ('May 2026', 'Mathematicians publish a verified digest of an AI-generated counterexample to Erdős\'s unit distance conjecture.'),
 ('Sep 2026', 'Fei, Minzer and Wang prove the 4-to-1 games conjecture. RSA-260 and RSA-896 are factored with AI-written GPU code.'),
 ('Oct 5, 2026', 'Alman and Vassilevska Williams refute the 3SUM and APSP hypotheses.'),
 ('Oct 2, 2026', 'An OpenAI model proves ω ≤ 9/4 for matrix multiplication; humans re-prove it within three weeks.'),
 ('Oct 6, 2026', 'OpenAI releases 721 machine-generated manuscripts, including a claimed proof of the Unique Games Conjecture.'),
 ('Oct 26, 2026', 'Anthropic and OpenAI each release a paper claiming to refute the Exponential Time Hypothesis.'),
 ('Nov 6, 2026', 'Vassilevska Williams and Zamir refute the k-Clique hypothesis.')])
table('The board', ['Problem', 'Status, November 2026'], [
 ['P vs NP', 'Open. No credible claim. Three proven barriers.'],
 ['NP vs coNP, P vs PSPACE, L vs P', 'Open.'],
 ['Explicit circuit lower bounds', 'Best for NP-type functions: about 3.1n gates.'],
 ['BPP = P', 'Open; follows from circuit lower bounds.'],
 ['L = RL = BPL', 'Claimed by an OpenAI model; unformalized, unreviewed.'],
 ['Unique Games Conjecture', 'Claimed proof (OpenAI); under expert review.'],
 ['ETH, SETH', 'Claimed refuted by two labs; Lean proof in one; under review.'],
 ['3SUM, APSP, k-Clique hypotheses', 'Refuted (Oct–Nov 2026, human authors).'],
 ['Matrix multiplication ω', 'ω ≤ 9/4 (Oct 2026), AI-found, reproved by humans; ω = 2 open.'],
 ['One-way functions exist', 'Open; would imply P ≠ NP.'],
 ['BQP vs NP, BQP vs PH', 'Open; separated only relative to oracles.'],
 ['Quantum PCP', 'Open; NLTS proved 2022; good qLTCs claimed Sep 2026.'],
 ['Why deep learning generalizes', 'Open; no predictive theory.']],
 'Sources in Parts 2 to 13.')
essay('Why the list is a web', 'IMPLICATIONS', [
 "Most of the problems in this article are connected. If P equals NP, one-way functions do not exist and most of cryptography is impossible. If one-way functions exist, then natural proofs cannot show P ≠ NP. Strong enough circuit lower bounds imply that randomness can be removed from every efficient algorithm. A faster algorithm for satisfiability, by Williams's connection, implies a circuit lower bound. Solving any one problem moves many others.",
 "Fine-grained complexity built the densest part of the web: hundreds of conditional lower bounds resting on a few hypotheses. Anthropic's ETH paper counts more than 800 papers with results proved only under ETH or a hypothesis implying it. When the hypotheses moved in October, the web moved with them, which is why a pair of papers about an algorithm with no practical use was the most consequential event of the year in the theory of computing.",
 "The barriers are part of the web too. Relativization, natural proofs and algebrization are theorems saying that whole families of proof techniques cannot resolve P vs NP. They are why the central problems have resisted for fifty years, and why the progress described here mostly happens at the edges: in restricted models, in conditional statements, or in problems that turned out easier than believed."])
essay('Machines in the proofs', 'PROVENANCE', [
 "The autumn's claims came in two kinds. Some were human results with machine assistance: Alman and Vassilevska Williams's refutation of 3SUM and APSP credits Claude with finding the core algorithm, with the main results checked in Lean. Others were released by the labs themselves, written by models with limited human involvement. OpenAI's " + a('repository', OAI_MATH) + " of 721 manuscripts warns that “some of the unformalized results could have issues”; about 42% of its top-line results are formalized.",
 "Formalization changes what review means. A Lean proof checked by the proof assistant's kernel cannot contain a logical error in the formalized part. It can still formalize the wrong statement. Anthropic's ETH paper says that whether its Lean definitions capture the hypothesis is something “no machine can check.” Review of these papers is therefore partly review of definitions, which a small number of experts can do quickly, and partly of the unformalized parts, which take longer.",
 "Reactions have been mixed. Mark Braverman told Quanta that “math by press release is not that healthy for math.” Dana Moshkovitz, presenting the claimed Unique Games proof after studying it with Subhash Khot, Johan Håstad and Dor Minzer, wrote that it was “not written in a way that's especially readable to human mathematicians,” and titled her talk " + a('“The Unique Games Conjecture – Proved (!!?)”', AARONSON_UGC) + ". In this article a claim counts as settled only when it has been reviewed; until then it is marked as a claim."])

# Part 2
opener(2, 'P versus NP', 'P VERSUS|NP', 'The central question, and why it resists.')
essay('The question', 'QUESTION', [
 "P is the class of problems a computer can solve in time polynomial in the size of the input. NP is the class whose solutions can be checked in polynomial time. Every problem in P is in NP. The question is whether the converse holds: whether every problem whose solutions are easy to check is also easy to solve. The Clay Mathematics Institute's " + a('statement', 'https://www.claymath.org/millennium/p-vs-np/') + ": “If it is easy to check that a solution to a problem is correct, is it also easy to solve the problem?” It is one of the seven Millennium Prize Problems and is still listed as unsolved.",
 "Satisfiability is the canonical NP problem. Given a formula in n Boolean variables, decide whether some assignment makes it true. Checking an assignment is easy; trying all 2ⁿ is not. Since 1971 thousands of problems, in scheduling, routing, protein folding and verification, have been shown NP-complete: a polynomial-time algorithm for any one would give one for all. Whether such an algorithm exists is the question.",
 "Almost everyone believes P ≠ NP. Scott Aaronson's " + a('survey', '10.1007/978-3-319-32162-2_1') + " gives the reasons: the failure of fifty years of effort to find fast algorithms, the structure of the problems, and the absurd consequences of equality, including that finding proofs of theorems would be about as easy as checking them. Lance Fortnow's " + a('fifty-year review', '10.1145/3460351') + " calls it “the possibility of the impossible.” Belief is not proof, and the October claims about ETH are a reminder that strongly held hardness beliefs can fail."])
essay('Three barriers', 'BARRIERS', [
 "Three theorems explain why P vs NP is hard to prove. Theodore Baker, John Gill and Robert Solovay showed in " + a('1975', '10.1137/0204037') + " that there are oracles relative to which P = NP and others relative to which P ≠ NP. Any proof technique that works equally in the presence of any oracle, such as diagonalization or simulation, the techniques that separated other complexity classes, cannot settle the question.",
 "Alexander Razborov and Steven Rudich showed in " + a('1997', '10.1006/jcss.1997.1494') + " that if pseudorandom functions exist, no “natural” proof can prove strong circuit lower bounds. A natural proof identifies a property that most functions have and that is easy to test, and shows the hard function has it while easy functions do not. Nearly every circuit lower bound known at the time was natural. The barrier has a sting: if cryptography is possible, the usual way of proving hardness cannot work.",
 "Aaronson and Avi Wigderson's " + a('algebrization', '10.1145/1490270.1490272') + " barrier of 2009 extended relativization to the arithmetization techniques behind results like IP = PSPACE. A proof of P ≠ NP must therefore be non-relativizing, non-naturalizing and non-algebrizing at once. Known techniques that are all three exist, but none has come close."])
essay('Routes that remain', 'PROGRAMS', [
 "Ketan Mulmuley and Milind Sohoni's geometric complexity theory proposed to separate classes by representation theory, finding obstructions in the symmetries of the permanent and determinant. It suffered a setback in 2016, when Peter Bürgisser, Christian Ikenmeyer and Greta Panova proved that its simplest form, " + a('occurrence obstructions', '1604.06431') + ", cannot work. It remains a long-term program with no Boolean consequences yet.",
 "The most productive route of the past fifteen years runs through algorithms. Ryan Williams showed in 2011 that a slightly faster-than-brute-force algorithm for satisfiability of a circuit class implies a lower bound against that class, and used it to prove " + a('NEXP ⊄ ACC⁰', '10.1145/2559903') + ". The route evades the natural-proofs barrier, because the algorithm exploits the specific structure of the circuits. It is also why the October ETH claims matter for lower bounds: both papers derive from their algorithms that some function in E^NP needs superlinear circuits.",
 "The third route is meta-complexity: the complexity of problems about complexity, such as finding the smallest circuit for a function. Part 10 describes how it has tied cryptography to the hardness of Kolmogorov complexity. None of the three routes has produced a credible claim about P vs NP. Anthropic's ETH paper says explicitly: “our result does not bear on the P vs NP question directly.”"])
essay('If it were settled', 'CONSEQUENCES', [
 "A proof that P ≠ NP would confirm what almost everyone believes and change little in practice: problems believed hard would be proved hard. Its value would be in the method, which would have to overcome all three barriers and would almost certainly give much more, circuit lower bounds, derandomization, perhaps a foundation for cryptography.",
 "A proof that P = NP would change everything only if the algorithm were efficient in practice. An algorithm running in n¹⁰⁰ time would be a theoretical earthquake and a practical non-event. Donald Knuth has argued that P = NP is possible for exactly this reason. Most researchers think it is not, but the October claims about ETH show how a hardness belief can fail without anything changing in practice: their 3-SAT algorithm, the Anthropic paper says, beats brute force only when n exceeds 10^10000.",
 "Ryan Williams once estimated the probabilities of several conjectures in " + a('a published essay', '10.1007/978-3-319-91908-9_2') + ". According to Anthropic's ETH paper, which cites it, he put ETH at 70% likely and SETH at 25%. The estimates were not about P vs NP, which he and nearly everyone else put far higher, but they show that the people closest to these hypotheses held them with less confidence than the literature built on them might suggest."])

# Part 3
opener(3, 'Circuit lower bounds', 'CIRCUIT|LOWER|BOUNDS', 'Proving that functions are hard to compute.')
essay('Linear and stuck', 'CIRCUITS', [
 "A Boolean circuit computes a function with AND, OR and NOT gates. Claude Shannon showed in 1949 that almost every function of n inputs needs about 2ⁿ/n gates. Yet no one can name an explicit function in NP that provably needs more than a linear number. The record over the full binary basis is Jiatu Li and Tianqi Yang's " + a('3.1n − o(n)', '10.1145/3519935.3519976') + " (2022), up from Magnus Find and colleagues' " + a('(3 + 1/86)n', '10.1109/FOCS.2016.19') + " in 2016. Proving a superpolynomial bound for an NP function would prove P ≠ NP.",
 "The October ETH claims, if correct, move this frontier. Both papers derive, by Williams's method, that some function in E^NP needs superlinear circuits; OpenAI's states a bound of c·n log n gates. That would be the first superlinear lower bound for an explicit function in a natural class. It inherits the status of the algorithms it comes from: unreviewed.",
 "For larger classes, near-maximum bounds now exist. Lijie Chen, Shuichi Hirahara and Hanlin Ren proved in 2024 that " + a('symmetric exponential time', '10.1145/3618260.3649624') + " requires circuits of size 2ⁿ/n, via the range-avoidance problem; Zeyong Li gave a " + a('simplified version', '10.1145/3618260.3649615') + ". In July 2026 Ren and Williams extended near-maximum bounds to " + a('exponential time with Merlin–Arthur queries', '2607.09963') + ". The classes are large, but the bounds are as strong as bounds can be."])
essay('Restricted circuits', 'RESTRICTED', [
 "Progress has come from restricting the circuits. ACC⁰ circuits have constant depth and counting gates modulo fixed numbers. Williams's NEXP ⊄ ACC⁰ was extended by Cody Murray and Williams to " + a('quasi-polynomial nondeterministic time', '10.1145/3188745.3188910') + ". Whether NP has polynomial-size ACC⁰ circuits is open.",
 "Threshold circuits, with gates that compare a weighted sum to a threshold, model neural networks. Two layers of them already resist analysis. Daniel Kane and Williams proved " + a('super-linear gate', '10.1145/2897518.2897636') + " bounds for depth two and three in 2016; in March 2026 Lijie Chen, Avishay Tal and Yichuan Wang proved that a function in E^NP needs about " + a('n^2.5 gates', 'https://eccc.weizmann.ac.il/report/2026/039/') + " in depth-two threshold circuits. Whether NEXP has polynomial-size depth-two threshold circuits is open.",
 "Depth-three AND–OR circuits were stuck at 2^Ω(√n) since Ramamohan Paturi, Michael Saks and Francis Zane's " + a('2000 bound', '10.1007/pl00001598') + ". An OpenAI manuscript of September 2026 " + a('claims', OAI_MATH) + " a language in P that needs 2^ω(√n) gates; it is listed with a Lean badge in an unofficial index and has not been reviewed. Formulas, circuits that are trees, are stuck at about " + a('n³', '10.1137/S0097539794261556') + "; beating it is tied to the Karchmer–Raz–Wigderson conjecture, which would separate NC¹ from P."])
essay('Algebraic circuits', 'ALGEBRAIC', [
 "Algebraic complexity asks the same questions for polynomials computed with additions and multiplications. Leslie Valiant's " + a('1979 paper', '10.1016/0304-3975(79)90044-6') + " defined VP and VNP, algebraic analogs of P and NP, with the determinant and the permanent as their representative problems. The determinant is easy; the permanent is as hard as counting solutions to NP problems. VP ≠ VNP is Valiant's conjecture, and it is believed to be more accessible than P ≠ NP.",
 "In 2021 Nutan Limaye, Srikanth Srinivasan and Sébastien Tavenas proved the first " + a('superpolynomial lower bounds', '10.1109/focs52979.2021.00083') + " for constant-depth algebraic circuits, a barrier that had stood for decades, and as a corollary gave subexponential deterministic identity testing for such circuits. Michael Forbes extended it to all fields. The best bound for the permanent against the determinant is still quadratic: the m×m permanent needs determinants of size about " + a('m²/2', '10.1145/1374376.1374446') + "; an OpenAI manuscript claims Ω(m³) for the border version, which would still be polynomial.",
 "In November 2026 Nikolai Chukhin, Karthik Gajulapalli, Alexander Golovnev and Ivan Mihajlin proved an unconditional " + a('dichotomy', '2611.07972') + ": either nondeterministic exponential time needs Boolean circuits of size 2ⁿ/(2n), or a constant-free version of Valiant's conjecture holds over the integers. One of two long-sought lower bounds is true; the proof does not say which."])

# Part 4
opener(4, 'Time and space', 'TIME AND|SPACE', 'The first big move in fifty years.')
essay('Square-root space', 'SIMULATION', [
 "Time and space are the two basic resources. Any computation that uses s cells of memory runs in at most exponential time in s; any computation that runs in time t uses at most t cells. In 1977 John Hopcroft, Wolfgang Paul and Leslie Valiant showed that a multitape Turing machine running in time t can be simulated in " + a('space t/log t', '10.1145/322003.322015') + ". For almost fifty years nothing better was known.",
 "In February 2025 Ryan Williams posted " + a('Simulating Time With Square-Root Space', '2502.17779') + ": “every multitape Turing machine running in time t can be simulated in space only O(√(t log t)).” The result, published at STOC 2025, was the largest improvement to a basic complexity relation in decades. It also yields explicit problems solvable in linear space that need nearly quadratic time on multitape machines.",
 "Its engine was James Cook and Ian Mertz's algorithm for " + a('Tree Evaluation', '10.1145/3618260.3649664') + " in O(log n · log log n) space (2024). Tree Evaluation had been proposed as a problem that might separate logarithmic space from polynomial time; Cook and Mertz showed it can be done in almost logarithmic space by reusing memory that already holds data, an idea from catalytic computing."])
essay('Catalytic memory', 'CATALYTIC', [
 "Catalytic computing, introduced by Harry Buhrman and colleagues in " + a('2014', '10.1145/2591796.2591874') + ", gives an algorithm a large memory that is already full of data it must restore when it finishes. Surprisingly, such memory is useful: the algorithm can compute reversibly on top of the existing contents and undo its changes. Cook and Mertz's tree-evaluation algorithm uses this trick on its own working memory.",
 "The follow-ups came quickly. Yakov Shalunov showed circuits of size s can be evaluated in " + a('O(√(s log s)) space', '2504.20950') + ". In 2026 Vahid Asadi and Richard Cleve gave “the first " + a('polynomial-time, almost logarithmic-space', '2604.02606') + " algorithm for TreeEval,” and Alexandra Henzinger, Edward Pyne and Seyoon Ragavan gave catalytic tree evaluation " + a('from matching vectors', '2602.14320') + ". The structure of catalytic classes themselves is being mapped: Michal Koucký and colleagues " + a('collapsed', '10.1109/focs63196.2025.00025') + " several of them in 2025.",
 "An OpenAI manuscript claims one-tape machines can be simulated in " + a('T^(2/5) space', OAI_MATH) + ", “answering Williams's question for this model”; it is unformalized and unreviewed. A single-author claim to remove Williams's √log t factor has not been accepted. Williams has noted that pushing the simulation much further, toward t^ε space, would separate P from PSPACE."])
essay('What stays open', 'HIERARCHIES', [
 "Despite the progress, the basic separations are open. Is P different from PSPACE: are there problems solvable with polynomial memory that need more than polynomial time? Almost certainly, but no proof exists. Is L, logarithmic space, different from P? Tree Evaluation was the leading candidate for a separating problem, and it has now come within a factor of log^ε of L in polynomial time.",
 "The known separations come from hierarchy theorems: more time lets you solve more, and more space lets you solve more. They relativize, so by Baker, Gill and Solovay they cannot separate P from PSPACE. Williams's simulation gives only slightly superlinear time lower bounds for linear-space problems.",
 "The question for the next few years is whether the √t barrier is real. Removing the log factor, extending the simulation to random-access machines, or getting below √t would each be major results. The catalytic ideas that produced the 2025 breakthrough are young, and the field expects more from them."])

# Parts 5-13
exec(open(f'{ROOT}/scripts/gen20b.py').read())
exec(open(f'{ROOT}/scripts/gen20c.py').read())
# Part 14: our test
exec(open(f'{ROOT}/scripts/gen20_test.py').read())

# Part 15
opener(15, 'The list', 'THE|LIST', 'Twelve problems, a glossary and a reading list.')
lines('Twelve open problems', [
 ('1. P vs NP', 'Is every efficiently checkable problem efficiently solvable?'),
 ('2. Circuit lower bounds', 'A superlinear lower bound for an explicit function in NP.'),
 ('3. P vs PSPACE', 'Does polynomial memory give more power than polynomial time?'),
 ('4. BPP vs P', 'Can randomness always be removed from efficient algorithms, unconditionally?'),
 ('5. One-way functions', 'Does cryptography exist? It would imply P ≠ NP.'),
 ('6. ω', 'Is matrix multiplication possible in n^(2+o(1)) time?'),
 ('7. BQP', 'What can quantum computers do efficiently that classical ones cannot, without oracles?'),
 ('8. Quantum PCP', 'Is it QMA-hard to approximate ground-state energies to constant accuracy?'),
 ('9. Graph isomorphism', 'Is it in P?'),
 ('10. Linear programming', 'Is there a strongly polynomial algorithm?'),
 ('11. Generalization', 'Why do overparameterized networks generalize, predictively?'),
 ('12. Verification of claims', 'How should machine-generated proofs be reviewed, credited and trusted?')])
essay('The state of the list', 'ASSESSMENT', [
 "The top of the list has not moved. P vs NP, P vs PSPACE, BPP vs P, the existence of one-way functions and VP vs VNP are all open, and none has a credible claimed solution. The barriers that explain why are as strong as they were. What changed is the layer below: the conditional hypotheses that fine-grained complexity built on, two of which fell to humans with machine help and a third of which is claimed refuted by machines; restricted circuit models, where bounds keep improving; and space, where a fifty-year-old simulation was finally beaten.",
 "The autumn of 2026 also changed how the list is worked on. A year earlier, AI systems found gadgets and constructions for human proofs. By October, two labs had independently released papers refuting a central hypothesis of the field, with a kernel-checked formal proof, and a model's proof of the Unique Games Conjecture was being read by the conjecture's author. Whether those claims hold is the most important open question of the moment, and it will be settled by people reading definitions.",
 "If they do hold, the lesson is not that machines will soon settle P vs NP. The barrier theorems apply to machines as much as to people, and the papers themselves say their results do not touch the central question. The lesson is that strongly held conjectures can be wrong in ways that thorough search finds, and that the list of what is believed but unproved deserves less confidence than it was given."])
shout('Closing', 'OPEN|PROBLEMS|IN CS', loud=True)
lines('Glossary', [
 ('P, NP', 'Problems solvable, and checkable, in polynomial time.'), ('NP-complete', 'As hard as any problem in NP; satisfiability is the first.'),
 ('PSPACE, L', 'Problems solvable with polynomial, and logarithmic, memory.'), ('BPP', 'Problems solvable in polynomial time with randomness and small error.'),
 ('Circuit lower bound', 'Proof that a function needs many gates to compute.'), ('Relativization', 'A technique that works the same with any oracle; cannot settle P vs NP.'),
 ('ETH, SETH', 'Hypotheses that 3-SAT needs 2^Ω(n) time, and k-SAT nearly 2ⁿ.'), ('Unique Games', 'Conjecture that approximating a certain constraint problem is NP-hard.'),
 ('One-way function', 'Easy to compute, hard to invert on average; the basis of cryptography.'), ('BQP', 'Problems solvable efficiently by a quantum computer.'),
 ('ω', 'The exponent of matrix multiplication.'), ('Lean', 'A proof assistant whose kernel checks formal proofs.')])
lines('Reading list: complexity', [
 ('Surveys', a('P =? NP', '10.1007/978-3-319-32162-2_1') + '. ' + a('Fifty years of P vs NP', '10.1145/3460351') + '. ' + a('Natural proofs', '10.1006/jcss.1997.1494') + '. ' + a('Algebrization', '10.1145/1490270.1490272')),
 ('2024–26', a('Square-root space', '2502.17779') + '. ' + a('Tree evaluation', '10.1145/3618260.3649664') + '. ' + a('Near-maximum bounds', '10.1145/3618260.3649624') + '. ' + a('3SUM and APSP', '2610.06783')),
 ('Claims', a('ETH (Anthropic)', ANT_ETH) + '. ' + a('ETH (OpenAI)', OAI_ETH) + '. ' + a('OpenAI manuscripts', OAI_MATH) + '. ' + a('Unique Games talk', AARONSON_UGC))])
lines('Reading list: beyond', [
 ('Crypto', a('Kolmogorov and OWFs', '2009.11514') + '. ' + a('iO', '2008.09317') + '. ' + a('LWE', '10.1145/1568318.1568324')),
 ('Quantum', a('BQP and PH', '10.1145/3530258') + '. ' + a('Below threshold', '2408.13687') + '. ' + a('RSA-2048 estimate', '2505.15917') + '. ' + a('NLTS', '2206.13228')),
 ('Learning', a('Rethinking generalization', '1611.03530') + '. ' + a('Double descent', '1812.11118') + '. ' + a('Scaling laws', '2001.08361')),
 ('Programs', a('FLP', '10.1145/3149.214121') + '. ' + a('BB(5)', '2509.12337') + '. ' + a('Skolem', '2204.13417'))])
h.part = None
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 1.08, November 9, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written for this article from the papers and primary documents linked throughout. arXiv identifiers were checked against arXiv and DOIs against Crossref; preprints on GitHub, ECCC and ePrint were fetched directly. Claims not yet reviewed by experts are marked as claims.</dd>
    <dt>Data</dt><dd>Random 3-SAT and Busy Beaver experiments run locally in Python (cs20.py, in the article's source).</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('1.08', 'November 9, 2026', 'Unsolved problems in computer science', 'The top unsolved problems in computer science as of November 2026: P vs NP and its barriers, circuit lower bounds, time and space, randomness, approximation, fine-grained complexity, algorithms, combinatorics, cryptography, quantum computing, learning theory and programs, with the autumn of machine-generated claims and our own experiments',
 'Article 1.08 of bitfilter: the top unsolved problems in computer science in November 2026, what is known, what the barriers are, and which recent claims, many by AI systems, have and have not been verified.',
 'OPEN|PROBLEMS|IN CS', 'A field of dim dots with a few bright ones, joined by lines into a sparse web.', body)
os.makedirs(f'{ROOT}/issues/1/articles/08', exist_ok=True)
open(f'{ROOT}/issues/1/articles/08/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
