# Part 10 (critique, reading order, annotated guide) of article 6.04, run from gen76.py.
opener(10, 'Reading the field critically', 'CRITIQUE|ORDER|GUIDE', 'The strongest objections to minor theory, how to read it well, a reading order, and an annotated guide to all eighteen books.')

essay('Five objections', 'OBJECTIONS', [
 "<b>1. Capital as subject.</b> The field's boldest books make capital, simulation or technics the only agent in history. Wark's reply to <em>Exocapitalism</em> generalizes: this is how the world looks from capital's side when popular movements are weak, and theory that adopts that view becomes capital's theology (" + a('e-flux', WARK_EXO) + "). The left critics of <em>Exocapitalism</em> in " + a('Nueva Sociedad', NUSO_EXO) + " make the material version of the point: labor, infrastructure, energy and states have not gone anywhere. The objection does not refute the books; it asks what their descriptions leave out, and why.",
 "<b>2. Concept inflation.</b> Exo-, semio-, techno-feudal, surveillance, platform, rentier: the field produces renamings of the present faster than it tests them. Morozov's " + a('critique of techno-feudal reason', MOROZOV) + " is a model of what testing looks like: take the concept's empirical claims and check them against how firms actually earn money. Few of the catalog's concepts have been tested this way, and some (the end as a sign, the amachine) are not the kind of claim that could be.",
 "<b>3. Strawmen and ancestors.</b> The hauntology debate shows a field arguing about what its dead founders meant; Colquhoun and the Epoché critic argue that Fisher has become a caricature useful for positioning (" + a('Xenogothic', XG_2026) + "; " + a('Epoché', EPOCHE_HAUNT) + "). Land plays the opposite role, a disowned ancestor whose concepts are kept and whose politics are mocked. Readers should check positions against the primary texts, most of which are short and many of which are online.",
 "<b>4. Style and truth.</b> Sbordoni's candid remark that he is “not searching for the truth” (" + a('INC', INC_SBORDONI) + ") describes a genre that values intensity, provocation and atmosphere. That is a legitimate aim for writing, but it changes how the books should be used: as lenses and provocations, not as findings. The risk is greatest where the books touch empirical domains, finance, biology, media effects and AI, where there is a literature that can check them.",
 "<b>5. Whose world?</b> The ontological-turn critiques by " + a('Graeber', GRAEBER_ALTERITY) + " and " + a('Todd', TODD_ONTO) + " apply beyond anthropology. A theory of the end of the world built from Anglophone pop culture, a cosmotechnic built from colonial sources, a revolutionary resurrected by a language model: each speaks for others, and each should be read with the question of who else could speak."])

essay('What the field does well', 'STRENGTHS', [
 "Against those objections, the field has real strengths, and they are why it is worth an introduction. It <b>takes technology seriously as a philosophical subject</b> without either cheerleading or refusal: the catalog's books on AI disagree with one another, but none treats AI as a mere tool or a mere threat. It <b>reads culture closely</b>: its best pages, on SaaS companies folding into each other, on a Pokémon episode, on a pair of shoes, notice things academic writing usually does not. It <b>keeps lineages alive</b> that universities have let lapse, Baudrillard, Ferenczi, Simondon, Laruelle, and puts them in conversation with the present. And it <b>publishes quickly and cheaply</b>, in conversation with its readers, which is how the hauntology debate could happen in public over five years.",
 "It also offers something readers of bitfilter's technical articles may value: a vocabulary for what the technologies discussed elsewhere in this zine do to experience, institutions and value. The descriptions of lift and fold in <em>Exocapitalism</em> are, at bottom, descriptions of the software economy that " + a('bitfilter 1.11', BF_AGENTECON) + " analyzes in economists' terms; <em>Christian Eschatology of AI</em> describes in Foucault's terms the rhetoric that " + a('bitfilter 3.07', BF_LIMITS) + " examines technically. Reading both is better than reading either."])

