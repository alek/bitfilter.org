# References for article 7.04 (metaxological art and the wire), run from gen89.py via exec().
# DOIs were checked against Crossref and every other URL fetched on December 26, 2026 (scripts/demo89_linkcheck.py);
# pages behind bot challenges were confirmed through Internet Archive snapshots (listed in the link checker).
TITLE = 'Metaxological art and the wire: the between from Plato, Weil and Desmond to Serres and Kittler, artworks about packets, cables, Wi-Fi and signals in transit, ephemerality from Fluxus to net.art, and the heavy infrastructure under the immaterial'
SUBTITLE = 'A survey of art about what lies between sender and receiver: the philosophy of the metaxu and William Desmond\'s metaxological metaphysics, the media theory of messengers, parasites and protocols, the antecedents in telecommunication art, process and auto-destruction, net.art that made the network\'s delays and failures its material, the artists who photographed cable landings, painted Wi-Fi with light and grew gardens from packets, the paradox of conserving the ephemeral, and the critique of the immaterial'
DESC = 'Article 7.04 of bitfilter: art of the in-between. Plato\'s metaxu in the Symposium, Simone Weil\'s metaxu, Eric Voegelin\'s metaxy and the metaxis of metamodernism; William Desmond\'s four senses of being and his metaxological account of art against Hegel; Serres\'s parasite and Hermes, Kittler, Shannon\'s noise, Peters\'s elemental media, Galloway\'s protocol and Excommunication, Starosielski\'s undersea network, Hu\'s cloud, Chun\'s enduring ephemeral, Ernst\'s time-critical media; antecedents from Duchamp\'s delay in glass and Moholy-Nagy\'s telephone pictures to Fluxus scores, Tinguely, Metzger, Lippard\'s dematerialization, Burnham\'s systems esthetics and Software, Haacke, Les Immatériaux, Hole-in-Space, The World in 24 Hours, Ascott\'s telematic art, Lucier and Basinski; net.art that exposed the wire (JODI, Lialina, Shulgin, Bunting, I/O/D, Jevbratt, Napier, Staehle, the Mattes, Summer, Hosted); infrastructure art (Paglen, Evan Roth, Burrington, Arnall, Oliver, Bartholl, Bitnik, Bridle, Moll, Solar Protocol, The Pirate Cinema, Gerrard, Crawford and Joler, Ikeda, Abu Hamdan); glitch and compression (Menkman, Steyerl\'s poor image); conservation of the ephemeral; recent exhibitions and magazine debates; and measurements: submarine cable lengths and light time, traceroutes to five continents, a page arriving in pieces, and how many cited net artworks still answer at their first address.'

def DOI(d): return f'https://doi.org/{d}'
def WP(t): return f'https://en.wikipedia.org/wiki/{t}'

# bitfilter (checked against scripts/articles.json titles, December 26, 2026)
BF_LOWRES = '/issues/0/articles/01/'     # 0.01 Low-resolution computer art
BF_DIGART = '/issues/1/articles/03/'     # 1.03 Theory of digital art since 2025
BF_NEWMEDIA = '/issues/2/articles/04/'   # 2.04 Internet and new media art
BF_EVENT = '/issues/3/articles/11/'      # 3.11 Event and being after Heidegger
BF_POSTNET = '/issues/4/articles/04/'    # 4.04 Post-internet art
BF_NYCCC = '/issues/4/articles/06/'      # 4.06 New York creative computing and art-and-technology communities
BF_MUSIC = '/issues/4/articles/07/'      # 4.07 Experimental electronic music
BF_GIBSON = '/issues/4/articles/09/'     # 4.09 William Gibson and critical theory
BF_OBFUSC = '/issues/5/articles/01/'     # 5.01 Obfuscation, steganography and adversarial resistance to AI
BF_COLLAGE = '/issues/5/articles/02/'    # 5.02 Collage and photomontage
BF_POSTMETA = '/issues/5/articles/09/'   # 5.09 Postmetaphysical thinking
BF_MINOR = '/issues/6/articles/04/'      # 6.04 Minor theory after Deleuze, Baudrillard, Land and Fisher
BF_CRAWLERS = '/issues/6/articles/10/'   # 6.10 Site operators against AI crawlers and agents
BF_WASM = '/issues/7/articles/02/'       # 7.02 WebAssembly from the inside

