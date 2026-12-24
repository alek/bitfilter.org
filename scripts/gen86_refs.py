# References for article 7.01 (the New York underground and its scenes, 2024 to December 2026), run from gen86.py
# via exec(). Every URL was fetched on December 24, 2026 (scripts/demo86_linkcheck.py).
TITLE = 'The New York underground, 2024–2026: Dimes Square after the wake, the Mamdani mood, podcasts and little magazines, reading parties and sober raves, streetwear after Supreme, the new rooms and the closures, neighborhood by neighborhood'
SUBTITLE = 'A field guide to the city\'s scenes as they stand at the end of 2026, from lowbrow to highbrow: what the talk is about and who is talking, where people in their twenties actually go, what is opening and what is closing, which artifacts matter, which hype has already peaked, and who the scene leaves out; with a map of the places, the attention curves of the scene\'s artifacts, and links to bitfilter\'s earlier New York maps rather than a repeat of them'
DESC = 'Article 7.01 of bitfilter: a survey of the New York underground and its scenes 2024 to 2026. Dimes Square after Sovereign House and KiKi\'s, Matthew Gasda\'s Last Days of Downtown, Red Scare, the Adam Friedland Show, Throwing Fits, Perfectly Imperfect, Hell Gate, The Lot Radio, Montez Press Radio, The Drift, n+1, The Metropolitan Review, Heavy Traffic, Archway and Enigma Editions, reading parties, phone-free parties, run clubs, sober nightlife, themed club nights, the new queer underground, the indie sleaze revival, Club Kid, Pacha New York, Bronx bodega raves, Geese, Water From Your Eyes, Governors Ball, Supreme after EssilorLuxottica, Kith, Aimé Leon Dore, Noah, Eckhaus Latta, Elena Velez, Bode, skateboarding and the Brooklyn Banks, bookstores and the closing of Bluestockings, Barnes & Noble on Avenue A, Shorts Movie Theater, comedy rooms, Chinatown galleries and Lyles & King, the Mamdani administration and the arts, neighborhoods from the Lower East Side to Ridgewood, Sunset Park, Mott Haven and Harlem; Wikipedia attention curves.'

def WP(t): return 'https://en.wikipedia.org/wiki/' + t.replace(' ', '_')

# bitfilter
BF_AVANT = '/issues/4/articles/10/'; BF_BKLYN = '/issues/5/articles/10/'; BF_CREATIVE = '/issues/4/articles/06/'
BF_AIMAP = '/issues/4/articles/05/'; BF_ELECTRONIC = '/issues/4/articles/07/'; BF_POSTNET = '/issues/4/articles/04/'
BF_MINOR = '/issues/6/articles/04/'; BF_BOOKS = '/issues/6/articles/12/'; BF_HACKZINES = '/issues/5/articles/03/'
BF_CYBERZINES = '/issues/5/articles/04/'; BF_CRAWLERS = '/issues/6/articles/10/'; BF_COLLAGE = '/issues/5/articles/02/'

# Dimes Square and its afterlife
WP_DIMES = WP('Dimes Square'); CO_DIMES = 'https://commercialobserver.com/2025/10/dimes-square-restaurants-stores-hotels-2026/'
AIRMAIL_GASDA = 'https://airmail.news/arts-intel/events/the-last-days-of-downtown'; TDF_GASDA = 'https://www.tdf.org/shows/23180/the-last-days-of-downtown/'
BLAZE_DIMES = 'https://www.theblaze.com/frontier/dimes-square-didnt-die-it-grew-up'
LEDIVE_WV = 'https://www.readfeedme.com/p/feed-me-after-dark-606'; LEDIVE_W = 'https://www.wmagazine.com/culture/le-dive-wine-bar-dimes-square-jon-neidich'
WP_DRUNKEN = WP('The Drunken Canal'); INTERVIEW_CANAL = 'https://interviewmagazine.com/culture/the-drunken-canal-is-making-a-portable-version-of-downtown-new-york'
MAGCULTURE_BYLINE = 'https://magculture.com/blogs/journal/gutes-guterman-byline'

