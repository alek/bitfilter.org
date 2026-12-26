# Settled and open, assessment, glossary, reading list and colophon of article 7.05, run from gen90.py.

table('Settled and open', ['Question', 'State of the argument', 'Main sources'], [
 ['Is "unfoldable" different from "compressible"?', 'Settled: algorithmic description can be far shorter than any statistical compression; our pseudorandom and Rule 30 rows show a total gap', a('Kolmogorov', KOLMOGOROV) + ', ' + a('Li and Vitányi', LI_VITANYI) + '; Part 1'],
 ['Is there a real space–time trade-off?', 'Settled for computation (memoization, checkpoints, Williams 2025); its physical meaning is open', a('Williams', WILLIAMS_SQRT) + ', ' + a('Hellman', HELLMAN)],
 ['Is depth objective?', 'Largely: robust up to machine-dependent constants and significance levels; not computable', a('Bennett', LOGICAL_DEPTH) + ', ' + a('computational depth', COMP_DEPTH)],
 ['Is information physical?', 'Settled: erasure costs at least kT ln 2, measured in 2012', a('Landauer', LANDAUER) + ', ' + a('Bérut et al.', BERUT)],
 ['Is space built from entanglement?', 'Strongly supported in AdS/CFT; open for our universe', a('Van Raamsdonk', VAN_RAAMSDONK) + ', ' + a('Almheiri, Dong, Harlow', ADH)],
 ['Does interior volume track complexity?', 'Conjecture, checked in examples; complexity not uniquely defined', a('Stanford–Susskind', CV) + ', ' + a('Brown et al.', CA)],
 ['Is time fundamental?', 'Open: timeless canonical gravity and relational time versus evolving-law and growth programs', a('Isham', ISHAM) + ', ' + a('Unger–Smolin', UNGER_SMOLIN)],
 ['Is the universe a computer?', 'Open and partly verbal: depends on the account of implementation', a('Lloyd', LLOYD_UNIVERSE) + ', ' + a('Piccinini', PICCININI)],
 ['Does Heidegger anticipate computational ontology?', 'Structural parallels; his own view treats it as the culmination of what he opposed', a('Being and Time', BEING_TIME) + ', ' + a('QCT', QCT) + '; Part 3'],
 ['Is AI evidence about ontology?', 'Evidence about depth, history and efficient representation, not about what is fundamental', 'Part 6']])

essay('Assessment', 'ASSESSMENT', [
 "The intuition behind this article has a precise core: there is a difference between what is compressible and what can unfold, and the second is measured by time. Theoretical computer science captured it in Levin's Kt and Bennett's logical depth; complexity theory proved that time is in a strong sense richer than space; engineering lives on the trade-off between memory and recomputation; and machine learning shows that a large, slowly built store makes many particular things cheap to regenerate. Our measurements show the gap between statistical and algorithmic description to be total in some cases, and the trade-off between memory and recomputation to be almost exactly linear over a wide range.",
 "Physics offers the most striking support for an ontological reading: information is physical, the information in a region scales with its boundary, spatial connectivity appears to be built from entanglement, the bulk is encoded like an error-correcting code, and the growth of space behind a horizon has been conjectured to equal the growth of computational complexity. But these results hold in a model universe and some are conjectures; and the canonical equations of quantum gravity, which make time disappear, pull in a different direction from the growth programs that make it fundamental.",
 "Philosophy gives the vocabulary for what is at stake. Bergson saw the spatialization of time as the intellect's characteristic error; Heidegger saw the metaphysics of presence, and later saw cybernetics as its completion; Sartre placed nothingness at the heart of consciousness, a role Deacon now gives absence in information and life; Whitehead and Simondon made being a matter of becoming and individuation. Cantwell Smith, Hui, Fazi and Parisi have carried these questions into computation itself. Our own answer is that space, time and computation are mutually dependent aspects of the propagation of difference, and that what is truly fundamental to the request's insight is depth: the existence of structures that only a long history can make."])

shout('Closing', 'STORE|LESS|COMPUTE|THE REST')

