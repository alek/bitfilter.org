# Reading paths, assessment, closing, glossary, reading list and colophon of article 6.12, run from gen85.py.
lines('Six reading paths through the thread', [
 ('How things get built', 'The Soul of a New Machine; The Mythical Man-Month; The Dream Machine; The Making of the Atomic Bomb; How Apollo Flew to the Moon; Chip War; Breakneck.'),
 ('How power works', 'The Power Broker (or start with The Path to Power); Moral Mazes; The Unaccountability Machine; The Dictator\'s Handbook; The Origins of Political Order; Orwell on Burnham.'),
 ('Minds and machines in fiction', 'Player Piano; Flowers for Algernon; The Invincible; Permutation City; Blindsight; Klara and the Sun; There Is No Antimemetics Division; Valuable Humans in Transit.'),
 ('A first literary canon', 'Lonesome Dove; East of Eden; Stoner; The Remains of the Day; Ficciones; Life A User\'s Manual; James.'),
 ('Fun, unapologetically', 'Dungeon Crawler Carl; the Bobiverse; The First Fifteen Lives of Harry August; The 7½ Deaths of Evelyn Hardcastle; the Culture; Fafhrd and the Gray Mouser.'),
 ('Talking and thinking', 'Difficult Conversations; Nonviolent Communication; Feeling Good; Mathematica; Peak; The Design of Everyday Things.')])

essay('Assessment', 'ASSESSMENT', [
 "Read as a whole, the 2026 thread describes a readership that is more literary than its reputation, older in its tastes than its age, and drawn to the same few questions in every genre: how complex systems are built and governed, what minds are, and what a person owes the institutions they serve. The most-named nonfiction is about power (Caro) and engineering (Kidder); the most-named fiction is about copies of minds, machine civilizations and memory (qntm, Egan, Banks); and the single most-named book is a game-shaped satire of an entertainment industry run by an AI, which its fans and critics read correctly in opposite ways.",
 "Its blind spots are those of its demographic: few women authors, few translations, little biology, medicine or economics outside the American frame. Its strength is that its arguments are specific. The best exchanges, about Caro's bridges, Gladwell's history and Codreanu's politics, were corrections with evidence, and they are worth more than any ranking. A reader who wants to use the thread well should treat it as this article has: as a map of where to start, with the critics' replies read alongside the recommendations."])

shout('Closing', 'READ|ON')

lines('Glossary', [
 ('Accountability sink', 'Dan Davies: a rule, process or system that absorbs decisions so that nobody can be held to answer for them.'),
 ('Antimeme', 'qntm: an idea that resists being remembered or transmitted, by analogy with a meme.'),
 ('Brooks\'s law', 'Adding people to a late software project makes it later.'),
 ('Conway\'s law', 'Systems mirror the communication structure of the organizations that design them.'),
 ('Cumulative advantage', 'Success that makes further success more likely; the Matthew effect.'),
 ('Deliberate practice', 'Ericsson: effortful practice designed to fix specific weaknesses, with feedback.'),
 ('Dust theory', 'Egan: a mind as a pattern of computation is indifferent to the order and place its states are computed.'),
 ('LitRPG', 'Fiction set inside visible game mechanics: levels, stats, skills.'),
 ('Oulipo', 'French workshop (1960) for writing under formal and mathematical constraints.'),
 ('Progression fantasy', 'Fantasy whose main pleasure is a character\'s steady growth in power.'),
 ('Selectorate theory', 'Bueno de Mesquita: politics explained by the size of the coalition a leader needs.'),
 ('Survivorship bias', 'Drawing conclusions from the cases that survived a selection process, ignoring the rest.'),
 ('Theory of constraints', 'Goldratt: a system\'s throughput is set by its bottleneck.'),
 ('Viable system model', 'Stafford Beer: an organization as nested systems, each matching the variety of its environment.'),
 ('Web serial', 'Fiction published chapter by chapter online, often reader-funded.')])