# Philosophy of the between
METAXY = WP('Metaxy')
SYMPOSIUM = 'https://www.perseus.tufts.edu/hopper/text?doc=Perseus%3Atext%3A1999.01.0174%3Atext%3DSym.%3Asection%3D202e'
SYMPOSIUM_WP = WP('Symposium_(Plato)')
WEIL = WP('Simone_Weil')
VOEGELIN = WP('Eric_Voegelin')
DESMOND_WP = WP('William_Desmond_(philosopher)')
DESMOND_BETWEEN = 'https://sunypress.edu/Books/B/Being-and-the-Between'
DESMOND_AOO = 'https://sunypress.edu/Books/A/Art-Origins-Otherness'
DESMOND_PHILOTHERS = 'https://sunypress.edu/Books/P/Philosophy-and-Its-Others'
DESMOND_READER = 'https://sunypress.edu/Books/T/The-William-Desmond-Reader'
DESMOND_THINKING = DOI('10.1007/978-3-319-98992-1')
DESMOND_CHURCHLIFE = 'https://churchlifejournal.nd.edu/articles/when-wonder-strikes-william-desmonds-metaphysics-of-excess/'
DESMOND_ART_ABS = 'https://sunypress.edu/Books/A/Art-and-the-Absolute'
METAMOD = DOI('10.3402/jac.v2i0.5677')
METAMOD_WP = WP('Metamodernism')

# Media theory
SERRES = WP('Michel_Serres')
PARASITE = 'https://www.upress.umn.edu/9780816644568/the-parasite/'
SHANNON = DOI('10.1002/j.1538-7305.1948.tb01338.x')
KITTLER = WP('Friedrich_Kittler')
PETERS_CLOUDS = DOI('10.7208/chicago/9780226253978.001.0001')
PETERS_AIR = DOI('10.7208/chicago/9780226922638.001.0001')
PROTOCOL = DOI('10.7551/mitpress/5658.001.0001')
EXCOMM = DOI('10.7208/chicago/9780226925233.001.0001')
STAROSIELSKI = DOI('10.1215/9780822376224')
SURFACING = 'http://surfacing.in/'
HU_CLOUD = DOI('10.7551/mitpress/9780262029513.001.0001')
CHUN_EPHEMERAL = DOI('10.1086/595632')
CHUN_UPDATING = DOI('10.7551/mitpress/10483.001.0001')
ERNST_ARCHIVE = 'https://www.upress.umn.edu/9780816677665/digital-memory-and-the-archive/'
PARIKKA_GEOLOGY = DOI('10.5749/minnesota/9780816695515.001.0001')
MATTERN = DOI('10.5749/minnesota/9781517902438.001.0001')
CUBITT_FINITE = 'https://www.dukeupress.edu/finite-media'
BRATTON_STACK = DOI('10.7551/mitpress/9780262029575.001.0001')
BRIDLE_DARK = DOI('10.1080/1369118x.2019.1610026')
HOGAN_WATER = DOI('10.1177/2053951715592429')
LOVINK_EXTINCTION = 'https://networkcultures.org/blog/publication/extinction-internet/'
IMMATERIAUX_30 = 'https://meson.press/books/30-years-after-les-immateriaux/'

