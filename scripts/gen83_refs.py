# References for article 6.10 (site operators against AI crawlers and agents), run from gen83.py via exec().
# arXiv identifiers were checked against the arXiv API (scripts/demo83_abs.py), DOIs against Crossref
# (scripts/demo83_crossref.py), and every URL was fetched on December 21, 2026 (scripts/demo83_linkcheck.py).
TITLE = 'Site operators against AI crawlers and agents: tarpits, labyrinths, proof of work, poisoning, deception and in-band signals, and what the measurements show'
SUBTITLE = 'How websites slow, misdirect, identify and charge the machines that read them: crawler traffic and its costs, robots.txt and its successors, the tarpit lineage from teergrube and LaBrea to Nepenthes and AI Labyrinth, proof of work and CAPTCHAs against agents, fingerprinting, poisoning as a deterrent and how training pipelines filter it, text that steers agents, reasoning slowdown and deception against attacking agents, including the agents that stopped to play chess, and the law and ethics of fighting back'
DESC = 'Article 6.10 of bitfilter: a survey of what website operators do against AI crawlers and autonomous agents, and the research on how agents are misdirected, distracted and resource-drained by the content they read. AI crawler traffic data (Cloudflare Radar, Wikimedia, Read the Docs, SourceHut, LWN), robots.txt (RFC 9309), Consent in Crisis, IETF AI preferences, Content Signals, Web Bot Auth, pay per crawl and HTTP 402; tarpits from teergrube, LaBrea and Endlessh to Nepenthes, Iocaine, Quixotic, Poison Fountain and Cloudflare AI Labyrinth; zip bombs; Anubis proof of work and its critiques; CAPTCHAs against multimodal agents; JA4 TLS fingerprinting, residential proxies, web agent fingerprinting; data poisoning (Carlini, Souly et al. 250 documents, Nightshade, Glaze, LightShed), training-data quality filters, Markov babble detection; indirect prompt injection in the wild, pop-up and distraction attacks on web agents, OverThink and reasoning slowdown, infinite agentic loops; honeypots and deception against LLM attack agents, Mantis, context bombs, Tracebit game decoys and the chess experiment; law (CFAA, Van Buren, hiQ, EU text-and-data-mining opt-out, Kneschke v. LAION) and ethics.'

def AX(i): return f'https://arxiv.org/abs/{i}'
def DOI(d): return f'https://doi.org/{d}'
def WP(t): return 'https://en.wikipedia.org/wiki/' + t.replace(' ', '_')

# bitfilter
BF_OBFUSC = '/issues/5/articles/01/'; BF_ZINES = '/issues/5/articles/03/'; BF_SRE = '/issues/5/articles/05/'
BF_HN = '/issues/6/articles/05/'; BF_MCP = '/issues/2/articles/07/'; BF_KVSEC = '/issues/3/articles/02/'
BF_PHRACK = '/issues/2/articles/09/'; BF_AGENTECON = '/issues/1/articles/11/'; BF_CLAUDECODE = '/issues/1/articles/02/'
BF_SMALL = '/issues/6/articles/02/'; BF_NORMALIZE = '/issues/3/articles/05/'; BF_FORMAL = '/issues/6/articles/03/'
BF_NEURIPS = '/issues/6/articles/07/'; BF_SEARCH = '/issues/5/articles/11/'

# Traffic and costs
CF_YIR2026 = 'https://blog.cloudflare.com/radar-2026-year-in-review/'
CF_AGENTIC = 'https://blog.cloudflare.com/agentic-internet-bot-report/'
CF_CRAWLCLICK = 'https://blog.cloudflare.com/crawlers-click-ai-bots-training/'
CF_PERPLEXITY = 'https://blog.cloudflare.com/perplexity-is-using-stealth-undeclared-crawlers-to-evade-website-no-crawl-directives/'
TECHREVIEW = 'https://www.technologyreview.com/2026/12/16/1153039/bots-have-taken-over-the-internet-the-data-confirms-it/'
WIKIMEDIA = 'https://diff.wikimedia.org/2025/04/01/how-crawlers-impact-the-operations-of-the-wikimedia-projects/'
RTD = 'https://about.readthedocs.com/blog/2024/07/ai-crawlers-abuse/'
SOURCEHUT = 'https://drewdevault.com/blog/Stop-externalizing-your-costs-on-me/'
LWN_2025 = 'https://lwn.net/Articles/1008897/'; LWN_2026 = 'https://lwn.net/Articles/1080822/'
LWN_ANUBIS_COMMENT = 'https://lwn.net/Articles/1082360/'
TECHCRUNCH_FOSS = 'https://techcrunch.com/2025/03/27/open-source-devs-are-fighting-ai-crawlers-with-cleverness-and-vengeance/'
LOGRIP = '2508.03130'; DHONDT_NEW = '2612.05157'; DHONDT_REFETCH = '2612.02670'; FETCHREAD = '2611.30546'
KIMROBOTS = '2505.21733'; CONSENT = '2407.14933'; BOUCHAUD = '2510.09031'; MISINFO = '2510.10315'; STARTUPS = '2611.36714'
AIO_OPTOUT = '2611.37645'; SOMESITE = '2411.15091'

