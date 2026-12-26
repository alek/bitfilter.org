# References for article 7.05 (space, time and computation), run from gen90.py via exec().
# DOIs were checked against Crossref, arXiv identifiers against the arXiv API and every other URL fetched on
# December 26, 2026 (scripts/demo90_linkcheck.py).
TITLE = 'Store less, compute the rest: space, time and computation as candidates for what is fundamental, from Kolmogorov, Bennett and Landauer to holography and complexity = volume, and from Bergson, Heidegger and Sartre to Whitehead, Simondon, Hui and Cantwell Smith'
SUBTITLE = 'An inquiry into an intuition that machine learning makes vivid: that the world need not be stored in full, because much of it can be computed when needed. What the theory of algorithmic information says about compressible and deep objects; the physics of information, from Landauer to the holographic principle and the claim that spacetime grows with computational complexity; the philosophies of time and nothingness of Husserl, Bergson, Heidegger and Sartre; process and individuation in Whitehead, Simondon, Deleuze and Stiegler; the thinkers who work where ontology meets computation; and what can and cannot be concluded'
DESC = 'Article 7.05 of bitfilter: space, time and computation and their ontological primacy. Kolmogorov complexity, Solomonoff and Chaitin; Levin\'s Kt, Bennett\'s logical depth, sophistication and computational depth; the speed prior; time-space trade-offs and memoization; computational irreducibility and its critics; procedural generation, neural fields and language models as compressors; Landauer\'s principle, reversible computing, Lloyd\'s limits, the Bekenstein bound and holography; it from bit, digital physics, constructor theory, the Wolfram model and causal sets; spacetime from entanglement and error correction; complexity = volume and complexity = action; the problem of time, Page-Wootters, thermal time, Barbour and the evolving block; ontic structural realism, informational structural realism and the mathematical universe; Husserl\'s time-consciousness, Bergson\'s duration and the Einstein debate, Heidegger\'s Being and Time and the question concerning technology, Sartre\'s Being and Nothingness, Merleau-Ponty; Whitehead, Simondon, Deleuze, Derrida, Stiegler, Leibniz, Nagarjuna and the Kyoto school; Turing, Dreyfus, Winograd and Flores, Agre, Haugeland, Wheeler, Cantwell Smith, Hui, Fazi, Parisi, Floridi, Deacon, Rosen, Maturana and Varela; McTaggart and the metaphysics of time; the implementation problem and pancomputationalism; and a measurement of what is compressible and what is deep.'

def DOI(d): return f'https://doi.org/{d}'
def WP(t): return f'https://en.wikipedia.org/wiki/{t}'
def SEP(s): return f'https://plato.stanford.edu/entries/{s}/'
def ARX(i): return f'https://arxiv.org/abs/{i}'

# bitfilter (checked against scripts/articles.json titles, December 26, 2026)
BF_TRACTATUS = '/issues/0/articles/02/'   # 0.02 Wittgenstein's Tractatus
BF_WEIGHTS = '/issues/0/articles/09/'     # 0.09 How much neural network weights can store
BF_LIMITS = '/issues/3/articles/07/'      # 3.07 Theoretical limits of large language models
BF_EVENT = '/issues/3/articles/11/'       # 3.11 Event and being after Heidegger
BF_PUZZLES = '/issues/4/articles/12/'     # 4.12 Computational puzzles after Conway and Knuth
BF_POSTMETA = '/issues/5/articles/09/'    # 5.09 Postmetaphysical thinking
BF_MINOR = '/issues/6/articles/04/'       # 6.04 Minor theory after Deleuze, Baudrillard, Land and Fisher
BF_JEPA = '/issues/6/articles/06/'        # 6.06 Models that do not generate
BF_WASM = '/issues/7/articles/02/'        # 7.02 WebAssembly from the inside
BF_COMPLEXITY = '/issues/7/articles/03/'  # 7.03 Computational complexity after the 2026 proofs
BF_METAXU = '/issues/7/articles/04/'      # 7.04 Metaxological art and the wire