# Politics and the city
FADER_MAMDANI = 'https://www.thefader.com/2025/10/21/zohran-mamdani-nyc-art-communicty-music-nightlife'
NYC_GRANTS = 'https://www.nyc.gov/mayors-office/news/2026/10/mayor-mamdani-doubles-grants-for-new-york-city-artists-from--5-0'
NIGHTLIFE_REPORT = 'https://www.nyc.gov/assets/sbs/downloads/pdf/about/reports/nightlife-report-2026.pdf'
DP_PAZDAN = 'https://dailypioneer.com/lifestyle/nyc-appoints-rachael-pazdan-as-first-executive-director-of-music-under-mayor-mamdani'
NATION_MAMDANI = 'https://www.thenation.com/article/politics/democrats-election-mamdani-policy/'
AMNY_TABLE = 'https://www.amny.com/opinion/mamdani-build-longer-table-restaurants-nightlife/'
WP_MAMDANI = WP('Zohran Mamdani')
TO_6PM = 'https://www.timeout.com/newyork/news/is-new-york-becoming-a-6pm-city-why-everyone-is-going-out-earlier-042126'
YPULSE_HOME = 'https://www.ypulse.com/newsfeed/2026/07/30/gen-z-is-mostly-staying-home-on-the-weekends/'
YPULSE_CLUBS = 'https://www.ypulse.com/newsfeed/2025/04/08/as-fewer-young-people-are-interested-in-the-nightlife-scene-nightclubs-are-struggling-to-survive/'

# Talk: podcasts, newsletters, radio
WP_REDSCARE = WP('Red Scare (podcast)'); WP_KHACHIYAN = WP('Anna Khachiyan'); WP_NEKRASOVA = WP('Dasha Nekrasova')
CULTURED_FRIEDLAND = 'https://culturedmag.com/article/2026/04/23/culture-adam-friedland-show-podcast/'
WP_FRIEDLAND = WP('The Adam Friedland Show')
WP_FITS = WP('Throwing Fits'); DRAKES_FITS = 'https://us.drakes.com/blogs/news/throwing-fits-drakes-t-shirt-collaboration-interview'
PI_EVENTS = 'https://pi.fyi/p/pi-events-feature'; FADER_PI = 'https://www.thefader.com/2026/05/18/perfectly-imperfect-back-market-ugly-pretty-party-photos'
WP_HELLGATE = WP('Hell Gate NYC')
CJR_HELLGATE = 'https://www.cjr.org/analysis/hell-gate-new-york-election-party-ballots-cooperative.php'
BKMAG_LOT = 'https://www.bkmag.com/2025/12/16/the-lot-radio-founder-booking-interview/'; LOT_ABOUT = 'https://www.thelotradio.com/about'

WP_MONTEZ = WP('Montez Press Radio')
CSM_CATHOLIC = 'https://www.csmonitor.com/USA/Society/2024/0624/New-York-conservative-avant-garde-counterculture-religion'
WEEK_CATHOLIC = 'https://theweek.com/catholicism/1015893/the-debate-over-the-catholicism-trend'
NCR_PARISH = 'https://www.ncregister.com/commentaries/why-my-manhattan-parish-went-viral-this-easter'

