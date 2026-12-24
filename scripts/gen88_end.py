# Open problems, settled and open, assessment, glossary, reading list and colophon of article 7.03, run from gen88.py.

table('Open problems: the separations', ['Problem', 'Status, December 2026', 'Best known', 'Why it matters', 'What a resolution would change'], [
 ['P versus NP', 'Open; no credible claim', 'Barriers; VP ≠ VNP in the algebraic model', 'Whether search is easier than checking', 'Everything from optimization to cryptography'],
 ['NP versus coNP', 'Open', 'Exponential bounds for resolution, cutting planes, bounded-depth Frege', 'Whether every tautology has a short proof', 'Limits of all SAT solvers and provers'],
 ['NP ⊄ P/poly', 'Open', 'Ω(N(log N)<sup>σ</sup>) for element distinctness (2026); 3.1n before', 'Circuit route to P ≠ NP', 'A new lower-bound technique'],
 ['P versus PSPACE', 'Open', 'TIME[t] ⊆ SPACE[√(t log t)]', 'Whether memory beats time', 't<sup>ε</sup>-space simulation would separate them'],
 ['L versus P; L versus NL', 'Open', 'L = RL = BPL; NL = UL (2026)', 'Power of logarithmic space', 'Parallel and streaming limits'],
 ['BPP versus P', 'Open', 'Space case solved; PIT in NSUBEXP from VP ≠ VNP', 'Whether randomness helps', 'Strong circuit lower bounds, either way'],
 ['One-way functions', 'Open', 'Equivalent to K<sup>t</sup> average-case hardness', 'Whether cryptography exists', 'Which of Impagliazzo\'s worlds we live in'],
 ['BQP versus BPP, PH', 'Open unrelativized', 'Oracle separations; Aaronson–Ambainis', 'What quantum computers can do', 'Would imply P ≠ PSPACE'],
 ['Quantum PCP', 'Open', 'NLTS (2022); good qLTCs claimed (2026)', 'Hardness of approximating ground states', 'A quantum Cook–Levin with gaps']],
 'Problems ordered roughly from most to least central. "Best known" is the strongest unconditional result we found, with claims marked by year.')

table('Open problems: hypotheses and algorithms', ['Problem', 'Status, December 2026', 'Best known', 'Why it matters', 'What a resolution would change'], [
 ['Orthogonal Vectors hypothesis', 'Standing; expected to fall', 'n<sup>2−1/O(log c)</sup>; constant-depth lower bounds', 'Last pillar of fine-grained hardness', 'Edit distance, LCS, nearest-neighbor lower bounds'],
 ['The true exponent of 3-SAT', 'Open', '2<sup>O(n log log n/√log n)</sup> upper', 'What replaces ETH', 'Parameterized lower bounds'],
 ['Permanent: exponential circuits?', 'Open', '2<sup>Ω((log n)<sup>4/3</sup>)</sup> lower, 2<sup>n</sup> upper', 'Strength of VP ≠ VNP', 'Polynomial-time PIT via hardness'],
 ['ω for Boolean circuits', 'Open', '9/4 for arithmetic circuits', 'Whether bit tricks beat algebra', 'Matrix multiplication lower bounds that bind'],
 ['Graph isomorphism in P', 'Open', 'Deterministic n<sup>O(log n)</sup>', 'Last natural NP-intermediate candidate of its kind', 'Closure of a fifty-year problem'],
 ['MCSP NP-hard', 'Open', 'Partial and gap versions, conditionally', 'Cryptography from P ≠ NP', 'Meta-complexity foundations of cryptography'],
 ['PPAD versus P', 'Open', 'Hardness from SIS, LWE, iO', 'Complexity of equilibria', 'Whether economics can assume equilibria are found'],
 ['Strongly polynomial LP', 'Claimed (OpenAI); unverified', 'Interior point, ellipsoid (weakly polynomial)', 'Smale\'s ninth problem', 'Theory of optimization'],
 ['Log-rank conjecture', 'Open', 'O(√rank)', 'Communication versus linear algebra', 'Many communication bounds']])