# Algorithmic information and depth
KOLMOGOROV = WP('Kolmogorov_complexity')
LI_VITANYI = DOI('10.1007/978-3-030-11298-1_2')
SOLOMONOFF = DOI('10.1016/s0019-9958(64)90223-2')
CHAITIN = DOI('10.1145/321356.321363')
LOGICAL_DEPTH = DOI('10.1007/978-3-7091-6597-3_8')
DEPTH_WP = WP('Logical_depth')
COMP_DEPTH = DOI('10.1016/j.tcs.2005.11.033')
SPEED_PRIOR = DOI('10.1007/3-540-45435-7_15')
ALG_STATS = ARX('math/0006233')
COFFEE = ARX('1405.6903')
LIU_PASS = ARX('2009.11514')
WILLIAMS_SQRT = ARX('2502.17779')
HELLMAN = DOI('10.1109/tit.1980.1056220')
MEMO = WP('Memoization')
NKS_IRRED = 'https://www.wolframscience.com/nks/p737--computational-irreducibility/'
ISRAELI = DOI('10.1103/physrevlett.92.074105')
AARONSON_NKS = ARX('quant-ph/0206089')
AARONSON_PHIL = ARX('1108.1791')
RULE30 = WP('Rule_30')
RULE110 = WP('Rule_110')
MANDELBROT = WP('Mandelbrot_set')
KKRIEGER = WP('.kkrieger')
ELITE = WP('Elite_(video_game)')
DEMOSCENE = WP('Demoscene')
NERF = ARX('2003.08934')
SIREN = ARX('2006.09661')
INSTANT_NGP = ARX('2201.05989')
SPLATTING = ARX('2308.04079')
LM_COMPRESSION = ARX('2309.10668')
COMPRESSION_INTEL = ARX('2404.09937')
TEST_TIME = ARX('2408.03314')
VAE = ARX('1312.6114')
BERGSON_GUTENBERG = 'https://www.gutenberg.org/ebooks/56852'

# Physics of information, space and time
LANDAUER = DOI('10.1147/rd.53.0183')
LANDAUER_PHYSICAL = DOI('10.1063/1.881299')
BENNETT_REV = DOI('10.1147/rd.176.0525')
BENNETT_REVIEW = DOI('10.1007/bf02084158')
BERUT = DOI('10.1038/nature10872')
LLOYD_LIMITS = DOI('10.1038/35023282')
LLOYD_UNIVERSE = ARX('quant-ph/0110141')
MARGOLUS = ARX('quant-ph/9710043')
BEKENSTEIN = DOI('10.1103/physrevd.23.287')
THOOFT_HOLO = ARX('gr-qc/9310026')
SUSSKIND_HOLO = ARX('hep-th/9409089')
MALDACENA = ARX('hep-th/9711200')
RT = ARX('hep-th/0603001')
VAN_RAAMSDONK = ARX('1005.3035')
ER_EPR = ARX('1306.0533')
ADH = ARX('1411.7041')
HAPPY = ARX('1503.06237')
SWINGLE = ARX('0905.1317')
JACOBSON = ARX('gr-qc/9504004')
SUSSKIND_COMPLEXITY = ARX('1402.5674')
CV = ARX('1406.2678')
CA = ARX('1509.07876')
SECOND_LAW = ARX('1701.01107')
BFV = ARX('1910.14646')
WHEELER = DOI('10.1201/9780429500459-19')
DIGITAL_PHYSICS = WP('Digital_physics')
ZUSE = WP('Calculating_Space')
FREDKIN = WP('Edward_Fredkin')
THOOFT_CA = ARX('1405.1548')
FEYNMAN = DOI('10.1007/BF02650179')
DEUTSCH_1985 = DOI('10.1098/rspa.1985.0070')
CONSTRUCTOR = ARX('1210.7439')
CONSTRUCTOR_INFO = ARX('1405.5563')
WOLFRAM_MODEL = ARX('2004.08210')
WOLFRAM_PHYSICS = 'https://www.wolframphysics.org/'
CAUSAL_SETS = DOI('10.1103/physrevlett.59.521')
SURYA = ARX('1903.11544')
SEQ_GROWTH = ARX('gr-qc/9904062')
ISHAM = ARX('gr-qc/9210011')
PAGE_WOOTTERS = DOI('10.1103/physrevd.27.2885')
MOREVA = ARX('1310.4691')
THERMAL_TIME = ARX('gr-qc/9406019')
RQM = ARX('quant-ph/9609002')
RQM_SEP = SEP('qm-relational')
BARBOUR = WP('Julian_Barbour')
BARBOUR_ARROW = ARX('1409.0917')
UNGER_SMOLIN = DOI('10.1017/cbo9781139696487')
ELLIS = DOI('10.1111/nyas.12559')
CCC = WP('Conformal_cyclic_cosmology')
STRUCTURAL = SEP('structural-realism')
ETMG = DOI('10.1093/acprof:oso/9780199276196.001.0001')
MUH = ARX('0704.0646')
FLORIDI_ISR = DOI('10.1007/s11229-007-9163-z')
QG_SEP = SEP('quantum-gravity')
TIME_SEP = SEP('time')

