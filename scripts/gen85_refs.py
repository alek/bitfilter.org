# References for article 6.12 (the Hacker News "Best book you read in 2026?" thread, read as a guide to books and
# the ideas in them), run from gen85.py via exec(). DOIs were checked against Crossref and every URL was fetched on
# December 23, 2026 (scripts/demo85_linkcheck.py).
TITLE = 'The Hacker News guide to books, 2026: what one year-end thread recommends, the ideas behind its favorites, from Caro and Kidder to qntm, Egan and Dungeon Crawler Carl, and what the list leaves out'
SUBTITLE = 'A reading of the December 2026 “Best book you read in 2026?” thread: which books were named and how often, how the list compares with nine earlier threads, and, for each cluster (makers and machines, power and institutions, science and engineering history, speculative fiction in a year of AI, LitRPG and the serial web, the literary canon, talking to people, contested books), the ideas, the context, the critical reception and where to read further; with the research on reading itself and a critical look at whose books a technical forum recommends'
DESC = 'Article 6.12 of bitfilter: the Ask HN best book you read in 2026 thread analyzed. Book counts, categories, publication years, author gender and language; perennial recommendations across HN book threads since 2010; The Soul of a New Machine, The Mythical Man-Month, The Dream Machine, Chip War, Apple in China, The Infinity Machine, The AGI Chronicles, Careless People, Countdown to Zero Day; Robert Caro, The Power Broker and the parkway bridges, Moral Mazes, The Unaccountability Machine, Stafford Beer, The Dictator\'s Handbook, selectorate theory, Burnham, The Goal, Mokyr; The Making of the Atomic Bomb, Smil, Belich, Fresnel, Dirac, Bessis, Gödel Escher Bach; qntm, There Is No Antimemetics Division, SCP, Greg Egan, dust theory, Iain M. Banks, Lem, Blindsight, Anathem, Player Piano, Klara and the Sun, Borges, Library of Babel; Dungeon Crawler Carl, LitRPG, progression fantasy, Royal Road, web serials, Epic Pooh, Appendix N; Lonesome Dove, East of Eden, Stoner, Murakami, Perec, Oulipo, Wendell Berry, translation; Nonviolent Communication, CBT bibliotherapy, Gladwell, deliberate practice; reading on screens, e-readers and sleep, audiobooks, literary fiction and theory of mind, cumulative advantage, canon formation.'

def DOI(d): return f'https://doi.org/{d}'
def WP(t): return 'https://en.wikipedia.org/wiki/' + t.replace(' ', '_')
def HN(i): return f'https://news.ycombinator.com/item?id={i}'
def C(i): return HN(i)

# bitfilter
BF_HNPRED = '/issues/6/articles/05/'; BF_MINOR = '/issues/6/articles/04/'; BF_GIBSON = '/issues/4/articles/09/'
BF_CYBERZINES = '/issues/5/articles/04/'; BF_MEMORY = '/issues/4/articles/03/'; BF_MARKETS = '/issues/4/articles/08/'
BF_SEC = '/issues/6/articles/11/'; BF_PUZZLES = '/issues/4/articles/12/'; BF_EVENT = '/issues/3/articles/11/'
BF_POSTMETA = '/issues/5/articles/09/'; BF_MATH = '/issues/5/articles/12/'; BF_AGENTS = '/issues/6/articles/09/'
BF_HACKZINES = '/issues/5/articles/03/'

# The thread, its predecessors and aggregators
THREAD = HN(51008021)
PREV = {2010: HN(1973516), 2011: HN(3395061), 2012: HN(4966230), 2019: HN(21900498), 2021: HN(29668228),
        2022: HN(33849267), 2023: HN(38556188), 2024: HN(42268570), 2025: HN(46391572)}
HACKERBOOKS = 'https://hackerbooks.org/ask'; HACKERBOOKS26 = 'https://hackerbooks.org/2026'
HNREADINGS = 'https://hn-readings.pages.dev/'
OXIDE_BOOKS = 'https://oxide-and-friends.transistor.fm/'
ALGOLIA = 'https://hn.algolia.com/api'
OPENLIB = 'https://openlibrary.org/developers/api'