lines('Glossary', [
 ('Kolmogorov complexity K(x)', 'Length of the shortest program that outputs x on a fixed universal machine; uncomputable.'),
 ('Kt', "Levin's time-bounded complexity: program length plus the logarithm of running time."),
 ('Logical depth', "Bennett's measure: running time of the fastest program nearly as short as the shortest one; deep objects carry evidence of a long computation."),
 ('Sophistication', 'Length of the best model (structured part) of an object in algorithmic statistics; large only for objects with much non-random regularity.'),
 ('Computational irreducibility', "Wolfram's term for systems whose future states can be found only by simulating every step; a conjecture for specific systems."),
 ('Landauer limit', 'Minimum heat, kT ln 2 per bit, dissipated by erasing information.'),
 ('Holographic principle', "The information in a region is bounded by its boundary's area in Planck units, suggesting a lower-dimensional description."),
 ('AdS/CFT', 'An exact equivalence between quantum gravity in anti-de Sitter space and a field theory on its boundary.'),
 ('Complexity = volume', 'Conjecture identifying a boundary state\'s quantum computational complexity with the volume of a maximal slice through a black hole interior.'),
 ('Problem of time', 'The absence of a time parameter in canonical quantum gravity (the Wheeler–DeWitt equation).'),
 ('Dasein', "Heidegger's term for the human being as the entity for which its own being is an issue."),
 ('Present-at-hand, ready-to-hand', 'Vorhanden, zuhanden: things as objects of theoretical regard versus equipment withdrawn in use.'),
 ('Ecstatic temporality', "Heidegger's (and Sartre's) unity of future, having-been and present as modes of standing outside oneself."),
 ('Gestell', "Enframing: Heidegger's name for modern technology's revealing of beings as standing-reserve."),
 ('In-itself, for-itself', "Sartre's two regions of being: self-identical things and consciousness, which is what it is not."),
 ('Durée', "Bergson's lived duration, heterogeneous and indivisible, opposed to spatialized clock time."),
 ('Concrescence', "Whitehead's process by which an actual occasion integrates its past and possibilities into a definite unity."),
 ('Transduction', "Simondon's step-by-step propagation of structure through a metastable field, as in crystal growth."),
 ('Virtual, actual', "Deleuze's distinction between a real field of differential relations and its creative actualizations."),
 ('Tertiary retention', "Stiegler's term for memory inscribed in technical supports."),
 ('Absential', "Deacon's term for phenomena defined by what is absent: goals, information, constraints."),
 ('Implementation problem', 'The question of what makes a physical system realize a computation; Putnam and Searle argued every system realizes every computation.')])

lines('Reading list', [
 ('Information and depth', a('Li and Vitányi', LI_VITANYI) + '. ' + a('Bennett, logical depth', LOGICAL_DEPTH) + '. ' + a('Computational depth', COMP_DEPTH) + '. ' + a('The coffee automaton', COFFEE) + '. ' + a('Aaronson, why philosophers should care', AARONSON_PHIL) + '. ' + a('Language modeling is compression', LM_COMPRESSION) + '.'),
 ('Physics of information', a('Landauer 1961', LANDAUER) + '. ' + a('Bennett 1982', BENNETT_REVIEW) + '. ' + a('Lloyd, ultimate laptop', LLOYD_LIMITS) + '. ' + a('Deutsch 1985', DEUTSCH_1985) + '. ' + a('Constructor theory', CONSTRUCTOR) + '.'),
 ('Space and time from information', a('Susskind, the world as a hologram', SUSSKIND_HOLO) + '. ' + a('Van Raamsdonk', VAN_RAAMSDONK) + '. ' + a('Almheiri, Dong, Harlow', ADH) + '. ' + a('Susskind, complexity and horizons', SUSSKIND_COMPLEXITY) + '. ' + a('The second law of complexity', SECOND_LAW) + '. ' + a('Isham, problem of time', ISHAM) + '.'),
 ('Time in philosophy of physics', a('Stanford Encyclopedia, time', TIME_SEP) + '. ' + a('McTaggart', MCTAGGART) + '. ' + a('Unger and Smolin', UNGER_SMOLIN) + '. ' + a('Ellis, evolving block', ELLIS) + '. ' + a('Every Thing Must Go', ETMG) + '. ' + a('Canales, The Physicist and the Philosopher', CANALES) + '.'),
 ('Phenomenology', a('Husserl', HUSSERL) + '. ' + a('Temporal consciousness', TIME_CONSC) + '. ' + a('Bergson', BERGSON) + '. ' + a('Heidegger', HEIDEGGER) + '. ' + a('Sartre', SARTRE) + '. ' + a('Merleau-Ponty', MERLEAU) + '.'),
 ('Process and individuation', a('Whitehead', WHITEHEAD) + '. ' + a('Process philosophy', PROCESS) + '. ' + a('Simondon, Individuation', SIMONDON_BOOK) + '. ' + a('Deleuze', DELEUZE) + '. ' + a('Derrida', DERRIDA) + '. ' + a('Leibniz', LEIBNIZ) + '. ' + a('Nāgārjuna', NAGARJUNA) + '.'),
 ('Ontology and computation', a('Cantwell Smith, On the Origin of Objects', ORIGIN_OBJECTS) + '. ' + a('The Promise of AI', PROMISE_AI) + '. ' + a('Hui, digital objects', HUI_BOOK) + '. ' + a('Fazi, Contingent Computation', FAZI_BOOK) + '. ' + a('Parisi, Contagious Architecture', PARISI_BOOK) + '. ' + a('Agre', AGRE) + '. ' + a('Dreyfus 2007', DREYFUS_HAI) + '. ' + a('Computation in physical systems', PICCININI) + '.'),
 ('In bitfilter', a('0.02 the Tractatus', BF_TRACTATUS) + '. ' + a('0.09 what weights store', BF_WEIGHTS) + '. ' + a('3.07 limits of LLMs', BF_LIMITS) + '. ' + a('3.11 event and being', BF_EVENT) + '. ' + a('4.12 computational puzzles', BF_PUZZLES) + '. ' + a('5.09 postmetaphysical thinking', BF_POSTMETA) + '. ' + a('6.04 minor theory', BF_MINOR) + '. ' + a('6.06 models that do not generate', BF_JEPA) + '. ' + a('7.02 WebAssembly', BF_WASM) + '. ' + a('7.03 complexity', BF_COMPLEXITY) + '. ' + a('7.04 the wire', BF_METAXU) + '.')])

