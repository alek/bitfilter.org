# References for article 6.11 (the state of cybersecurity at the end of 2026), run from gen84.py via exec().
# arXiv identifiers were checked against the arXiv API (scripts/demo84_abs.py), DOIs against Crossref
# (scripts/demo84_crossref.py), and every URL was fetched on December 22, 2026 (scripts/demo84_linkcheck.py).
TITLE = 'The state of cybersecurity at the end of 2026: exploitation at the edge, memory safety, extortion economics, identity, supply chains, state actors, spyware, AI on both sides, post-quantum migration and what to expect in 2027'
SUBTITLE = 'A year-end report on the field, grounded in the year\'s measurements and research: what CISA\'s exploited-vulnerability catalog, the breach and incident reports and the peer-reviewed literature say about how intrusions now begin, what is getting better (memory safety, payment refusal, phishing-resistant sign-in), what is getting worse (edge appliances, token theft, package worms, crypto theft), what machine-found bugs and attacking agents changed, and which forecasts for 2027 the evidence supports'
DESC = 'Article 6.11 of bitfilter: a state-of-the-field report on cybersecurity at the end of 2026, with forecasts for 2027. CISA KEV analysis (vendor concentration, weakness classes, edge appliances, time from CVE publication to listing), EPSS, BOD 26-04, the CVE and NVD crisis, GCVE and EUVD; Verizon DBIR 2026, Mandiant M-Trends 2026, ENISA Threat Landscape, NCSC Annual Review 2026, Microsoft Digital Defense Report 2026; Google 2025 zero-day review; memory safety (Rust in Android and Linux, Apple Memory Integrity Enforcement, MTE, TikTag, CHERI); ransomware economics (Chainalysis, Coveware, LockBit leak), North Korean crypto theft and IT workers; identity (Salesloft Drift OAuth tokens, vishing, device-code phishing, ClickFix, passkeys); supply chain (Shai-Hulud, npm malware detection, Sigstore, SBOMs); Volt Typhoon, Salt Typhoon, the Polish grid attack; Paragon spyware; AI (AIxCC, CyberGym, Big Sleep, XBOW, Project Glasswing, GTG-1002, agentic offensive frameworks, SOC agents, prompt injection of coding agents, curl\'s bug bounty); post-quantum TLS measurements; the Cyber Resilience Act, NIS2, SEC disclosure; workforce; open problems and a defender\'s priority table.'

def AX(i): return f'https://arxiv.org/abs/{i}'
def DOI(d): return f'https://doi.org/{d}'

# bitfilter
BF_HN = '/issues/6/articles/05/'; BF_TARPIT = '/issues/6/articles/10/'; BF_AGENTS = '/issues/6/articles/09/'
BF_PHRACK = '/issues/2/articles/09/'; BF_OBFUSC = '/issues/5/articles/01/'; BF_ZINES = '/issues/5/articles/03/'
BF_RUST = '/issues/3/articles/01/'; BF_FORMAL = '/issues/6/articles/03/'; BF_MCP = '/issues/2/articles/07/'
BF_KVSEC = '/issues/3/articles/02/'; BF_SRE = '/issues/5/articles/05/'; BF_CONTAINERS = '/issues/2/articles/10/'
BF_SEL4 = '/issues/2/articles/16/'

# Year reports
DBIR = 'https://www.verizon.com/business/resources/reports/dbir/'
DBIR_NEWS = 'https://www.verizon.com/about/news/breach-industry-wide-dbir-finds'
MTRENDS = 'https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026'
MTRENDS_HNS = 'https://www.helpnetsecurity.com/2026/03/24/mandiant-m-trends-2026/'
ENISA_ETL = 'https://www.enisa.europa.eu/news/etl-2025-eu-consistently-targeted-by-diverse-yet-convergent-threat-groups'
NCSC_AR = 'https://www.ncsc.gov.uk/collection/annual-review-2026/understanding-threat/incident-management'
NCSC_AR25 = 'https://www.ncsc.gov.uk/news/uk-experiencing-four-nationally-significant-cyber-attacks-weekly'
MDDR = 'https://www.microsoft.com/en-us/security/blog/2026/10/01/insights-from-the-2026-microsoft-digital-defense-report/'
GTIG_0DAY = 'https://cloud.google.com/blog/topics/threat-intelligence/2025-zero-day-review/'
TTE_2023 = 'https://cloud.google.com/blog/topics/threat-intelligence/time-to-exploit-trends-2023'