# Phenomenology and existentialism
HUSSERL = SEP('husserl')
TIME_CONSC = SEP('consciousness-temporal')
BERGSON = SEP('bergson')
CANALES = DOI('10.1515/9781400865772')
HEIDEGGER = SEP('heidegger')
BEING_TIME = WP('Being_and_Time')
WHAT_METAPHYSICS = WP('What_Is_Metaphysics%3F')
QCT = WP('The_Question_Concerning_Technology')
BLACK_NOTEBOOKS = WP('Black_Notebooks')
SARTRE = SEP('sartre')
BEING_NOTHINGNESS = WP('Being_and_Nothingness')
BAD_FAITH = WP('Bad_faith_(existentialism)')
MERLEAU = SEP('merleau-ponty')
EXISTENTIALISM = SEP('existentialism')

# Process, individuation, difference
WHITEHEAD = SEP('whitehead')
PROCESS = SEP('process-philosophy')
PROCESS_REALITY = WP('Process_and_Reality')
SIMONDON = WP('Gilbert_Simondon')
SIMONDON_BOOK = 'https://www.upress.umn.edu/9781517904876/individuation-in-light-of-notions-of-form-and-information/'
DELEUZE = SEP('deleuze')
DERRIDA = SEP('derrida')
LEVINAS = SEP('levinas')
STIEGLER = WP('Bernard_Stiegler')
LEIBNIZ = SEP('leibniz')
SPINOZA = SEP('spinoza')
NAGARJUNA = SEP('nagarjuna')
NISHIDA = SEP('nishida-kitaro')
KYOTO = SEP('kyoto-school')
BADIOU = WP('Alain_Badiou')
MEILLASSOUX = WP('Quentin_Meillassoux')
OOO = WP('Object-oriented_ontology')

# Computation and ontology
TURING = DOI('10.1112/plms/s2-42.1.230')
GODEL = WP('G%C3%B6del%27s_incompleteness_theorems')
DREYFUS = WP('Hubert_Dreyfus')
DREYFUS_HAI = DOI('10.1080/09515080701239510')
WINOGRAD_FLORES = WP('Terry_Winograd')
AGRE = DOI('10.1017/cbo9780511571169')
HAUGELAND = WP('John_Haugeland')
CANTWELL_SMITH = WP('Brian_Cantwell_Smith')
ORIGIN_OBJECTS = DOI('10.7551/mitpress/5128.001.0001')
PROMISE_AI = DOI('10.7551/mitpress/12385.001.0001')
HUI = WP('Yuk_Hui')
HUI_DIGITAL_OBJECT = DOI('10.1111/j.1467-9973.2012.01761.x')
HUI_BOOK = 'https://www.upress.umn.edu/9780816698912/on-the-existence-of-digital-objects/'
FAZI_BOOK = DOI('10.5040/9798881812027')
FAZI_TCS = DOI('10.1177/0263276418770243')
PARISI_TCS = DOI('10.1177/0263276418818889')
PARISI_BOOK = DOI('10.7551/mitpress/7595.001.0001')
FLORIDI = SEP('information')
DEACON = WP('Incomplete_Nature')
ROSEN = WP('Robert_Rosen_(biologist)')
AUTOPOIESIS = WP('Autopoiesis')
HOFSTADTER = WP('G%C3%B6del,_Escher,_Bach')
KITTLER = WP('Friedrich_Kittler')
MCTAGGART = DOI('10.1093/mind/xvii.4.457')
PICCININI = SEP('computation-physicalsystems')
SEARLE = DOI('10.2307/3130074')
CHALMERS_ROCK = DOI('10.1007/bf00413692')
SOKAL = WP('Sokal_affair')
CARNAP = SEP('carnap')