# Makers and machines
WP_SOUL = WP('The Soul of a New Machine'); WP_ECLIPSE = WP('Data General Eclipse MV/8000'); WP_SHOWSTOP = WP('Showstopper!')
WP_MMM = WP('The Mythical Man-Month'); WP_BROOKSLAW = WP("Brooks's law"); NOSILVER = DOI('10.1109/MC.1987.1663532')
WP_CONWAY = WP("Conway's law"); CONWAY68 = 'https://www.melconway.com/Home/Committees_Paper.html'
LICKLIDER = DOI('10.1109/THFE2.1960.4503259'); WP_LICK = WP('J. C. R. Licklider')
WP_SHOWSTOPPER = WP('Dave Cutler'); WP_UNIXHIST = WP('History of Unix')
WP_CHIPWAR = WP('Chip War'); APPLECHINA = WP('Apple in China')
NVIDIAWAY = 'https://wwnorton.com/books/9781324086710'
INFINITY = 'https://penguinrandomhouse.com/books/752231/the-infinity-machine-by-sebastian-mallaby/'
CFR_MALLABY = 'https://www.cfr.org/books/the-infinity-machine'
TNR_ROOSE = 'https://newrepublic.com/article/218061/superintelligence-debate-over'
WP_CARELESS = WP('Careless People'); WP_ZERODAY = WP('Kim Zetter'); WP_STUXNET = WP('Stuxnet')
WP_CUCKOO = WP("The Cuckoo's Egg (book)"); WP_SANDWORM = WP('Sandworm (book)')
NPR_SINGER = 'https://npr.org/2026/09/02/nx-s1-5953878/understanding-the-tech-giants-oversized-influence-in-american-schools'
WP_BREAKNECK = WP("Breakneck: China's Quest to Engineer the Future")

# Power and institutions
WP_POWERBROKER = WP('The Power Broker'); WP_LBJ = WP('The Years of Lyndon Johnson'); WP_MOSES = WP('Robert Moses')
CITYJOURNAL = 'https://www.city-journal.org/article/a-bridge-too-far-2'
STREETSBLOG = 'https://nyc.streetsblog.org/2019/04/10/robert-caro-stands-by-his-power-broker-sub-title-and-heres-why'
PI99 = 'https://99percentinvisible.org/episode/the-power-broker-12-robert-caro/transcript/'
WP_GELLMANN = WP('Gell-Mann amnesia effect')
WP_MORALMAZES = WP('Moral Mazes'); WP_VSM = WP('Viable system model'); WP_BEER = WP('Stafford Beer')
WP_POSIWID = WP('The purpose of a system is what it does'); WP_CYBERSYN = WP('Project Cybersyn')
WP_DICTATOR = WP("The Dictator's Handbook"); WP_SELECTORATE = WP('Selectorate theory')
WP_FUKUYAMA = WP('The Origins of Political Order'); WP_BURNHAM = WP('The Managerial Revolution')
ORWELL_BURNHAM = 'https://www.orwellfoundation.com/the-orwell-foundation/orwell/essays-and-other-works/second-thoughts-on-james-burnham/'
WP_TOC = WP('Theory of constraints'); WP_GOAL = WP('The Goal (novel)')
NOBEL_MOKYR = 'https://www.nobelprize.org/prizes/economic-sciences/2025/press-release/'
WP_TOCQUEVILLE = WP('Democracy in America'); WP_CCF = WP('Congress for Cultural Freedom')
EVERYWHERE = 'https://economics.princeton.edu/?p=53878'
WP_PIPER = WP('Who Paid the Piper%3F')