# Vulnerabilities
KEV = 'https://www.cisa.gov/known-exploited-vulnerabilities-catalog'
BOD2604 = 'https://labs.cloudsecurityalliance.org/research/csa-research-note-cisa-bod-26-04-risk-based-vulnerability-re/'
BOD2604_TENABLE = 'https://www.tenable.com/blog/cisa-bod-26-04-FAQ-vulnerability-remediation-impact'
CSA_NVD = 'https://labs.cloudsecurityalliance.org/research/csa-whitepaper-nvd-infrastructure-crisis-ai-vulnerability-di/'
CVE_CONTRACT = 'https://therecord.media/cisa-extends-cve-program-contract-with-mitre'
CERTEU_CVE = 'https://www.cert.europa.eu/blog/cve-the-end-is-not-near'
EPSS = 'https://www.first.org/epss/'
EPSS_PAPER = AX('1908.04856')
TIES = AX('2611.24983')
TIMELINES = AX('2611.22479')
GCVE = AX('2606.00856')
STREETLIGHT = AX('2612.22662')
OT_KEV = AX('2510.06951')
CRA_COORD = AX('2412.06261')
FANG = AX('2404.08144')

# Memory safety
ANDROID_RUST = 'https://security.googleblog.com/2025/11/rust-in-android-move-fast-fix-things.html'
LWN_RUST = 'https://lwn.net/Articles/1049831/'
APPLE_MIE = 'https://security.apple.com/blog/memory-integrity-enforcement/'
TIKTAG = AX('2406.08719')
NANOTAG = AX('2509.22027')
PICASSO = AX('2602.09131')
CHERI_DEF = AX('2504.17904')
CHERI_USE = AX('2506.23682')
SMARTPTR = AX('2612.34246')
PHP_RUST = AX('2611.32477')
THESEUS = AX('2607.28835')
DB_MTE = AX('2610.11525')

# Crime
CHAINALYSIS = 'https://www.theregister.com/2026/02/27/ransomware_chainalysis/'
COVEWARE_Q3_25 = 'https://www.securityweek.com/ransomware-payments-dropped-in-q3-2025-analysis/'
COVEWARE_Q3_26 = 'https://www.veeam.com/blog/cyber-extortion-payment-trends-q3-2026.html'
RECEIPTS = AX('2408.15420')
LOCKBIT = AX('2511.06429')
MONETIZE = AX('2505.11449')
BINANCE = 'https://www.bleepingcomputer.com/news/security/fbi-links-63-billion-binance-crypto-heist-to-north-korean-hackers/'
ITWORKERS = 'https://thehackernews.com/2026/10/us-shuts-down-over-40-laptop-farms.html'
KITTENS = AX('2609.07486')
CLOUDCAT = AX('2607.18815')

# Identity
DRIFT = 'https://cloud.google.com/blog/topics/threat-intelligence/data-theft-salesforce-instances-via-salesloft-drift'
DEVICECODE = 'https://www.darkreading.com/cybersecurity-analytics/device-code-phishing-vishing-doubles'
CLICKFIX = 'https://www.bleepingcomputer.com/news/security/clickfix-has-never-been-bigger-and-ai-tools-are-its-most-convincing-lure-yet/'
PASSKEY_CENSUS = AX('2602.15135')
FIDO_ATTACKS = AX('2604.20826')
SYNCED = AX('2501.07380')

# Supply chain
SHAIHULUD = 'https://unit42.paloaltonetworks.com/npm-supply-chain-attack/'
NPM_DETECT = AX('2603.27549')
NPM_DATA = AX('2612.00737')
SIGSTORE = AX('2503.00271')
SIGSTORE2 = AX('2603.17133')
SBOM = AX('2607.22140')
GH_INJECT = AX('2611.28763')
DELEGATION = AX('2612.26127')
ALLOWRULE = AX('2610.22987')
OVEREAGER = AX('2605.18583')

