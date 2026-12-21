# References for article 6.04 (minor theory, read through the Becoming Press catalog), run from gen76.py via exec().
# Every URL was fetched on December 21, 2026 by scripts/demo76_linkcheck.py (results cached in scripts/demo76_cache/,
# gitignored); DOIs were checked against Crossref.
TITLE = 'Minor theory after Deleuze, Baudrillard, Land and Fisher: technocapital, simulation, machine desire, AI eschatology and cosmotechnics in the para-academic press'
SUBTITLE = 'An introduction to the field of inquiry mapped by the eighteen books of Becoming Press (Cyprus and Berlin, 2023–26): minor literature and para-academic publishing; the lineages from Anti-Oedipus, Baudrillard and Lyotard through the CCRU, Nick Land, Mark Fisher, Bifo, Stiegler and Yuk Hui; capital as an alien agent, from accelerationism to exocapitalism and the financial simulacrum; the end of the world, hauntology and anti-hauntology; psychoanalysis after the internet; AI as eschatology, trauma, art and resurrection; biology, the body and fashion; cosmotechnics, the ontological turn and the geography of freedom; CoreCore and the online avant-garde; the critical reception, a reading order and an annotated guide to every book'
DESC = 'Article 6.04 of bitfilter: an introduction to contemporary minor or para-academic theory through the Becoming Press catalog. Deleuze, Guattari, Anti-Oedipus, minor literature, body without organs, Baudrillard, simulation, hyperreality, Lyotard, Libidinal Economy, CCRU, Nick Land, Meltdown, hyperstition, accelerationism, #Accelerate, Mark Fisher, capitalist realism, hauntology, anti-hauntology, Franco Berardi, Bernard Stiegler, Gilbert Simondon, Yuk Hui, cosmotechnics, technodiversity, Lacan, Guattari, Ferenczi, Preciado, Foucault, pastoral power, Laruelle, non-philosophy, Achim Szepanski, Exocapitalism, Marek Poliks, Roberto Alonso Trillo, McKenzie Wark, technofeudalism, Alessandro Sbordoni, Semiotics of the End, Matt Bluemink, Matt Colquhoun, SOPHIE, Lucas Ferraço Nassif, Thomas Lamarre, Christian Nirvana Damato, Giorgi Vachnadze, Frédéric Neyrat, Traumachine, Ulysse Carrière, Parham Ghalamdar, Bizhan Jazani, deadbots, Meltdown Your Books, biocapital, fashion theory, Lou Manuel Arsenault, Aztec cosmotechnic, ontological turn, Descola, Viveiros de Castro, Carl Olsson, Caillois, mimicry, CoreCore, Dada, niko mas.'

def DOI(d): return f'https://doi.org/{d}'
def WP(t): return 'https://en.wikipedia.org/wiki/' + t.replace(' ', '_')
def SEP(e): return f'https://plato.stanford.edu/entries/{e}/'

# bitfilter
BF_POSTMETA = '/issues/5/articles/09/'; BF_EVENT = '/issues/3/articles/11/'; BF_GIBSON = '/issues/4/articles/09/'
BF_CYBERZINES = '/issues/5/articles/04/'; BF_POSTNET = '/issues/4/articles/04/'; BF_DIGART = '/issues/1/articles/03/'
BF_MUSIC = '/issues/4/articles/07/'; BF_COLLAGE = '/issues/5/articles/02/'; BF_QUANT = '/issues/5/articles/07/'
BF_HACKZINES = '/issues/5/articles/03/'; BF_AGENTECON = '/issues/1/articles/11/'; BF_WITT = '/issues/2/articles/11/'
BF_LANG = '/issues/1/articles/04/'; BF_LIMITS = '/issues/3/articles/07/'