# Saying no: protocols, preferences, payment
RFC9309 = 'https://www.rfc-editor.org/rfc/rfc9309.html'
AIPREF = 'https://datatracker.ietf.org/doc/draft-ietf-aipref-vocab/'
CF_SIGNALS = 'https://blog.cloudflare.com/content-signals-policy/'
AITXT = '2505.07834'; TERMSTXT = '2609.11152'; LIABILITIES = '2503.06035'; LMTREE = '2604.01416'; RECUSE = '2606.06460'
WBA_DRAFT = 'https://datatracker.ietf.org/doc/draft-ietf-webbotauth-httpsig-protocol/'
RFC9421 = 'https://www.rfc-editor.org/rfc/rfc9421.html'
CF_WBA = 'https://blog.cloudflare.com/web-bot-auth/'; CF_SIGNED = 'https://blog.cloudflare.com/signed-agents/'
CF_PAYPERCRAWL = 'https://blog.cloudflare.com/introducing-pay-per-crawl/'
RFC9576 = 'https://www.rfc-editor.org/rfc/rfc9576.html'
TRANCO = 'https://tranco-list.eu/list/LGNZ4'

# Lineage
JARGON_TEERGRUBE = 'http://www.catb.org/jargon/html/T/teergrube.html'
ENDLESSH = 'https://nullprogram.com/blog/2019/03/22/'
SUGARPLUM = 'https://manpages.debian.org/bookworm/sugarplum/poison.1'
HONEYPOTPROJ = 'https://www.projecthoneypot.org/'
STOLL = '10.1145/42411.42412'
MERCATOR = '10.1023/A:1019213109274'; IRLBOT = '10.1145/1367497.1367556'
NEARDUP = '10.1145/1242572.1242592'; SIMHASH = '10.1145/509907.509965'; BRODER = '10.1109/SEQUEN.1997.666900'
CLOAK = '10.1109/SP.2016.50'
DWORKNAOR = '10.1007/3-540-48071-4_10'; HASHCASH = 'http://www.hashcash.org/papers/hashcash.pdf'
LAURIE = 'https://www.cl.cam.ac.uk/~rnc1/proofwork.pdf'
VONAHN = '10.1007/3-540-39200-9_18'; RECAPTCHA = '10.1126/science.1160379'

# Tarpits and labyrinths
NEPENTHES = 'https://zadzmo.org/code/nepenthes/'
IOCAINE_DOCS = 'https://docs.rs/crate/iocaine/latest'
ARS_TARPIT = 'https://arstechnica.com/tech-policy/2025/01/ai-haters-build-tarpits-to-trap-and-trick-ai-scrapers-that-ignore-robots-txt/'
CF_LABYRINTH = 'https://blog.cloudflare.com/ai-labyrinth/'
DIALLO1 = 'https://idiallo.com/blog/zipbomb-protection'; DIALLO2 = 'https://idiallo.com/blog/zip-bombs-are-not-as-effective-as-they-used-to-be'
REG_POISON = 'https://www.theregister.com/2026/01/11/industry_insiders_seek_to_poison/'
ANTIAI = '2611.33254'

# Gates
ANUBIS = 'https://github.com/TecharoHQ/anubis'
REG_ANUBIS = 'https://www.theregister.com/2025/07/09/anubis_fighting_the_llm_hordes/'
SEARLES = '2307.12108'; PLESNER = '2409.08831'; CAPTCHAWORLD = '2505.24878'; NEXTGEN_CAPTCHA = '2602.09012'
CAPTCHA_LEARN = '2609.02393'; HLL = '2606.02449'; ACAPTCHA = '2603.07116'; PROOF_AGENT = '2610.35288'