table('Settled and open, December 2026', ['Question', 'State of evidence', 'Main sources'], [
 ['Is VP ≠ VNP?', 'Yes, with Lean proofs; human checking under way', a('Anthropic', VPVNP_ANTH) + ', ' + a('OpenAI', VPVNP_OAI)],
 ['Is ω = 2?', 'No: ω = 9/4 for arithmetic circuits', a('OpenAI', OMEGA94_TIGHT) + ', ' + a('exposition', OMEGA94_EXPO)],
 ['Is the Unique Games Conjecture true?', 'Yes, very likely', a('OpenAI', UGT) + ', ' + a('exposition', UGT_EXPO)],
 ['Does randomness help logarithmic space?', 'No: L = BPL', a('OpenAI', LRL)],
 ['Is ETH true?', 'No, for all practical purposes of theory', a('O\'Donnell', ETH_ODONNELL) + ', ' + a('Quanta', ETH_QUANTA)],
 ['Do the new algorithms matter in practice?', 'No: crossover points beyond physical inputs', a('Majdoddin', CROSSOVER) + '; this article'],
 ['Is P ≠ NP closer?', 'Not demonstrably; barriers unchanged', a('Fortnow', UNEASY)],
 ['Is OV true?', 'Open; experts expect a refutation', a('Quanta', ETH_QUANTA)],
 ['Do one-way functions exist?', 'Open; specific assumptions weakened', a('Liu–Pass', LIU_PASS) + ', ' + a('Aaronson', SA_ECDL)],
 ['Can CDCL escape resolution lower bounds?', 'No; only re-encoding or stronger reasoning helps', a('Pipatsrisawat–Darwiche', DOI('10.1016/j.artint.2010.10.002')) + '; our experiment']])

essay('Assessment', 'ASSESSMENT', [
 "The open problems of computational complexity at the end of 2026 divide cleanly. Problems with a crisp statement and a rich surrounding theory, where the answer could be reached by combining known machinery in a way nobody had found, fell in large numbers: Unique Games, VP versus VNP, the matrix multiplication exponent, randomized log space, the fine-grained hypotheses. Problems that require a new kind of argument, the ones the barrier theorems describe, did not: P versus NP, NP versus coNP, strong Boolean circuit lower bounds, BPP versus P in time, the existence of one-way functions. The line between them is roughly the line the barriers draw, and that is the strongest evidence yet that the barriers describe something real about the problems and not just about human limitations.",
 "The year also showed that the field's beliefs were less reliable than its theorems. Three of the four fine-grained hypotheses were false, the matrix multiplication exponent was not 2, and the conjecture most researchers thought likely (Unique Games) was true while the ones they thought safest (ETH, SETH) were not. The right response, which the field is already making, is to hold conjectures more loosely, to prefer results that rest on fewer assumptions, and to treat the remaining hypotheses, OV first, as provisional.",
 "For practice the effects are smaller than the headlines. SAT solvers, LP solvers and matrix libraries will not change; worst-case optimal approximation ratios are now known for many problems; and cryptography's exposure is to the weakening of specific assumptions, where the response is migration, not theory. The largest practical change may be in verification: complexity theory is now a field where results routinely come with formal proofs, and where the scarce resource is people who can read definitions carefully and explain why a proof works."])

shout('Closing', 'WHAT|REMAINS')