# The press and its catalog (public listings)
SHOP = 'https://shop.becoming.press/collections/all-books'
SHOP_ARCHIVE = 'https://web.archive.org/web/20260203210459/https://shop.becoming.press/collections/all-books'
METALABEL = 'https://becomingpress.metalabel.com/'
RILE = 'https://rile.space/publishers/becoming-press'
MISSREAD = 'https://missread.com/exhibitor/becoming-2/'
ML_BODY = 'https://becomingpress.metalabel.com/where-does-a-body-begin'
ML_SEMIOTICS = 'https://becomingpress.metalabel.com/semiotics-of-the-end'
ML_ESCHATOLOGY = 'https://becomingpress.metalabel.com/christian-eschatology-of-artificial-intelligence'
ML_DELIRIUM = 'https://becomingpress.metalabel.com/in-the-delirium-of-the-simulation'
RILE_AFFECTS = 'https://www.rile.space/index.php/books/affects-dreams-a-manual-for-becoming'
RILE_FUTURE = 'https://rile.space/index.php/books/the-future-is-not-lost-on-music-technology-and-the-creation-of-new-worlds'
RILE_DELIRIUM = 'https://www.rile.space/books/in-the-delirium-of-the-simulation-baudrillard-revisited'
SANS_EXO = 'https://san-serriffe.com/?p=31903'; SANS_AZTEC = 'https://san-serriffe.com/?p=31902'
OTO_BODY = 'https://cafeoto.co.uk/shop/myb-where-does-a-body-begin-biologys-function-in-c'
HKW_MYB = 'https://www.hkw.de/en/programme/contributors/meltdown-your-books-myb'

# Reviews, interviews, excerpts and author pages
WARK_EXO = 'https://www.e-flux.com/journal/165/6776919/lifted-af/'
AWC_EXO = 'https://www.artsoftheworkingclass.org/text/the-last-mile'
JAURES_EXO = 'https://www.jean-jaures.org/publication/le-capitalisme-ne-sinteresse-pas-a-nous/'
NUSO_EXO = 'https://www.nuso.org/articulo/exocapitalismo-trabajo-tecnofeudalismo-capitalismo-trabajo-tecnocapitalismo/'
INC_SEMIOTICS = 'https://networkcultures.org/blog/publication/network-notion-1/'
INC_SEMIOTICS_PDF = 'https://networkcultures.org/wp-content/uploads/2023/12/INC_nn1_Semiotics-of-the-End_Digi.pdf'
INC_SBORDONI = 'https://networkcultures.org/blog/2025/09/06/capitalism-semiotics-and-the-subjectivities-of-the-end-interview-with-alessandro-sbordoni/'
EPOCHE_SEMIOTICS = 'https://epochemagazine.org/70/semiotics-of-the-end-after-the-end-of-all-things'
TRIPLE_AMP = 'https://tripleampersand.org/anti-hauntology-the-semiotics-of-the-end'
XG_2021 = 'https://xenogothic.com/2021/02/06/anti-hauntology-new-forms-of-new/'
XG_2021B = 'https://xenogothic.com/2021/02/09/anti-hauntology-further-notes-on-temporal-specificities/'
XG_2026 = 'https://xenogothic.com/2026/07/24/the-work-of-mourning-on-anti-hauntology-and-accelerationism-again/'
EPOCHE_HAUNT = 'https://epochemagazine.org/94/hauntology-vs-retromania-a-note-on-the-future/'
BL_ARSENAULT = 'https://bluelabyrinths.com/2026/06/08/the-question-concerning-technology-is-political-lou-manuel-arsenault-on-aztec-cosmotechnic/'
ICI_TECHNODIV = 'https://www.ici-berlin.org/events/intelligence-and-technodiversity/'
FN_VACHNADZE = 'https://michel-foucault.com/2024/10/15/giorgi-vachnadze-christian-eschatology-of-artificial-intelligence-pastoral-technologies-of-cybernetic-flesh-2024/'
EPOCHE_VACHNADZE = 'https://epochemagazine.org/73/the-bio-politics-of-artificial-intelligence-pastoral-technologies-and-eschatological-narratives'
BG_VACHNADZE = 'https://berlinergazette.de/artificial-revelations-between-enchantment-and-enhancement/'
NASSIF_REPO = 'https://run.unl.pt/entities/publication/ef6ed8a8-0b74-41f5-a7fe-adf80cff0dac'
URBANOMIC_OLSSON = 'https://www.urbanomic.com/contributor/olsson-carl/'
CORS_OLSSON = 'https://www.cors.lu.se/en/collaboration/affiliated-researchers/carl-olsson'
WP_NEYRAT = 'https://en.wikipedia.org/wiki/Fr%C3%A9d%C3%A9ric_Neyrat'
NEYRAT_DIAPHANES = 'https://diaphanes.com/person/frederic-neyrat-2267'
ALIENOCENE = 'https://alienocene.com/2019/06/19/cosmic-graffiti/'
SZEPANSKI_PALGRAVE = 'https://link.springer.com/book/9783030931506'
DEWP_SZEPANSKI = 'https://de.wikipedia.org/wiki/Achim_Szepanski'