lines('How to read these books', [
 ('Start from the primary sources', 'Read the short originals before the commentaries: Fisher\'s <em>Capitalist Realism</em> (about 80 pages), the ' + a('#Accelerate manifesto', ACC_MANIFESTO) + ', ' + a('Fisher on hauntology', FISHER_HAUNT) + ', Hui\'s ' + a('“Cosmotechnics as Cosmopolitics”', HUI_COSMOPOLITICS) + ', Foucault\'s ' + a('“Omnes et Singulatim”', FOUCAULT_OMNES) + ', Caillois\'s ' + a('“Mimicry”', CAILLOIS_MIMICRY) + '.'),
 ('Separate the description from the thesis', 'Most books combine a vivid description (of software firms, fashion, television) with a sweeping thesis (capital is not human; the end is a sign). The descriptions are often valuable even when the thesis is not.'),
 ('Ask what would count against it', 'For each diagnostic concept, ask what observation would show it wrong. Where the answer is nothing, read it as a lens.'),
 ('Follow the argument online', 'The field argues in public: reviews in e-flux and Epoché, replies on Xenogothic, interviews in Blue Labyrinths and the INC blog. The debates are often better than the books.'),
 ('Check the empirical claims', 'Finance, biology, media effects and AI have literatures. When a book makes a claim in those domains, check it there; bitfilter\'s technical articles are one place to start.'),
 ('Mind the author', 'Pen names, collectives and translators are part of the field\'s design. Respect anonymity; read translations knowing that the English is itself an interpretation.')])

table('A reading order', ['Step', 'Read', 'Why'], [
 ['1', 'Fisher, <em>Capitalist Realism</em>; ' + a('“What Is Hauntology?”', FISHER_HAUNT), 'The shared vocabulary; short'],
 ['2', a('Sbordoni, <em>Semiotics of the End</em>', INC_SEMIOTICS_PDF) + ' (free PDF)', 'The catalog\'s most direct reply to Fisher'],
 ['3', a('Colquhoun 2021', XG_2021) + ', ' + a('2026', XG_2026) + '; ' + a('Epoché 2026', EPOCHE_HAUNT), 'The hauntology debate, in public'],
 ['4', 'Bluemink, <em>The Future Is Not Lost</em>', 'The counter-concept, and Stiegler and Simondon'],
 ['5', a('Williams and Srnicek', ACC_MANIFESTO) + '; ' + a('Wikipedia: Accelerationism', WP_ACC), 'Accelerationism before reading its heirs'],
 ['6', 'Poliks and Alonso Trillo, <em>Exocapitalism</em>, with ' + a('Wark', WARK_EXO) + ' and ' + a('Chardot', JAURES_EXO), 'The strongest book, with its best critics'],
 ['7', 'Szepanski, <em>In the Delirium of the Simulation</em>', 'Baudrillard and finance'],
 ['8', a('Hui, “On Cosmotechnics”', HUI_TECHNE) + '; Arsenault, <em>Of Enemies &amp; Venison</em>; ' + a('Graeber', GRAEBER_ALTERITY) + ', ' + a('Todd', TODD_ONTO), 'Cosmotechnics and its objections'],
 ['9', 'Vachnadze; Neyrat, <em>Traumachine</em>; Carrière; <em>SIAHKAL 2.0</em>; ' + a('deadbots', DEADBOTS), 'Four views of AI'],
 ['10', 'Damato (both); Nassif; ' + a('Nassif\'s manuscript', NASSIF_REPO), 'Psychoanalysis after the internet'],
 ['11', 'M.Y.B. trilogy; ' + a('Simmel', SIMMEL_FASHION) + '; ' + a('Sunder Rajan', SUNDER_RAJAN), 'Bodies, biology and fashion'],
 ['12', 'Olsson; ' + a('Caillois', CAILLOIS_MIMICRY) + '; the CoreCore volume; niko mas', 'Space, and the scene']],
 'An order for a reader new to the field; each step can be read alone. Free texts are linked.')