lines('Glossary', [
 ('P, NP, PSPACE', 'Problems solvable in polynomial time; checkable in polynomial time; solvable in polynomial memory.'),
 ('L, NL, RL, BPL, UL', 'Logarithmic-space classes: deterministic, nondeterministic, randomized with one-sided and two-sided error, unambiguous.'),
 ('BPP, BQP', 'Problems solvable in polynomial time by randomized, and by quantum, algorithms with bounded error.'),
 ('P/poly, AC⁰, ACC⁰, TC⁰', 'Problems with polynomial-size circuits; constant-depth circuits, plus modular counting gates, plus threshold gates.'),
 ('VP, VNP', 'Valiant\'s algebraic classes: polynomials with small algebraic circuits, and exponential sums of them.'),
 ('ETH, SETH', 'The hypotheses that 3-SAT needs 2^(δn) time, and that k-SAT needs nearly 2^n as k grows; both refuted in 2026.'),
 ('3SUM, APSP, OV', 'The fine-grained hypotheses that these problems need n², n³ and n² time; the first two refuted in 2026.'),
 ('Unique Games', 'Khot\'s conjecture that approximating permutation constraint systems is NP-hard; proved in 2026.'),
 ('ω', 'The exponent of matrix multiplication; 9/4 for arithmetic circuits as of November 2026.'),
 ('Resolution, Frege', 'Proof systems for unsatisfiability: one rule on clauses; ordinary propositional logic.'),
 ('MCSP, K<sup>t</sup>', 'The Minimum Circuit Size Problem and time-bounded Kolmogorov complexity, central to meta-complexity.'),
 ('PPAD, PLS, CLS', 'Total search classes of end-of-line, local search, and continuous local search problems.'),
 ('Relativization, natural proofs, algebrization', 'The three barriers to proving P ≠ NP with known techniques.'),
 ('Galactic algorithm', 'An algorithm with the best asymptotic bound that would beat others only on inputs too large to exist.'),
 ('Lean, Comparator', 'A proof assistant whose kernel checks proofs; a tool that checks formal statements against a reference.')])

lines('Reading list', [
 ('Foundations', a('Cook 1971', COOK71) + '. ' + a('Baker–Gill–Solovay', BGS) + '. ' + a('Natural proofs', RR) + '. ' + a('Algebrization', AW) + '. ' + a('Impagliazzo\'s five worlds', IMP_WORLDS) + '. ' + a('Fortnow, Fifty years of P vs NP', FORTNOW_CACM) + '.'),
 ('Lower bounds', a('Williams on ACC', WILLIAMS_ACC) + '. ' + a('Improving exhaustive search', WILLIAMS_EXH) + '. ' + a('Limaye–Srinivasan–Tavenas', LST) + '. ' + a('Huang', HUANG) + '. ' + a('Valiant 1979', VALIANT_VP) + '.'),
 ('Space and randomness', a('Williams, square-root space', WILLIAMS_SQRT) + '. ' + a('Cook–Mertz', COOK_MERTZ) + '. ' + a('Catalytic computing', CATALYTIC) + '. ' + a('Impagliazzo–Wigderson', IW) + '. ' + a('Kabanets–Impagliazzo', KI) + '. ' + a('Chen–Tell', CHEN_TELL) + '.'),
 ('Fine-grained', a('Impagliazzo–Paturi', IP_ETH) + '. ' + a('Problems as hard as CNF-SAT', CYGAN) + '. ' + a('Subcubic equivalences', VWW_SUBCUBIC) + '. ' + a('Alman–Vassilevska Williams 2026', AVW) + '. ' + a('O\'Donnell\'s ETH exposition', ETH_ODONNELL) + '.'),
 ('Meta-complexity and crypto', a('Liu–Pass', LIU_PASS) + '. ' + a('Hirahara 2023', HIRAHARA_OWF) + '. ' + a('Jain–Lin–Sahai', JLS) + '. ' + a('Regev\'s LWE', REGEV_LWE) + '. ' + a('Fortnow\'s cryptography primer', CRYPTO_PRIMER) + '.'),
 ('Approximation and TFNP', a('Khot 2002', KHOT02) + '. ' + a('Raghavendra', RAGHAVENDRA) + '. ' + a('2-to-2 theorem', KMS) + '. ' + a('Unique Games exposition', UGT_EXPO) + '. ' + a('CLS = PPAD ∩ PLS', CLS) + '.'),
 ('Proof complexity', a('Cook–Reckhow', COOK_RECKHOW) + '. ' + a('Haken', HAKEN) + '. ' + a('Urquhart', URQUHART) + '. ' + a('Ben-Sasson–Wigderson', BSW) + '. ' + a('Atserias–Müller', ATSERIAS_MULLER) + '.'),
 ('Quantum', a('Raz–Tal', RAZ_TAL) + '. ' + a('Tang', TANG) + '. ' + a('MIP* = RE', MIPRE) + '. ' + a('QMA versus QCMA', QMA_QCMA) + '. ' + a('Aaronson–Ambainis exposition', AA_EXPO) + '.'),
 ('2026', a('Year in review', YEAR_REVIEW) + '. ' + a('Fortnow–Gasarch list of results', FORTNOW_LIST) + '. ' + a('VP ≠ VNP', VPVNP_POST) + '. ' + a('Quanta on ETH', ETH_QUANTA) + '. ' + a('Updating a textbook', GASARCH_BOOK) + '.'),
 ('In bitfilter', a('0.04 3-SAT and ETH', BF_ETH) + '. ' + a('0.07 an earlier ETH claim', BF_ETHCLAIM) + '. ' + a('1.08 unsolved problems', BF_UNSOLVED) + '. ' + a('1.06 search bounds', BF_SEARCH) + '. ' + a('4.12 computational puzzles', BF_PUZZLES) + '. ' + a('5.12 the 2026 proofs', BF_MATH) + '. ' + a('6.05 the 2027 predictions', BF_HN) + '.')])