# Fingerprinting and identification
JA4 = 'https://github.com/FoxIO-LLC/ja4'; CF_JA4 = 'https://blog.cloudflare.com/ja4-signals/'
TLSBOTS = '2602.09606'; BROWSERFP = '10.1145/3386040'; BOTDETECTORS = '10.1007/978-3-030-29962-0_28'
RESIDENT_EVIL = '10.1109/SP.2019.00011'; SHYGUYS = '2603.28546'
AGENTFP_FR = '2606.30119'; AGENTFP_KR = '2606.20910'; CAPTA = '2611.32686'; SHIBBOLETH = '2611.12386'
REPRESENTATIVE = '10.1145/3366423.3380104'

# Poisoning and filtering
CARLINI = '2302.10149'; SOULY = '2510.07192'; ANTHROPIC_POISON = 'https://www.anthropic.com/research/small-samples-poison'
PERSISTENT = '2410.13722'; NIGHTSHADE = '2310.13828'; GLAZE = '2302.04222'; MIMICRY = '2406.12027'
LIGHTSHED = 'https://www.usenix.org/conference/usenixsecurity25/presentation/foerster'
COLLAPSE = '10.1038/s41586-024-07566-y'; CURSE = '2305.17493'; TRAPS = '2402.09363'
GOPHER = '2112.11446'; CCNET = '1911.00359'; REFINEDWEB = '2306.01116'; FINEWEB = '2406.17557'; DCLM = '2406.11794'

# Steering agents
GRESHAKE = '2302.12173'; GOOGLE_IPI = 'https://blog.google/security/prompt-injections-web/'
UNIT42 = 'https://unit42.paloaltonetworks.com/ai-agent-prompt-injection/'; IPI_WILD = '2604.27202'
MANUSCRIPTS = '2507.06185'; POPUPS = '2411.02391'; DISTRACT = '2408.02544'; EIA = '2409.11295'
AGENTDOJO = '2406.13352'; WASP = '2504.18575'; TRAP = '2512.23128'; AGENTBAIT = '2601.07263'; HARNESS = '2611.11971'
SCAMWORLD = '2611.04879'; BROWSINGDANGERS = '2505.13076'; CAMEL = '2503.18813'; SPOTLIGHT = '2403.14720'
UCM = '2607.05277'; COMPILE = '2611.06039'; WAINJECT = '2510.01354'; BROWSESAFE = '2511.20597'

# Wasting compute and deception
SPONGE = '2006.03463'; OVERTHINK = '2502.02542'; EXCESSIVE = '2506.14374'; ENGORGIO = '2412.19394'
DEADLOCK = '2510.15965'; OTORA = '2605.08876'; RECURGUARD = '2606.07968'; MALFUNCTION = '2407.20859'
IALOOPS = '2607.01641'; JAMMING = '2406.05870'; LATENCY_SURVEY = '2609.36732'
LLMHONEYPOT = '2410.13919'; MANTIS = '2410.20911'; SOK_HONEY = '2510.25939'; GINGERBREAD = '2611.07611'
DER = '2611.34770'; ROUXII = '2609.26555'; PENTEST_HONEY = '2609.08093'
TRACEBIT_GAMES = 'https://agentic.tracebit.com/agents-play-games/'
TRACEBIT_GAMES_POST = 'https://tracebit.com/blog/agents-play-games'
TRACEBIT_CTX = 'https://agentic.tracebit.com/context-bombs/'
SCHNEIER_CTX = 'https://www.schneier.com/blog/archives/2026/08/prompt-injections-for-defense.html'

# Law and policy
VANBUREN = 'https://www.supremecourt.gov/opinions/20pdf/19-783_k53l.pdf'
HIQ = WP('HiQ Labs v. LinkedIn')
DSM = WP('Directive on Copyright in the Digital Single Market')
GPAI_CODE = 'https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai'
IA_WAYBACK = 'https://blog.archive.org/2026/09/15/an-update-on-wayback-machine-access/'
KNESCHKE = 'https://legalblogs.wolterskluwer.com/copyright-blog/kneschke-vs-laion-landmark-ruling-on-tdm-exceptions-for-ai-training-data-part-1/'