lines('Annotated guide, I: 2023–2024', [
 ('<em>Affects &amp; Dreams: a Manual for Becoming</em> (niko mas, 2023)', 'The press\'s manifesto and origin story, from radio and music to publishing; a “schizo-guide” to its practice. Free e-book. Part 9.'),
 ('<em>Where Does a Body Begin?</em> (M.Y.B., 2023; 3rd ed. 2025)', 'Essays by an anonymous biologist on how grants, industry and corporations shape the life sciences. Read with Sunder Rajan and Cooper. Part 7.'),
 ('<em>Technically Man Dwells upon this Earth</em> (Ulysse Carrière, 2023)', 'A short, radical thesis on AI and art: AI cannot make art, but most art is what AI makes; “the artist is cancelled.” Foreword by Louis Morelle. Part 6.'),
 ('<em>Christian Eschatology of Artificial Intelligence</em> (Giorgi Vachnadze, 2024)', 'A Foucauldian genealogy linking Christian pastoral power to platform self-governance and AI prophecy. See the ' + a('Epoché excerpt', EPOCHE_VACHNADZE) + '. Part 6.'),
 ('<em>Dialogues on CoreCore &amp; the Contemporary Online Avant-Garde</em> (0nty and Dylan Smith, eds., 2024)', 'Anthology, artbook and proceedings of a 2023 New York symposium on TikTok collage, with 40+ contributors. Part 9.'),
 ('<em>Semiotics of the End</em> (Alessandro Sbordoni, 2023 INC; Becoming 2024)', 'Thirteen essays on the end of the world as a sign of semio-capitalism, against capitalist realism. Free PDF from INC. Part 4.')])

lines('Annotated guide, II: 2025', [
 ('<em>Unconscious/Television</em> (Lucas Ferraço Nassif, 2nd ed. 2025)', 'A post-Lacanian, Guattarian theory of many unconsciouses modeled on anime\'s layered planes, tested on the 1997 Pokémon episode. Part 5.'),
 ('<em>In the Delirium of the Simulation</em> (Achim Szepanski, 3rd ed. 2025)', 'A comprehensive reading of Baudrillard by a theorist of finance and techno-label founder, with chapters on the financial simulacrum and AI. Part 3.'),
 ('<em>Exocapitalism</em> (Marek Poliks and Roberto Alonso Trillo, 2025)', 'Capital as an inhuman “algorithmic germ” of arbitrage; fold, lift and drag. The catalog\'s most reviewed book. Introduction by Charles Mudede, afterword by Alex Quicho. Part 3.'),
 ('<em>Multiplication of Organs Manifesto</em> (Christian Nirvana Damato, 2025)', 'The smartphone as organ; desire, identity and the body under technocapital, from Masoch, Ballard and Bataille to OnlyFans. Afterword by Bifo. Part 5.'),
 ('<em>SIAHKAL 2.0</em> (Parham Ghalamdar, 2025)', 'An AI-assisted translation and reinterpretation of the Iranian Marxist Bizhan Jazani; an artwork about machine resurrection. Free online. Part 6.'),
 ('<em>Empires Over Skin</em> (M.Y.B., 2025)', 'Fashion as a philosophical black hole, unraveled from a pair of shoes through production, finance and semiotics. Part 7.')])

lines('Annotated guide, III: 2026', [
 ('<em>Retrograde Prometheus</em> (Christian Nirvana Damato, 2026)', 'Desire as negentropic and calculative, and therefore in affinity with computation; psychoanalysis after the ontological turn. Part 5.'),
 ('<em>Of Enemies &amp; Venison</em> (Lou Manuel Arsenault, 2026)', 'Hui\'s cosmotechnics and the ontological turn applied to Aztec warfare and hunting; a “Deep Mexico” buried by colonialism. Part 8.'),
 ('<em>The Future Is Not Lost</em> (Matt Bluemink, 2026)', 'Anti-hauntology: SOPHIE, Arca, Stiegler, Simondon and solarpunk against Fisher\'s lost futures; read with its critics. Part 4.'),
 ('<em>The Mouth That Eats Itself</em> (Carl Olsson, 2026)', 'Geography as the representation through which animals and humans free themselves from space, and its transcendental self-contradiction; Kant and mimicry. Part 8.'),
 ('<em>Traumachine</em> (Frédéric Neyrat, trans. 0nty, 2026)', 'Trauma as the condition of existence; the amachine, “a machine that lacks”; against both Luddism and accelerationism, and against artificial fascism. Part 6.'),
 ('<em>Will We Be Beautiful?</em> (M.Y.B., 2026)', 'The fashion inquiry continued, insisting on beauty: no one can stand outside fashion, and “you cannot signify nothing.” Part 7.')])