# Antecedents
LARGE_GLASS = WP('The_Bride_Stripped_Bare_by_Her_Bachelors,_Even')
MOHOLY = WP('L%C3%A1szl%C3%B3_Moholy-Nagy')
FLUXUS = WP('Fluxus')
EVENT_SCORE = WP('Event_score')
TINGUELY = WP('Homage_to_New_York')
METZGER = WP('Auto-destructive_art')
DEMATERIALIZATION = WP('Dematerialization_(art)')
BURNHAM_SYSTEMS = 'https://monoskop.org/images/0/03/Burnham_Jack_1968_Systems_Esthetics_Artforum.pdf'
BURNHAM = WP('Jack_Burnham')
HAACKE = WP('Hans_Haacke')
LYOTARD = WP('Jean-Fran%C3%A7ois_Lyotard')
HOLE_IN_SPACE = WP('A_Hole_in_Space')
ASCOTT = WP('Roy_Ascott')
PAIK_ORWELL = WP('Good_Morning,_Mr._Orwell')
DAVIS = WP('Douglas_Davis_(artist)')
KAC_TELEPORT = 'https://www.ekac.org/teleporting.html'
LUCIER = WP('I_Am_Sitting_in_a_Room')
BASINSKI = WP('The_Disintegration_Loops')
GONZALEZ_ROSS = 'https://www.artic.edu/artworks/152961/untitled-portrait-of-ross-in-l-a'
SEHGAL = WP('Tino_Sehgal')

# net.art
WHITNEY_ESSAY = 'https://whitney.org/essays/net-art-lives'
JODI = WP('Jodi_(art_collective)')
LIALINA = WP('Olia_Lialina')
LIALINA_WAR = 'http://www.teleportacia.org/war/'
SUMMER_RHIZOME = 'https://old.rhizome.org/editorial/2013/aug/08/olia-lialina-summer-2013'
SHULGIN = WP('Alexei_Shulgin')
COSIC = WP('Vuk_%C4%86osi%C4%87')
BUNTING = WP('Heath_Bunting')
NAPIER = WP('Mark_Napier_(artist)')
STAEHLE = WP('Wolfgang_Staehle')
MATTES = WP('Eva_and_Franco_Mattes')
ANTHOLOGY = 'https://anthology.rhizome.org/'
GEOCITIES = 'https://blog.geocities.institute/'
DULLAART = WP('Constant_Dullaart')
BITNIK = 'https://bitnik.org/'
ARCANGEL_CLOUDS = WP('Super_Mario_Clouds')
WIFI_BEDOUIN = 'https://the-next.org/works/1570/'
PACKET_GARDEN = 'https://arnolfini.org.uk/?p=25713'

# Infrastructure art
PAGLEN_MET = 'https://www.metmuseum.org/art/collection/search/725680'
PAGLEN_HYPER = 'https://hyperallergic.com/246790/the-sublimity-of-the-surveillance-state/'
ROTH_REDLINES = 'https://www.artangel.org.uk/red-lines/'
ROTH_HYPER = 'https://hyperallergic.com/460796/a-net-artist-on-why-the-cloud-is-a-bad-metaphor-for-the-internet/'
BURRINGTON_NYC = 'https://web.archive.org/web/20250228205200/http://seeingnetworks.in/nyc/'   # site offline in December 2026
BURRINGTON_BOOK = 'https://www.mhpbooks.com/books/networks-of-new-york/'
ARNALL_IMMATERIALS = 'https://nearfieldarchive.org/2011/02/wifi-light-painting'
ARNALL_PROJECT = 'https://www.elasticspace.com/2013/09/the-immaterials-project/'
ARNALL_MACHINE = 'https://www.elasticspace.com/2014/05/internet-machine/'
NEWSTWEEK = 'https://julianoliver.com/projects/newstweek/'
OLIVER_SITE = 'https://julianoliver.com/'
DEAD_DROPS = WP('USB_dead_drop')
DEAD_DROPS_SITE = 'https://deaddrops.com/'
PIRATEBOX = WP('PirateBox')
CITIZEN_EX = 'https://citizen-ex.com/'
BRIDLE = WP('James_Bridle')
CO2GLE = 'https://www.janavirgin.com/CO2/'
CARBOLYTICS = 'https://carbolytics.org/'
SOLAR_PROTOCOL = 'https://solarprotocol.net/'
PIRATE_CINEMA = 'https://thepiratecinema.com/'
GERRARD_FARM = WP('John_Gerrard_(artist)')
ANATOMY_AI = 'https://anatomyof.ai/'
CALC_EMPIRES = 'https://calculatingempires.net/'
IKEDA = WP('Ryoji_Ikeda')
NICOLAI = WP('Carsten_Nicolai')
ABU_HAMDAN = WP('Lawrence_Abu_Hamdan')
GONI = 'https://kyriakigoni.com/'
CIRIO = WP('Paolo_Cirio')
SZE = WP('Sarah_Sze')

