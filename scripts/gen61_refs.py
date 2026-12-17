# References for article 5.01, run from gen61.py via exec(). arXiv IDs checked against the arXiv API,
# DOIs against Crossref and web addresses for a live page (December 15, 2026).
TITLE = 'Obfuscation, steganography and adversarial resistance to AI: anti-learnability, crawler tarpits, agent honeypots, copyright traps and the art of illegibility'
SUBTITLE = 'How individuals, artists and site owners push back against machine learning and the agentic web: obfuscation theory, provably secure and language-model steganography, text and image watermarks and their limits, unlearnable data, Glaze, Nightshade and face cloaks and the arguments against them, adversarial clothing and microphone jamming, robots.txt and its failures, proof-of-work gates, tarpits and labyrinths, honeypots and distraction traps for AI agents, canaries and dataset inference, and the artistic practice of refusing to be read'
DESC = 'Article 5.01 of bitfilter: adversarial resistance to AI at survey level. Brunton and Nissenbaum, TrackMeNot, AdNauseam, CV Dazzle, Simmons, Cachin, Hopper, Meteor, minimum-entropy coupling, secret collusion, Kirchenbauer watermarks, SynthID, watermarks in the sand, unlearnable examples, Fawkes, LowKey, Glaze, Nightshade, Radiya-Dixit, Hönig, poisoning with 250 documents, adversarial patches and T-shirts, wearable jamming, geo-indistinguishability, BIPA, the AI Act, Wikimedia crawler load, robots.txt compliance, Anubis, Nepenthes, Iocaine, AI Labyrinth, pay per crawl, Web Bot Auth, LLM agent honeypots, Mantis, pop-up distraction, CaMeL, copyright traps, the Secret Sharer exposure metric, dataset inference, Harvey, Blas, Buolamwini, Crawford and Joler, Onuoha, Brain and Lavigne.'
# Lineage
OBFUSC = '10.7551/mitpress/9780262029735.001.0001'; VERNAC = '10.5210/fm.v16i5.3493'; SCOTT = '10.12987/9780300153620'
GLISSANT = '10.3998/mpub.10257'; TMN = 'https://www.trackmenot.io/'; ADN = 'https://adnauseam.io/'; ADN_PAPER = 'https://ceur-ws.org/Vol-1873/IWPE17_paper_23.pdf'
CVD = 'https://adam.harvey.studio/cvdazzle'; HARVEY = 'https://adam.harvey.studio/'; EXPOSING = 'https://exposing.ai/'
BLAS = 'https://zachblas.info/works/facial-weaponization-suite/'; CAE = 'http://critical-art.net/'; YESMEN = 'https://theyesmen.org/'
MERCHANT = 'https://www.bloodinthemachine.com/'; MENKMAN = 'https://rosa-menkman.blogspot.com/'
# Steganography and watermarks
SIMMONS = '10.1007/978-1-4684-4730-9_5'; CACHIN = '10.1007/3-540-49380-8_21'; HOPPER = '10.1007/3-540-45708-9_6'
FRIDRICH = '10.1109/TIFS.2012.2190402'; METEOR = '10.1145/3460120.3484550'; MEC = '2210.14889'; COLLUSION = '2402.07510'
HIDDENREASON = '2310.18512'; TELEX = 'https://www.usenix.org/legacy/event/sec11/tech/full_papers/Wustrow.pdf'
SNOWFLAKE = 'https://snowflake.torproject.org/'; REFRACTION = 'https://refraction.network/'
KIRCH = '2301.10226'; SYNTHID = '10.1038/s41586-024-08025-4'; SYNTHID_PAGE = 'https://deepmind.google/models/synthid/'
SAND = '2311.04378'; SADASIVAN = '2303.11156'; WAVES = '2401.08573'; SABERI = '2310.00076'
# Anti-learnability and poisoning
UNLEARN = '2101.04898'; FAWKES = '2002.08327'; LOWKEY = '2101.07922'; GLAZE = '2302.04222'; NIGHTSHADE = '2310.13828'
GLAZE_PAGE = 'https://glaze.cs.uchicago.edu/'; NS_PAGE = 'https://nightshade.cs.uchicago.edu/'
HONIG = '2406.12027'; RADIYA = '2106.14851'; WEBPOISON = '2302.10149'; SOULY = '2510.07192'; COLLAPSE = '10.1038/s41586-024-07566-y'
# Anti-surveillance
THYS = '1904.08653'; TSHIRT = '1910.11099'; CLOAK = '1910.14667'; ADVMAKEUP = '2105.03162'; AUDIOADV = '1801.01944'
JAMMING = '10.1145/3313831.3376304'; GEOIND = '10.1145/2508859.2516735'
BIPA = 'https://www.ilga.gov/Legislation/ILCS/Articles?ActID=3004&ChapterID=57'; AIACT5 = 'https://artificialintelligenceact.eu/article/5/'
CLEARVIEW_NL = 'https://www.autoriteitpersoonsgegevens.nl/en/current/dutch-dpa-imposes-a-fine-on-clearview-because-of-illegal-data-collection-for-facial-recognition'
GDPR21 = 'https://gdpr-info.eu/art-21-gdpr/'
# The scraping and agentic web
WIKIMEDIA = 'https://diff.wikimedia.org/2025/04/01/how-crawlers-impact-the-operations-of-the-wikimedia-projects/'
RTD = 'https://about.readthedocs.com/blog/2024/07/ai-crawlers-abuse/'; SOURCEHUT = 'https://drewdevault.com/blog/Stop-externalizing-your-costs-on-me/'
LWN = 'https://lwn.net/Articles/1008897/'; RFC9309 = 'https://www.rfc-editor.org/rfc/rfc9309.html'
CONSENT = '2407.14933'; KIMROBOTS = '2505.21733'; SOMESITE = '2411.15091'
AIPREF = 'https://datatracker.ietf.org/wg/aipref/about/'; TDMREP = 'https://www.w3.org/community/tdmrep/'
WEBBOTAUTH = 'https://datatracker.ietf.org/doc/draft-meunier-web-bot-auth-architecture/'; PAYPERCRAWL = 'https://blog.cloudflare.com/introducing-pay-per-crawl/'
ANUBIS = 'https://github.com/TecharoHQ/anubis'; NEPENTHES = 'https://zadzmo.org/code/nepenthes/'; IOCAINE = 'https://iocaine.madhouse-project.org/'
LABYRINTH = 'https://blog.cloudflare.com/ai-labyrinth/'
HONEYPOT = '2410.13919'; MANTIS = '2410.20911'; POPUPS = '2411.02391'; DISTRACT = '2408.02544'; AGENTDOJO = '2406.13352'
WASP = '2504.18575'; GRESHAKE = '2302.12173'; CAMEL = '2503.18813'; SPOTLIGHT = '2403.14720'
SEARLES = '2307.12108'; RECAPTCHA = '2409.08831'
# Adversarial machine learning and auditing
SZEGEDY = '1312.6199'; GOODFELLOW = '1412.6572'; TSIPRAS = '1805.12152'; ILYAS = '1905.02175'; TRIGGERS = '1908.07125'
GCG = '2307.15043'; TRAMER = '1609.02943'; STEALLM = '2403.06634'; SHOKRI = '1610.05820'; DATASETINF = '2104.10706'
LLMDI = '2406.06443'; TRAPS = '2402.09363'; SHARER = '1802.08232'
# Art
GENDERSHADES = 'https://proceedings.mlr.press/v81/buolamwini18a.html'; AJL = 'https://www.ajl.org/'
ANATOMY = 'https://anatomyof.ai/'; EMPIRES = 'https://calculatingempires.net/'; ONUOHA = 'https://www.mimionuoha.com/'
SYNTHMSG = 'https://tegabrain.com/Synthetic-Messenger'; SCRAPISM = 'https://scrapism.lav.io/'
WGA = 'https://www.wga.org/contracts/know-your-rights/artificial-intelligence'; C2PA = 'https://c2pa.org/'; TOR = 'https://www.torproject.org/'
# Earlier bitfilter articles
BF_DIGART = '/issues/1/articles/03/'; BF_NETART = '/issues/2/articles/04/'; BF_PHRACK = '/issues/2/articles/09/'
BF_KVSEC = '/issues/3/articles/02/'; BF_LIMITS = '/issues/3/articles/07/'; BF_EPI = '/issues/4/articles/02/'
BF_POSTNET = '/issues/4/articles/04/'; BF_MARKETS = '/issues/4/articles/08/'; BF_PUZZLES = '/issues/4/articles/12/'
BF_MCP = '/issues/2/articles/07/'