# CoreCore
WP_CORECORE = WP('Corecore')
HYPERALLERGIC_CORECORE = 'https://hyperallergic.com/795957/what-does-tiktoks-corecore-have-to-do-with-dada/'
DOMUS_CORECORE = 'https://www.domusweb.it/en/news/2023/02/22/what-is-corecore-tiktoks-latest-aesthetic-obsession.html'

# Lineages: reference works
SEP_DELEUZE = SEP('deleuze'); SEP_BAUDRILLARD = SEP('baudrillard'); SEP_LYOTARD = SEP('lyotard'); SEP_FOUCAULT = SEP('foucault')
SEP_HEIDEGGER = SEP('heidegger'); SEP_DERRIDA = SEP('derrida'); SEP_MARX = SEP('marx'); SEP_KANT = SEP('kant')
IEP_LACAN = 'https://iep.utm.edu/lacweb/'
WP_ANTIOEDIPUS = WP('Anti-Oedipus'); WP_ATP = WP('A Thousand Plateaus'); WP_BWO = WP('Body without organs')
WP_SCHIZO = WP('Schizoanalysis'); WP_MINOR = WP('Kafka: Toward a Minor Literature'); WP_LIBIDINAL = WP('Libidinal Economy')
WP_SIMULACRA = WP('Simulacra and Simulation'); WP_HYPERREAL = WP('Hyperreality'); WP_CCRU = WP('Cybernetic Culture Research Unit')
WP_LAND = WP('Nick Land'); WP_ACC = WP('Accelerationism'); WP_HYPERSTITION = WP('Hyperstition'); WP_FISHER = WP('Mark Fisher')
WP_CAPREAL = WP('Capitalist Realism'); WP_HAUNT = WP('Hauntology'); WP_BERARDI = WP('Franco Berardi'); WP_STIEGLER = WP('Bernard Stiegler')
WP_SIMONDON = WP('Gilbert Simondon'); WP_HUI = WP('Yuk Hui'); WP_LARUELLE = WP('François Laruelle'); WP_NONPHIL = WP('Non-philosophy')
WP_MILLEPLATEAUX = WP('Mille Plateaux (record label)'); WP_GUATTARI = WP('Félix Guattari')
WP_FERENCZI = WP('Sándor Ferenczi'); WP_PRECIADO = WP('Paul B. Preciado'); WP_LAMARRE = WP('Thomas Lamarre')
WP_PORYGON = WP('Dennō Senshi Porygon'); WP_BIOPOWER = WP('Biopower'); WP_GOVERNMENTALITY = WP('Governmentality')
WP_SIAHKAL = WP('Siahkal incident'); WP_JAZANI = WP('Bizhan Jazani'); WP_FEDAI = WP("Organization of Iranian People's Fedai Guerrillas")
WP_KARATANI = WP('Kojin Karatani'); WP_DESCOLA = WP('Philippe Descola'); WP_VIVEIROS = WP('Eduardo Viveiros de Castro')
WP_ONTOTURN = WP('Ontological turn'); WP_BONFIL = WP('Guillermo Bonfil Batalla'); WP_CAILLOIS = WP('Roger Caillois')
WP_TERAYAMA = WP('Throw Away Your Books, Rally in the Streets'); WP_DADA = WP('Dada'); WP_DOCUMENTA15 = WP('Documenta fifteen')
WP_SOPHIE = WP('Sophie (musician)'); WP_ARCA = WP('Arca (musician)'); WP_CARETAKER = WP('Everywhere at the End of Time')
WP_TECHNOFEUD = WP('Technofeudalism'); WP_DARKENL = WP('Dark Enlightenment'); WP_XENOFEM = WP('Xenofeminism')
URBANOMIC = 'https://www.urbanomic.com/'; WP_ZERO = WP('Zero Books'); WP_REPEATER = WP('Repeater Books'); WP_INC = WP('Institute of Network Cultures')
WP_WARK = WP('McKenzie Wark'); WP_NOYS = WP('Benjamin Noys'); WP_SHAVIRO = WP('Steven Shaviro'); WP_BRASSIER = WP('Ray Brassier')
WP_SPECTERS = WP('Specters of Marx'); WP_BEYOND = WP('Beyond the Pleasure Principle'); WP_SIMMEL = WP('Georg Simmel')
WP_FASHIONSYS = WP('The Fashion System'); WP_CYBORG = WP('A Cyborg Manifesto')
WP_GRIEFBOT = WP('Deadbot'); WP_POSTINTERNET = WP('Post-Internet')