sec('Colophon', f'''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 7.05, December 26, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Demonstration</dt><dd>scripts/demo90.py, run December 26, 2026, about five minutes on a laptop with load average near 4.5 (Python {D['run']['python']}, PyTorch {D['run']['torch']}). (1) Seven objects: six generated by short Python programs run in fresh interpreters (time is wall clock minus interpreter start-up, best of three, one run for objects over ten seconds), plus 1 MB from os.urandom; literals compressed with lzma preset 9 extreme; cellular automaton outputs packed to bits before compression; π computed with mpmath without the gmpy backend, which is slow. Python's interpreter and libraries are not counted in program length, which favors programs. (2) Rule 30 from one cell, {n(CK['T'])} rows; checkpoints every k rows for thirteen values of k, compressed together; mean time over 300 random rows. (3) The first {n(BG['chars'])} characters of the Project Gutenberg text of Time and Free Will (ebook 56852, Pogson's 1910 translation, public domain), coded by lzma and scored by GPT-2 small (124M parameters, Hugging Face weights) with a 1,024-token window and 512-token stride; code length is the sum of −log₂ p, the length an ideal arithmetic coder would achieve.</dd>
    <dt>Links</dt><dd>DOIs were checked against Crossref, arXiv identifiers against the arXiv API, and every other URL fetched on December 26, 2026 (scripts/demo90_linkcheck.py). MIT Press book pages refuse automated requests, so its books are linked through their DOIs.</dd>
    <dt>Sources</dt><dd>Philosophical positions are summarized from standard readings of the primary texts and from the Stanford Encyclopedia of Philosophy; the computational parallels in Parts 3–5 and the synthesis in Part 6 are the editor's. Some details are given from standard references without a linked source: Elite's eight galaxies of 256 systems; Wolfram's Rule 30 prizes; the speed of record π programs; Lloyd's figures for the ultimate laptop and the universe; the date and wording of the 1922 Einstein–Bergson exchange and Bergson's later withdrawal of Duration and Simultaneity; the publication history of Husserl's lectures; Heidegger's 1962 lecture, 1964 essay and 1966 Spiegel interview; Sartre's café and waiter examples; Merleau-Ponty's chiasm; Whitehead's formula "the many become one"; Nishitani's study with Heidegger; Rovelli on Nāgārjuna; Turing's 1950 reply to the Gödelian objection; Dreyfus's RAND report; Smith's 1982 thesis on reflection; computable models of Rosen's closure; Putnam's 1988 argument; Hofstadter's remarks on language models; Heidegger's party membership and rectorate.</dd>
    <dt>Not covered</dt><dd>Heidegger's later thought of the event, Badiou and the theology of the event are in 3.11; metaontology and the Kyoto school's logic in 5.09; the state of complexity theory in 7.03; what weights can store in 0.09.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('7.05', 'December 26, 2026', TITLE, SUBTITLE, DESC, 'STORE|COMPUTE', "Rule 30 unfolding from a single live cell at the top center: a widening triangle of irregular white cells on black, bright near the seed and dimmer as the rows descend, the first 480 steps of a three-cell rule.", body)
os.makedirs(f'{ROOT}/issues/7/articles/05', exist_ok=True)
open(f'{ROOT}/issues/7/articles/05/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