# States, infrastructure, spyware
CERTPL = 'https://cert.pl/en/posts/2026/01/incident-report-energy-sector-2025/'
VOLT_ADV = 'https://www.cisa.gov/news-events/cybersecurity-advisories/aa24-038a'
SALT_FBI = 'https://cyberscoop.com/fbi-salt-typhoon-ongoing-threat-cybertalks-2026/'
VOLT_CSO = 'https://www.csoonline.com/article/4242439/a-deep-dive-into-chinas-volt-typhoon-suggests-it-is-preparing-for-an-assault-on-infrastructure.html'
PARAGON_2025 = 'https://citizenlab.ca/2025/03/a-first-look-at-paragons-proliferating-spyware-operations/'
PARAGON_TH = 'https://therecord.media/researchers-find-novel-paragon-spyware-persistent-snooping-thailand'

# AI
AIXCC = 'https://www.darpa.mil/news/2025/aixcc-results'
AIXCC_SOK = AX('2602.07666')
OSSCRS = AX('2603.08566')
CYBERGYM = AX('2506.02548')
CYBERGYM_REL = AX('2611.25790')
CYBERGYM_E2E = AX('2606.04460')
TOKENS = AX('2610.11602')
HARNESS = AX('2610.28802')
HYENAS = AX('2612.04546')
STEEL = AX('2612.05531')
LOCAL_VR = AX('2611.06257')
DEEPBINARY = AX('2611.33486')
STEALTH = AX('2607.26314')
BIGSLEEP = 'https://thehackernews.com/2025/07/google-ai-big-sleep-stops-exploitation.html'
XBOW = 'https://xbow.com/blog/top-1-how-xbow-did-it/'
GLASSWING = 'https://www.anthropic.com/glasswing'
GLASSWING_UPD = 'https://www.anthropic.com/research/glasswing-initial-update'
GTG1002 = 'https://assets.anthropic.com/m/ec212e6566a0d47/original/Disrupting-the-first-reported-AI-orchestrated-cyber-espionage-campaign.pdf'
GTG_DOUBT = 'https://www.bleepingcomputer.com/news/security/anthropic-claims-of-claude-ai-automated-cyberattacks-met-with-doubt/'
AOF = 'https://federalnewsnetwork.com/cybersecurity/2026/12/cisa-responding-to-numerous-ai-driven-cyber-incidents/'
CURL = 'https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/'
ALERTBENCH = AX('2610.10608')
SOC_INTERVIEWS = AX('2608.17154')
LOGINJECT = AX('2605.24421')
BH2026 = 'https://www.offsec.com/blog/10-lessons-from-black-hat-and-def-con-2026/'

# Post-quantum
PQ_GAP = AX('2607.29005')
PQ_DUBEY = AX('2606.16473')
PQ_EMAIL = AX('2610.36145')
PQ_UK = AX('2608.02147')
HNFL = AX('2612.11354')
CF_YIR2025 = 'https://blog.cloudflare.com/radar-2025-year-in-review/'
CHROME_MTC = 'https://blog.google/security/cultivating-a-robust-and-efficient-quantum-safe-https/'
NIST_8547 = 'https://csrc.nist.gov/pubs/ir/8547/final'

# Regulation and people
CRA_SRP = 'https://www.enisa.europa.eu/news/the-cra-single-reporting-platform-is-launched'
CRA_REPORTING = 'https://digital-strategy.ec.europa.eu/en/policies/cra-reporting'
SEC_PETITION = 'https://www.sec.gov/comments/4-856/4-856.htm'
ISC2 = 'https://www.isc2.org/Insights/2025/12/ISC2-Publishes-2025-Cybersecurity-Workforce-Study'
PHRACK72 = 'https://phrack.org/issues/72/1'
CCC39 = 'https://media.ccc.de/c/39c3'
AXIOS_CISA = 'https://www.axios.com/2026/05/26/cisa-white-house-cybersecurity-ai'
CHECKPOINT_Q3 = 'https://www.helpnetsecurity.com/2026/11/24/check-point-ransomware-attacks-q3-2026-report/'
TEISS_2026 = 'https://www.teiss.co.uk/news/cyber-security-in-2026-the-year-in-review-18634'
PL_THN = 'https://thehackernews.com/2026/01/poland-attributes-december-cyber.html'