# Primary texts available online
ACC_MANIFESTO = 'https://criticallegalthinking.com/2013/05/14/accelerate-manifesto-for-an-accelerationist-politics/'
XENOFEM = 'https://laboriacuboniks.net/manifesto/xenofeminism-a-politics-for-alienation/'
KPUNK = 'http://k-punk.abstractdynamics.org/'
JAMESON_FUTURE = 'https://newleftreview.org/issues/ii21/articles/fredric-jameson-future-city'
MOROZOV = 'https://newleftreview.org/issues/ii133/articles/evgeny-morozov-critique-of-techno-feudal-reason'
HUI_COSMOPOLITICS = 'https://www.e-flux.com/journal/86/161887/cosmotechnics-as-cosmopolitics/'
SHAVIRO_NSL = 'https://manifold.umn.edu/projects/no-speed-limit'
CULP_DARK = 'https://www.upress.umn.edu/9781517900670/dark-deleuze/'
FOUCAULT_OMNES = 'https://tannerlectures.utah.edu/_resources/documents/a-to-z/f/foucault81.pdf'

# Scholarship (DOIs checked against Crossref)
FISHER_HAUNT = DOI('10.1525/fq.2012.66.1.16')
GRAEBER_ALTERITY = DOI('10.14318/hau5.2.003')
TODD_ONTO = DOI('10.1111/johs.12124')
CAILLOIS_MIMICRY = DOI('10.2307/778354')
SIMMEL_FASHION = DOI('10.1086/222102')
DEADBOTS = DOI('10.1007/s13347-024-00744-w')
HUI_TECHNE = DOI('10.5840/techne201711876')
SUNDER_RAJAN = DOI('10.1215/9780822388005')
REGNAULD = 'https://www.politis.fr/articles/2026/09/entretien-irenee-regnauld-la-technologie-nest-pas-intrinsequement-fasciste/'
TOSCANO = 'https://bianet.org/haber/alberto-toscano-ais-ontology-layer-is-being-seamlessly-integrated-into-colonial-fascist-rule-324843'
GERACI = DOI('10.1093/acprof:oso/9780195393026.001.0001')
WP_QCT = WP('The Question Concerning Technology'); BF_MARKETS = '/issues/4/articles/08/'