# Words
WP_DRIFT = WP('The Drift (magazine)'); HARVARD_DRIFT = 'https://www.harvardmagazine.com/2023/08/university-people-the-drift'
DRIFT_EVENTS = 'https://www.thedriftmag.com/events'
METRO_ABOUT = 'https://metropolitanreview.com/about/'; BARKAN_NEO = 'https://rosselliotbarkan.com/p/the-neo-romantic-literary-life'
WP_HEAVY = WP('Heavy Traffic (magazine)'); WP_ARCHWAY = WP('Archway Editions'); NM_KANSPERLING = 'https://newmodels.substack.com/p/nm-greenroom-olivia-kan-sperling'
LITHUB_SMALL = 'https://lithub.com/100-notable-small-press-books-of-2026/'
TO_LIT = 'https://www.timeout.com/newyork/news/literary-events-and-pursuits-have-become-very-popular-in-nyc-whats-fueling-the-trend-042426'
TO_RETREAT = 'https://www.timeout.com/newyork/news/this-new-york-reading-retreat-is-rethinking-the-book-club-040326'
NBC_BOOKCLUB = 'https://www.nbcnews.com/pop-culture/pop-culture-news/book-clubs-social-scenes-gen-z-millennials-rcna200328'
FORTUNE_THIRD = 'https://fortune.com/2026/08/01/third-places-built-around-curiosity/'
BOOKRIOT_READING = 'https://bookriot.com/are-reading-parties-the-next-big-thing/'
OFFTECH = 'https://buttondown.com/nycofftech/archive/nyc-off-tech-october/'
HELLGATE_BLUE = 'https://hellgatenyc.com/what-is-happening-at-bluestockings/'; TO_BLUE = 'https://www.timeout.com/newyork/news/this-beloved-local-nyc-bookstore-is-closing-after-26-years-in-business-092425'
PW_BLUE = 'https://www.publishersweekly.com/pw/print/20250929/98670-bluestockings-workers-clash-with-owners-over-store-s-closing.html'
WP_BLUE = WP('Bluestockings (bookstore)')
BN_AVEA = 'https://secretnyc.co/barnes-and-noble-opening-east-village-largest-nyc-bookstore-over-a-decade/'
BN_PRESS = 'https://www.barnesandnobleinc.com/press-release/barnes-noble-returns-east-village-ny-new-store-avenue/'
WP_LITBAR = WP('The Lit. Bar'); WP_CAFECON = WP('Café con Libros'); WP_TOPOS = WP('Topos Bookstore Cafe')
AIAP_BOOKS = 'https://www.ai-ap.com/publications/article/36693/update-nyc-indie-booksellers.html'
MCNALLY_FEST = 'https://lunch.publishersmarketplace.com/2025/04/mcnally-jackson-will-host-biannual-book-festival/'

# Night
FADER_THEMED = 'https://thefader.com/2025/04/24/y2k-indie-sleaze-themed-club-nights-new-york'
FADER_QUEER = 'http://www.thefader.com/2026/12/15/new-york-city-queer-nightlife-rising-generation-qncc-nowadays-basement'
DAZED_SLEAZE = 'https://www.dazeddigital.com/music/article/58237/1/new-york-indie-sleaze-revival-dare-blaketheman1000-snow-strippers-lucy-hellp'

NME_DIMES = 'https://www.nme.com/?p=3443102'
NYLON_2026 = 'https://www.nylon.com/nylon-nights/nyc-nightlife-things-we-loved-2026'
NYLON_SURVEY = 'https://www.nylon.com/nylon-nightlife-survey-guide-to-going-out-2026'
WRAP_CLUBKID = 'https://www.thewrap.com/creative-content/movies/club-kid-review-jordan-firstman-cannes/'
NPR_FIRSTMAN = 'https://www.michiganpublic.org/2026-11-04/i-was-partying-too-much-jordan-firstman-knows-firsthand-about-being-a-club-kid'
WP_CLUBKIDS = WP('Club Kids')
TO_PACHA = 'https://www.timeout.com/newyork/news/see-inside-pacha-the-new-open-air-club-that-took-over-the-former-brooklyn-mirage-space-060426'
BBP_PACHA = 'https://www.brooklynpaper.com/locals-skeptical-pacha-promises-mirage/'
BILLBOARD_PACHA = 'https://www.billboard.com/pro/pacha-new-york-opening-aloki-batra-interview-mirage/'
TO_BODEGA = 'https://www.timeout.com/newyork/news/out-late-inside-a-secret-rave-that-happens-in-a-bronx-bodega-080624'
BXT_BODEGA = 'https://www.bxtimes.com/underground-bodega-raves-aim-to-ignite-bronx-nightlife-scene'
SECRET_SOLOMUN = 'https://secretnyc.co/solomun-nyc-concert-2026-fulton-fish-market/'
TO_RUNCLUB = 'https://www.timeout.com/newyork/news/this-brooklyn-based-run-club-turns-into-a-party-after-each-event-040725'
AOL_SOBER = 'https://www.aol.com/gen-z-ditching-booze-sober-205213626.html'