# Science and engineering history
WP_ATOMIC = WP('The Making of the Atomic Bomb'); WP_RHODES = WP('Richard Rhodes')
WP_SMIL = WP('Vaclav Smil'); WP_FRESNEL = WP('Fresnel lens'); WP_DIRAC = WP('The Principles of Quantum Mechanics')
WP_GEB = WP('Gödel, Escher, Bach'); WP_DOET = WP('The Design of Everyday Things'); WP_AFFORD = WP('Affordance')
BESSIS = 'https://yalebooks.yale.edu/book/9780300270884/mathematica/'
NEEDHAM = WP('Tristan Needham')
WP_APOLLO = WP('Apollo program'); WP_RIGHTSTUFF = WP('The Right Stuff (book)')
WP_BREAKFAST = WP('William Whewell'); WP_SCIENTIST = WP('Scientist#Etymology')
WP_BLACKDEATH = WP('Black Death')

# Speculative fiction
WP_SCP = WP('SCP Foundation'); WP_ANTIMEME = WP('There Is No Antimemetics Division'); QNTM = 'https://qntm.org/'
WP_PERMCITY = WP('Permutation City'); WP_DIASPORA = WP('Diaspora (novel)'); EGAN_DUST = 'https://www.gregegan.net/PERMUTATION/FAQ/FAQ.html'
WP_CULTURE = WP('The Culture'); WP_ASDS = WP('Autonomous spaceport drone ship'); BANKS_NOTES = 'http://www.vavatch.co.uk/books/banks/cultnote.htm'
WP_INVINCIBLE = WP('The Invincible'); WP_FIASCO = WP('Fiasco (novel)'); WP_LEM = WP('Stanisław Lem')
BLINDSIGHT = 'https://www.rifters.com/'; WP_BLINDSIGHT = WP('Blindsight (Watts novel)')
WP_ANATHEM = WP('Anathem'); WP_PLAYERPIANO = WP('Player Piano (novel)'); WP_KLARA = WP('Klara and the Sun')
WP_ALGERNON = WP('Flowers for Algernon'); WP_CANTICLE = WP('A Canticle for Leibowitz'); WP_HYPERION = WP('Hyperion (Simmons novel)')
WP_BABEL = WP('The Library of Babel'); BABELINFO = 'https://libraryofbabel.info/'; WP_SHORTSTAY = WP('A Short Stay in Hell')
WP_TLON = WP('Tlön, Uqbar, Orbis Tertius'); WP_THREEBODY = WP('The Three-Body Problem (novel)'); WP_DARKFOREST = WP('Dark forest hypothesis')
WP_CHILDRENTIME = WP('Children of Time (novel)'); WP_ACCEL = WP('Accelerando'); ACCEL_TEXT = 'https://www.antipope.org/charlie/blog-static/fiction/accelerando/accelerando-intro.html'
WP_NEUROMANCER = WP('Neuromancer'); WP_HEINLEIN = WP('Future History (Heinlein)'); WP_DUNE = WP('Dune Messiah'); WP_EXITPARTY = 'https://www.target.com/p/exit-party-by-emily-st-john-mandel-hardcover/-/A-1008344635'
SUBLIMATION = 'https://publishersweekly.com/9781250376794'

# LitRPG and serials
WP_LITRPG = WP('LitRPG'); WP_DCC = WP('Dungeon Crawler Carl')
WP_WANDERING = WP('The Wandering Inn'); WP_PROGRESSION = WP('Progression fantasy'); WP_EPICPOOH = WP('Epic Pooh')
WP_APPENDIXN = WP('Appendix N'); WP_FAFHRD = WP('Fafhrd and the Gray Mouser'); WP_ELRIC = WP('Elric of Melniboné')
WP_CALCVOL = WP('On the Calculation of Volume'); WP_HARRY = WP('The First Fifteen Lives of Harry August')
WP_KINDLEUNL = WP('Kindle Unlimited'); WP_SERIAL = WP('Web fiction'); WP_WORM = WP('Worm (web serial)')