lines('Reading list', [
 ('The thread', a('Ask HN: Best book you read in 2026?', THREAD) + '. Earlier threads: ' + ', '.join(a(str(y), u) for y, u in PREV.items()) + '. Aggregators: ' + a('hackerbooks.org', HACKERBOOKS) + ', ' + a('hn-readings', HNREADINGS) + '. ' + a('Oxide and Friends', OXIDE_BOOKS) + '.'),
 ('Makers and machines', a('The Soul of a New Machine', WP_SOUL) + '. ' + a('The Mythical Man-Month', WP_MMM) + '. ' + a('No Silver Bullet', NOSILVER) + '. ' + a('Conway 1968', CONWAY68) + '. ' + a('Man-Computer Symbiosis', LICKLIDER) + '. ' + a('Chip War', WP_CHIPWAR) + '. ' + a('Apple in China', APPLECHINA) + '. ' + a('Breakneck', WP_BREAKNECK) + '. ' + a('The Infinity Machine', INFINITY) + '. ' + a('Careless People', WP_CARELESS) + '. ' + a('Coding Kids', NPR_SINGER) + '. ' + a('The Cuckoo\'s Egg', WP_CUCKOO) + '. ' + a('Sandworm', WP_SANDWORM) + '.'),
 ('Power', a('The Power Broker', WP_POWERBROKER) + '. ' + a('The Years of Lyndon Johnson', WP_LBJ) + '. ' + a('City Journal on the bridges', CITYJOURNAL) + '. ' + a('Caro stands by the subtitle', STREETSBLOG) + '. ' + a('Moral Mazes', WP_MORALMAZES) + '. ' + a('The Unaccountability Machine', WP_UNACCOUNT) + '. ' + a('Viable system model', WP_VSM) + '. ' + a('Selectorate theory', WP_SELECTORATE) + '. ' + a('The Managerial Revolution', WP_BURNHAM) + '. ' + a('Orwell on Burnham', ORWELL_BURNHAM) + '. ' + a('Mokyr\'s Nobel', NOBEL_MOKYR) + '. ' + a('The Everywhere Millionaire', EVERYWHERE) + '.'),
 ('Science history', a('The Making of the Atomic Bomb', WP_ATOMIC) + '. ' + a('Fresnel lens', WP_FRESNEL) + '. ' + a('Mathematica', BESSIS) + '. ' + a('Dirac\'s Principles', WP_DIRAC) + '. ' + a('Gödel, Escher, Bach', WP_GEB) + '. ' + a('The Design of Everyday Things', WP_DOET) + '.'),
 ('Speculative fiction', a('There Is No Antimemetics Division', WP_ANTIMEME) + '. ' + a('qntm', QNTM) + '. ' + a('Permutation City', WP_PERMCITY) + '. ' + a('Egan\'s FAQ', EGAN_DUST) + '. ' + a('Diaspora', WP_DIASPORA) + '. ' + a('A Few Notes on the Culture', BANKS_NOTES) + '. ' + a('The Invincible', WP_INVINCIBLE) + '. ' + a('Blindsight', WP_BLINDSIGHT) + '. ' + a('Peter Watts', BLINDSIGHT) + '. ' + a('Accelerando', ACCEL_TEXT) + '. ' + a('The Library of Babel', WP_BABEL) + '. ' + a('libraryofbabel.info', BABELINFO) + '.'),
 ('Genre and serials', a('Dungeon Crawler Carl', WP_DCC) + '. ' + a('LitRPG', WP_LITRPG) + '. ' + a('Progression fantasy', WP_PROGRESSION) + '. ' + a('The Wandering Inn', WP_WANDERING) + '. ' + a('Appendix N', WP_APPENDIXN) + '. ' + a('Epic Pooh', WP_EPICPOOH) + '. ' + a('On the Calculation of Volume', WP_CALCVOL) + '.'),
 ('Literature', a('Lonesome Dove', WP_LONESOME) + '. ' + a('East of Eden', WP_EDEN) + '. ' + a('Stoner', WP_STONER) + '. ' + a('Life A User\'s Manual', WP_PERECLIFE) + '. ' + a('Oulipo', WP_OULIPO) + '. ' + a('Graeco-Latin squares', WP_GRAECO) + '. ' + a('Edith Grossman', WP_GROSSMAN) + '. ' + a('Three Percent', WP_THREEPERCENT) + '. ' + a('Nobel 2025', NOBEL_KRASZ) + '. ' + a('Nobel 2024', NOBEL_HAN) + '.'),
 ('People', a('Nonviolent Communication', WP_NVC) + '. ' + a('Transactional analysis', WP_TA) + '. ' + a('Cognitive bibliotherapy meta-analysis', CBTBIBLIO) + '. ' + a('Ericsson 1993', ERICSSON93) + '. ' + a('Macnamara 2014', MACNAMARA) + '.'),
 ('Contested', a('The American Way of Killing', GLADWELL_BOOK) + '. ' + a('Quillette review', QUILLETTE_GLADWELL) + '. ' + a('Vital City review', VITALCITY) + '. ' + a('District of Columbia v. Heller', WP_HELLER) + '. ' + a('Objectivism', WP_RAND) + '. ' + a('Iron Guard', WP_IRONGUARD) + '. ' + a('New Atheism', WP_NEWATHEISM) + '. ' + a('Guns, Germs, and Steel', WP_GGS) + '.'),
 ('Reading research', a('E-readers and sleep', CHANG2015) + '. ' + a('Paper versus screens (Clinton)', CLINTON2019) + '. ' + a('Paper versus screens (Delgado)', DELGADO2018) + '. ' + a('Reading versus listening', ROGOWSKY) + '. ' + a('Kidd and Castano', KIDD2013) + '. ' + a('Panero and colleagues', PANERO2016) + '. ' + a('Dodell-Feder and Tamir', DODELL) + '. ' + a('MusicLab', SALGANIK) + '. ' + a('Matthew effect', MERTON) + '.'),
 ('In bitfilter', a('6.05 the 2027 predictions thread', BF_HNPRED) + '. ' + a('6.04 minor theory', BF_MINOR) + '. ' + a('4.09 Gibson and critical theory', BF_GIBSON) + '. ' + a('5.04 cyberpunk zines', BF_CYBERZINES) + '. ' + a('6.11 cybersecurity', BF_SEC) + '. ' + a('4.12 computational puzzles', BF_PUZZLES) + '. ' + a('4.08 marketplaces and recommenders', BF_MARKETS) + '. ' + a('4.03 memory', BF_MEMORY) + '.')])