RA_CLUBS = 'https://ra.co/guides/clubs-in-newyorkcity'
TO_STRANGE = 'https://www.timeout.com/newyork/nightlife/strange-places-new-yorkers-are-partying-at-right-now'

# Sound
WP_GEESE = WP('Geese (band)'); RS_GEESE = 'https://www.rollingstone.com/music/music-features/geese-interview-nyc-rock-band-new-album-1235413964/'
WP_WINTER = WP('Cameron Winter'); WP_WFYE = WP('Water from Your Eyes'); WP_FROST = WP('Frost Children'); WP_MODEL = WP('Model/Actriz')
TO_MHOW = 'https://www.timeout.com/newyork/news/the-music-hall-of-williamsburg-will-likely-shut-down-at-the-end-of-2026-121925'
RS_GOVBALL = 'https://www.rollingstone.com/music/music-news/governors-ball-2026-lineup-1235494536/'
JAMBASE_ATG = 'https://www.jambase.com/article/all-things-go-nyc-2026-lineup'
FADER_SUMMERSTAGE = 'https://www.thefader.com/2026/04/28/nyc-summerstage-2026-lineup-tickets'
WP_NORTHSIDE = WP('Northside Festival')
BKFOLK = 'https://ma.to/event/brooklyn-folk-festival-06-nov-2026'
EDC_PR = 'https://www.bkmag.com/2025/12/04/public-records-new-venue-sunset-park/'
TO_SUNSET = 'https://www.timeout.com/newyork/news/a-major-new-music-venue-is-opening-in-sunset-park-121025'

# Clothes
MR_SUPREME = 'https://www.modernretail.co/operations/scarcity-and-growth-are-oppositional-how-streetwear-legend-supreme-lost-its-luster/'
WP_SUPREME = WP('Supreme (brand)')
COMPLEX_RANK = 'https://www.complex.com/style/a/mike-destefano/streetwear-power-ranking-2026-edition'
COMPLEX_ALD = 'https://www.complex.com/style/a/tracewilliamcowen/aime-leon-dore-ss26-collection'
WP_ALD = WP('Aimé Leon Dore'); WP_FIEG = WP('Ronnie Fieg')
HB_ECKHAUS = 'https://hypebeast.com/2025/9/eckhaus-latta-spring-summer-2026-collection-runway-nyfw-ss26'
WP_ECKHAUS = WP('Eckhaus Latta'); WP_VELEZ = WP('Elena Velez')
W_FALL26 = 'https://www.wmagazine.com/fashion/new-york-fashion-week-fall-2026-recap'
W_WATCH = 'https://www.wmagazine.com/fashion/new-york-fashion-week-fall-2026-designers-to-watch'
NYLON_TOP5 = 'https://www.nylon.com/fashion/top-5-shows-nyfw-fall-winter-2026'

HB_BODE = 'https://hypebeast.com/2025/6/bode-ss26-is-a-poetic-tribute-to-a-musical-legacy'
HB_PUBLICSCHOOL = 'https://hypebeast.com/2026/8/public-school-digital-cover'
IH_SMALLTALK = 'https://www.insidehook.com/style-commentary/small-talk-studio-founders-interview'
PARK_VINTAGE = 'https://parkmagazineny.com/?p=26708'
AMNY_EVVINTAGE = 'https://www.amny.com/business-finance/east-village-vintage-collective-shopping/'
QS_2025 = 'https://quartersnacks.com/2025/12/the-2025-quartersnacks-year-in-review-25-16/'
DT_BANKS = 'https://downtownny.com/news/brooklyn-banks-returns/'
PAPER_TOMPKINS = 'https://www.papermag.com/skateboarding-tompkins-square-park'
QS_CIVIC = 'https://quartersnacks.com/2022/08/civic-center-a-profile-of-the-l-e-s-skatepark-at-ten-years/'
HIGHSNOB_PARKS = 'https://highsnobiety.com/p/nyc-park-culture'

# Screens and stages
OCCUPY_SHORTS = 'https://occupycinema.com/microcinemas/shorts-movie-theater-brooklyn/'