# Glitch and compression
MENKMAN_MOMENTUM = 'https://networkcultures.org/blog/publication/no-04-the-glitch-momentum-rosa-menkman/'
MENKMAN_RES = 'https://beyondresolution.info/'
POOR_IMAGE = 'https://www.e-flux.com/journal/10/61362/in-defense-of-the-poor-image/'
TOO_MUCH = 'https://www.e-flux.com/journal/49/60004/too-much-world-is-the-internet-dead/'

# Conservation and rot
RECOLLECTION = DOI('10.7551/mitpress/7975.001.0001')
VARIABLE_MEDIA = 'https://variablemedia.net/'
CONIFER = 'https://conifer.rhizome.org/'
PEW_ROT = 'https://www.pewresearch.org/data-labs/2024/05/17/when-online-content-disappears/'
PERMA = 'https://harvardlawreview.org/forum/vol-127/perma-scoping-and-addressing-the-problem-of-link-and-reference-rot-in-legal-citations/'
COBWEB = 'https://www.newyorker.com/magazine/2015/01/26/cobweb'
FLASH_EOL = WP('Adobe_Flash')

# Recent institutions and magazines
ARTPORT = 'https://artport.whitney.org/'
KW_POETICS = 'https://www.kw-berlin.de/en/events/conference-poetics-of-encryption'
POETICS_ARTFORUM = 'https://www.artforum.com/columns/nadim-samman-poetics-of-encryption-550958/'
TM2026 = 'https://www.e-flux.com/announcements/6785371/39th-edition-by-the-mango-belt-tamarind-road'
ARS2025 = 'https://ars.electronica.art/mediaservice/?p=38826'
HEK_ZERO10 = 'https://www.rightclicksave.com/article/art-basel-zero-10-welcomes-converging-art-worlds'
HEK_WP = WP('House_of_Electronic_Arts')
SPIKE_85 = 'https://spikeartmagazine.com/articles/group-portrait-i-heart-meta-fright'
EFLUX_155 = 'https://www.e-flux.com/journal/155/675808/infrastructural-critique-between-reproduction-and-abolition'
WORLD_ON_WIRE = 'https://rhizome.org/editorial/2021/jan/28/now-live-world-on-a-wire-online-and-off/'
APRJA_MINOR = DOI('10.7146/aprja.v12i1.140431')

# Infrastructure facts
TG_FAQ = 'https://www2.telegeography.com/submarine-cable-faqs-frequently-asked-questions'
TG_MAP = 'https://www.submarinecablemap.com/'
TG_LICENSE = 'https://www2.telegeography.com/license-telegeography-map'
MAREA = WP('MAREA')
AAE1 = WP('AAE-1')
BALTIC_CUTS = WP('2024_Baltic_Sea_submarine_cable_disruptions')
IEA_AI = 'https://www.iea.org/reports/energy-and-ai'
IEA_2025 = 'https://www.iea.org/news/data-centre-electricity-use-surged-in-2025-even-with-tightening-bottlenecks-driving-a-scramble-for-solutions'
ALL_RED = WP('All_Red_Line')