sec('Colophon', f'''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 6.12, December 23, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>The thread</dt><dd>“Ask HN: Best book you read in 2026?” (item 51008021, posted December 22, 2026), read in full through the HN Algolia API on December 23, when it had {TH['comments']:,} comments from {TH['authors']} accounts; it was still growing. Commenters are paraphrased and credited by their Hacker News usernames, with links to their comments; quotations are a few words at most. The thread's text is not republished.</dd>
    <dt>Demonstration</dt><dd>scripts/demo85.py with the catalog scripts/demo85_books.py: {BK['catalog']} books and series identified by reading the whole thread, each with a search pattern; counts of comments and distinct accounts per book; category, author gender (as authors present themselves publicly), original language and year of first publication are the editor's annotations; the same patterns were applied to nine earlier threads (2010, 2011, 2012, 2019, 2021–2025). Pattern matching can miss paraphrases and, in older threads, produce false positives. Open Library was queried for publication years but its matches proved unreliable for reprinted classics, so years are the editor's.</dd>
    <dt>Links</dt><dd>DOIs were checked against Crossref, Wikipedia titles against the MediaWiki API, and every other URL fetched on December 23, 2026 (scripts/demo85_linkcheck.py). Publisher and bookseller pages that refuse automated requests were replaced by other sources.</dd>
    <dt>Caveats</dt><dd>Descriptions of books published in 2025 and 2026 rely on publishers, reviews and the thread rather than the editor's reading of every one. Claims made by commenters (for example about a book's sources, an author's history or an adaptation) are attributed to them. Gender and category assignments are judgments and shares should be read as approximate. A few historical details are given from standard references without a linked source: the Kidder and Caro biographical details, the Perec construction and the publication histories of older books.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('6.12', 'December 23, 2026', TITLE, SUBTITLE, DESC, 'BOOKS|2026', 'Three long shelves of book spines in grays on a black field, of uneven heights and widths; one wide spine on the middle shelf is almost white.', body)
os.makedirs(f'{ROOT}/issues/6/articles/12', exist_ok=True)
open(f'{ROOT}/issues/6/articles/12/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