WTF_STOP = 'https://wtfstop.substack.com/p/announcing-new-yorks-newest-pop-up'
TDF_STARR = 'https://www.tdf.org/on-stage/tdf-stages/the-bushwick-starr-a-new-theatre-grows-in-brooklyn/'

BKGUIDE_COMEDY = 'https://yourbrooklynguide.com/comedy-shows-in-brooklyn/'

# Art
ARTFORUM_LYLES = 'https://www.artforum.com/news/lyles-and-king-closes-in-new-yorks-chinatown-1234753925/'
FEIM_GEO = 'https://alexfeim.substack.com/p/nyc-gallery-geography-shifts-in-2025'
TWOCOATS_SEPT = 'https://twocoatsofpaint.substack.com/p/nyc-selected-gallery-guide-september-2026html'
ARTCOLL_CLOSURES = 'https://art-collecting.com/newyork_gallery_closures_moves.htm'
LOLA_ARTFORUM = 'https://www.artforum.com/columns/love-in-a-cold-climate-lola-kramer-artforum-diary-1234741454/'

# Neighborhoods
YAHOO_QUEENS = 'https://www.yahoo.com/news/articles/yorker-dubs-queens-manhattan-igniting-163210384.html'
QNS_DANCE = 'https://qns.com/2025/05/the-worlds-borough-dances-together-queens/'

HYPER_SBX = 'https://hyperallergic.com/what-will-become-of-the-south-bronx/'
ABC_MINTONS = 'https://abc7ny.com/amp/post/new-owners-determined-keep-legacy-alive-legendary-harlem-jazz-club-mintons-playhouse/15873923/'
ABC_ELIOT = 'https://abc7ny.com/post/harlem-legend-marjorie-elliot-keeps-decadeslong-sunday-jazz-tradition-alive-in-her-living-room/18649382/'
BWW_HARLEM = 'https://www.broadwayworld.com/article/HARLEM-JAZZ-SERIES-to-Feature-Eddie-Allen-Eli-Yamin-More-This-Summer-20260619'
BIGAPPLE_HARLEM = 'https://bigapplejazz.com/2025/11/14/real-harlem-jazz-scene-update/'

TO_QUEERBAR = 'https://www.timeout.com/newyork/news/one-of-brooklyns-most-beloved-queer-bars-is-shuttering-after-a-decade-in-east-williamsburg-with-a-big-closing-party-in-the-works-090426'
WBGO_ONEFLIGHT = 'https://www.wbgo.org/podcast/art-of-the-story/2026-07-20/one-flight-up-a-new-jazz-club-rises-in-lower-manhattan'

# Data
PAGEVIEWS = 'https://wikimedia.org/api/rest_v1/'; NOMINATIM = 'https://nominatim.org/release-docs/latest/api/Search/'
NTA = 'https://www.nyc.gov/content/planning/pages/resources/datasets/neighborhood-tabulation'

# Official sites (fetched December 24, 2026)
NPLUSONE = 'https://www.nplusonemag.com/'; TINYCUP = 'https://www.thetinycupboard.com/'; BCC = 'https://www.brooklyncc.com/'
FLOPHOUSE = 'https://www.flophousecomedy.com/'; STARR = 'https://thebushwickstarr.org/'; MPR = 'https://radio.montezpress.com/'
HEAVY = 'https://heavytrafficmagazine.com/'; ARCHWAY = 'https://archwayeditions.us/about/'; PACHA = 'https://www.pachanewyork.com/'
READRHYTHM = 'https://www.readingrhythms.co/'; MAST = 'https://www.mastbooks.com/'; BOOKCLUBBAR = 'https://www.bookclubbar.com/'
YUANDME = 'https://www.yuandmebooks.com/'; LITBAR = 'https://www.thelitbar.com/'; CAFECON = 'https://www.cafeconlibrosbk.com/'
TOPOS = 'https://www.toposbookstore.com/'; MAGENTA = 'https://www.magentaplains.com/'; WALLWORKS = 'https://wallworksny.com/'
MINTONS = 'https://www.mintonsharlem.com/'