# The literary canon
WP_LONESOME = WP('Lonesome Dove'); WP_EDEN = WP('East of Eden (novel)'); WP_STONER = WP('Stoner (novel)')
WP_MCCARTHY = WP('Stella Maris (novel)'); WP_ULYSSES = WP('Ulysses (novel)'); WP_IJ = WP('Infinite Jest')
WP_PERECLIFE = WP('Life A User\'s Manual'); WP_OULIPO = WP('Oulipo'); WP_KNIGHT = WP("Knight's tour")
WP_GRAECO = WP('Graeco-Latin square'); WP_BERRY = WP('Wendell Berry'); WP_REMAINS = WP('The Remains of the Day')
WP_MURAKAMI = WP('Haruki Murakami'); WP_QUIXOTE = WP('Don Quixote'); WP_GROSSMAN = WP('Edith Grossman')
NOBEL_HAN = 'https://www.nobelprize.org/prizes/literature/2024/summary/'; NOBEL_FOSSE = 'https://www.nobelprize.org/prizes/literature/2023/summary/'
NOBEL_KRASZ = 'https://www.nobelprize.org/prizes/literature/2025/summary/'; NOBEL_ISHIGURO = 'https://www.nobelprize.org/prizes/literature/2017/summary/'
PULITZER_JAMES = WP('James (novel)'); WP_PYNCHON_ST = WP('Shadow Ticket')
WP_WOLFHALL = WP('Wolf Hall'); WP_BELOVED = WP('Beloved (novel)'); WP_MIDDLEMARCH = WP('Middlemarch')

# Talking to people and the self
WP_NVC = WP('Nonviolent Communication'); WP_TA = WP('Transactional analysis'); WP_FEELINGGOOD = WP('Feeling Good: The New Mood Therapy')
WP_FRANKL = WP("Man's Search for Meaning"); WP_MCKEE = WP('Robert McKee'); WP_LEARNED = WP('Learned helplessness')
CBTBIBLIO = DOI('10.1037/0735-7028.35.3.275')
ERICSSON93 = DOI('10.1037/0033-295X.100.3.363'); MACNAMARA = DOI('10.1177/0956797614535810'); WP_OUTLIERS = WP('Outliers (book)')

# Contested books
GLADWELL_BOOK = 'https://www.hachettebookgroup.com/titles/malcolm-gladwell/the-american-way-of-killing/9780316603782/'
QUILLETTE_GLADWELL = 'https://quillette.com/2026/11/27/malcolm-gladwell-hasnt-done-his-homework-the-american-way-of-killing-review/'
VITALCITY = 'https://www.vitalcitynyc.org/malcolm-gladwell-gun-violence-review/'
WP_SECOND = WP('Second Amendment to the United States Constitution'); WP_HELLER = WP('District of Columbia v. Heller')
WP_RAND = WP('Objectivism'); WP_FOUNTAINHEAD = WP('The Fountainhead')
WP_CODREANU = WP('Corneliu Zelea Codreanu'); WP_IRONGUARD = WP('Iron Guard')
WP_NEWATHEISM = WP('New Atheism'); WP_GGS = WP('Guns, Germs, and Steel')
WP_LEOPOLD = WP("King Leopold's Ghost")

# Reading itself
CHANG2015 = DOI('10.1073/pnas.1418490112'); CLINTON2019 = DOI('10.1111/1467-9817.12269'); DELGADO2018 = DOI('10.1016/j.edurev.2018.09.003')
ROGOWSKY = DOI('10.1177/2158244016669550'); KIDD2013 = DOI('10.1126/science.1239918'); PANERO2016 = DOI('10.1037/pspa0000064')
DODELL = DOI('10.1037/xge0000395'); SALGANIK = DOI('10.1126/science.1121066'); MERTON = DOI('10.1126/science.159.3810.56')
WP_SURVIVOR = WP('Survivorship bias'); WP_MORETTI = WP('Distant reading'); WP_CANON = WP('The Western Canon')
WP_VIDA = WP('VIDA: Women in Literary Arts'); WP_THREEPERCENT = 'https://www.rochester.edu/College/translation/threepercent/'
WP_CALCVOL_AUTHOR = WP('Solvej Balle'); WP_KATABASIS = WP('Katabasis (novel)'); WP_PIRANESI = WP('Piranesi (novel)'); WP_PROPHETSONG = WP('Prophet Song')
WP_UNACCOUNT = WP('The Unaccountability Machine'); WP_MALLABY = WP('Sebastian Mallaby'); WP_DINNIMAN = WP('Matt Dinniman'); WP_WATTS = WP('Peter Watts (author)')