sec('Colophon', f'''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 7.03, December 24, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Demonstration</dt><dd>scripts/demo88.py, run {D['started']} on a shared laptop (load average {D['load']:.0f}), total about seven minutes. (1) Pigeonhole formulas with n + 1 pigeons and n holes, n = {PHP[0]['n']} to {PHP[-1]['n']}, with and without the clauses "pigeon p sits in a hole numbered at most p", given to CaDiCaL 1.5.3 and MiniSat 2.2 through python-sat 1.9.dev27, each call limited to {BUDGET:,} conflicts. (2) Tseitin formulas (vertex 0 charged, the rest not) on three random 3-regular graphs per size from {TS_LO} to {TS_HI} vertices, built by the configuration model with rejection, given to the same solvers and to Gaussian elimination over GF(2). (3) Huang's matrices A_n for n = 1 to 11, checked with NumPy (A² − nI and eigenvalues), and a local search for low-degree induced subgraphs of the n-cube on 2^(n−1)+1 vertices. (4) Crossover arithmetic from the stated exponents. Figures: scripts/art88.py. The python-sat environment lives in the git-ignored scripts/demo88_cache/.</dd>
    <dt>Links</dt><dd>DOIs were checked against Crossref, arXiv identifiers against the arXiv API, and every other URL fetched on December 24, 2026 (scripts/demo88_linkcheck.py). Pages that refused automated requests or were unavailable on that day were confirmed another way: the ECCC server was down for maintenance, so its three reports were checked through Internet Archive snapshots and are linked at their permanent addresses; the NSA press release and Fortnow's CACM article were checked through snapshots of December 23, 2026 and November 19, 2025; GitHub file pages that were rate-limited were checked through raw.githubusercontent.com. Ryan O'Donnell's ETH exposition is linked through the Internet Archive copy that Fortnow's blog uses.</dd>
    <dt>Sources</dt><dd>The 2026 results are reported from their papers, repositories, READMEs and expositions, and from the commentary of Lance Fortnow and Bill Gasarch, Scott Aaronson and Quanta Magazine; the editor has not verified any of the 2026 proofs, and none has been refereed. Statements about what experts expect (that OV will fall, the chance that P = NP) are quotations, attributed. A few background facts are given from standard references without a link: Håstad's switching lemma and Razborov–Smolensky; Shannon's counting bound; the 3.1n and n³ formula bounds; Saks–Zhou; Immerman–Szelepcsényi and Reingold; Harvey–van der Hoeven; Sudakov–Tomon; the 1988 Chung–Füredi–Graham–Seymour construction; and the 2010 claimed proof of P ≠ NP mentioned in Part 6.</dd>
    <dt>Not covered</dt><dd>Algorithms for breaking deployed cryptography are described only by their published running times; no attack details are given, in line with the safeguards described in Part 5. The year's results in mathematics outside complexity are in 5.12.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('7.03', 'December 24, 2026', TITLE, SUBTITLE, DESC, 'WHAT|REMAINS', "Huang's signed matrix for the seven-dimensional cube, 128 rows by 128 columns: bright cells are +1, gray cells −1, black cells 0; a thin frame marks the top-left 65 by 65 block, one induced subgraph of 2^6 + 1 vertices.", body)
os.makedirs(f'{ROOT}/issues/7/articles/03', exist_ok=True)
open(f'{ROOT}/issues/7/articles/03/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
