# References for article 5.07 (applied research in quantitative trading), run from gen67.py via exec().
# DOIs checked against Crossref, arXiv IDs against the arXiv API, other addresses for a live page
# (December 17, 2026). Firm practices are taken only from public sources (firm websites, podcasts, papers,
# court and regulatory records) and reported as claims.
TITLE = 'Applied research at quantitative trading firms: selection bias, latency races, order-flow impact, flow market making, covariance shrinkage, GPU-scale forecasting and what is obsolete'
SUBTITLE = 'What the public record shows about research at Jane Street, XTX, Citadel Securities, HRT, Jump, Two Sigma, Renaissance and the pod funds, what industry forecasting competitions reveal, and the methods that carry the work: the fundamental law, multiple testing, deflated Sharpe ratios and backtest overfitting, the measured latency race, frequent batch auctions, microwave networks and FPGAs, order-flow imbalance, deep order-book models under audit, the square-root law, optimal execution and queue position, retail options and ETF and bond market making, nonlinear shrinkage and HRP, trading-cost-aware machine learning, crowding and alpha decay, OCaml and kdb+, market simulators, GPU clusters, foundation models and language-model agents for alpha research'
DESC = 'Article 5.07 of bitfilter: the research frontier at quantitative trading firms since 2019, from public sources and peer-reviewed research. Jane Street (OCaml, machine learning, the Millennium case and the SEBI order), XTX Markets, market makers and wholesalers, Two Sigma, Renaissance, Kaggle competitions from Jane Street, Optiver, G-Research, Two Sigma and Ubiquant, the fundamental law of active management, multiple testing, deflated Sharpe ratio, probability of backtest overfitting, latency arbitrage races, frequent batch auctions, microwave networks, FPGA trading, order-flow imbalance, DeepLOB and LOB benchmarks, the square-root law, Almgren-Chriss, queue position, retail options, ETF baskets, portfolio trading in bonds, nonlinear shrinkage, hierarchical risk parity, the implementable efficient frontier, crowding, alpha decay, kdb+, ArcticDB, ABIDES, GPU clusters, Kronos and time-series foundation models, language-model agents.'

# Internal
BF_QF = '/issues/2/articles/12/'; BF_CAUSAL = '/issues/3/articles/01/'; BF_MARKETS = '/issues/4/articles/08/'
BF_STARTUP = '/issues/4/articles/11/'; BF_SRE = '/issues/5/articles/05/'; BF_GPU = '/issues/5/articles/06/'
BF_PEARLS = '/issues/3/articles/03/'; BF_RDMA = '/issues/2/articles/10/'; BF_TSFM = '/issues/0/articles/10/'
BF_TSOPEN = '/issues/1/articles/07/'; BF_AGENTS = '/issues/1/articles/11/'
# Anchors into 2.12 that this article builds on (DOIs reused from that article)
GKX = '10.1093/rfs/hhaa009'; KMZ = '10.1111/jofi.13298'; NAGEL = '10.3386/w34104'; BUNCIC = '10.2139/ssrn.5239006'
JKP = '10.1111/jofi.13249'; MP16 = '10.1111/jofi.12365'; HLZ = '10.1093/rfs/hhv059'; CPZ = '10.1287/mnsc.2023.4695'
IPCA = '10.1016/j.jfineco.2019.05.001'; LLT = '10.1016/j.jfineco.2026.104335'; AS08 = '10.1080/14697680701381228'
AC01 = '10.21314/jor.2001.041'; TQP = '10.1017/9781316659335'; DEEPOFI = '10.1111/mafi.12413'
DEEPHEDGE = '10.1080/14697688.2019.1571683'; ROUGH = '10.1080/14697688.2017.1393551'; LVR = '2208.06046'

# Firms: the public record
JS_ML = 'https://www.janestreet.com/join-jane-street/machine-learning/'
JS_BLOG = 'https://blog.janestreet.com/'; JS_OSS = 'https://opensource.janestreet.com/'
MAGICTRACE = 'https://github.com/janestreet/magic-trace'; MINSKY = '10.1145/2018396.2018413'
SNT = 'https://signalsandthreads.com/'; SNT_CHO = 'https://signalsandthreads.com/finding-signal-in-the-noise/'
SNT_GUGGER = 'https://signalsandthreads.com/the-uncertain-art-of-accelerating-ml-models/'
JS_KAGGLE_BLOG = 'https://blog.janestreet.com/announcing-our-market-prediction-kaggle-competition-index/'
SEBI = 'https://www.sebi.gov.in/enforcement/orders/jul-2025/interim-order-in-the-matter-of-index-manipulation-by-jane-street-group_95040.html'
SEBI_OX = 'https://blogs.law.ox.ac.uk/oblb/blog-post/2025/07/jane-street-and-expiry-day-trap-unpacking-sebis-crackdown-algorithmic'
JS_MLP = 'https://news.bloomberglaw.com/ip-law/jane-street-millennium-settle-india-options-trade-secrets-case'
JS_MLP2 = 'https://www.hedgeweek.com/jane-street-and-millennium-settle-dispute-over-alleged-trading-strategy-theft/'
XTX = 'https://www.xtxmarkets.com/'
PSI = 'https://www.hsgac.senate.gov/subcommittees/investigations/hearings/abuse-of-structured-financial-products-misusing-basket-options-to-avoid-taxes-and-leverage-limits'
FIREDANCER = 'https://github.com/firedancer-io/firedancer'
ALPHA101 = '10.1002/wilm.10525'; ALPHA101_AX = '1601.00991'
OPTIVER = 'https://www.optiver.com/insights/'

# Competitions
K_JS20 = 'https://www.kaggle.com/competitions/jane-street-market-prediction'
K_JS24 = 'https://www.kaggle.com/competitions/jane-street-real-time-market-data-forecasting'
K_OPT21 = 'https://www.kaggle.com/competitions/optiver-realized-volatility-prediction'
K_OPT23 = 'https://www.kaggle.com/competitions/optiver-trading-at-the-close'
K_GR = 'https://www.kaggle.com/competitions/g-research-crypto-forecasting'
K_UBQ = 'https://www.kaggle.com/competitions/ubiquant-market-prediction'
K_TS17 = 'https://www.kaggle.com/c/two-sigma-financial-modeling'
K_TS18 = 'https://www.kaggle.com/competitions/two-sigma-financial-news'
K_HULL = 'https://www.kaggle.com/competitions/hull-tactical-market-prediction'

# Selection, validation, the fundamental law
GRINOLD = '10.3905/jpm.1989.409211'; DSR = '10.3905/jpm.2014.40.5.094'; PBO = '10.21314/JCF.2016.322'
LUCKY = '10.1016/j.jfineco.2021.04.014'; BSW = '10.1111/j.1540-6261.2009.01527.x'; CZ = '10.1561/104.00000112'
CONT01 = '10.1080/713665670'

# Learning from prices
JKMP = '10.1093/rfs/hhag022'; JKMP_SSRN = '10.2139/ssrn.4187217'
KRONOS = '2508.02739'; KRONOS_GH = 'https://github.com/shiyu-coder/Kronos'; TSFM_FIN = '2511.18578'; TSFM_RET = '2606.27100'
RDQ = '2505.15155'; RDAGENT = 'https://github.com/microsoft/RD-Agent'; QLIB = 'https://github.com/microsoft/qlib'
ALPHAAGENT = '2502.16789'; TRADINGAGENTS = '2412.20138'

# Microstructure and speed
AQUILINA = '10.1093/qje/qjab032'; BCS = '10.1093/qje/qjv027'; BLS = '10.3386/w25855'; FBA_LAB = '10.1007/s10683-019-09605-2'
MENKVELD = '10.1146/annurev-financial-121415-033010'; VKM = '10.1111/jofi.12759'; BARON = '10.1017/s0022109018001096'
HS13 = '10.1016/j.finmar.2013.05.003'; BHR = '10.1093/rfs/hhu032'; BM19 = '10.1016/j.finmar.2019.06.003'
LAUGHLIN = '10.1111/fire.12036'; SHKILKO = '10.1111/jofi.12969'
FPGA_HOTI = '10.1109/HOTI.2012.15'; FPGA_FPL = '10.1109/FPL.2011.64'
REGNMS = 'https://www.federalregister.gov/documents/2024/10/08/2024-21867/regulation-nms-minimum-pricing-increments-access-fees-and-transparency-of-better-priced-orders'
KYLE85 = '10.2307/1913210'; GM85 = '10.1016/0304-405X(85)90044-3'

# Order flow, impact and execution
CKS = '10.1093/jjfinec/nbt003'; CCZ = '10.1080/14697688.2023.2236159'; DEEPLOB = '10.1109/TSP.2019.2907260'
LOBCAST = '10.1007/s10462-024-10715-4'; LOBFRAME = '2403.09267'
TOTH = '10.1103/PhysRevX.1.021006'; SATO = '10.1103/65jz-81kv'; SATO_AX = '2411.13965'; DOUBLE_SQRT = '2502.16246'
KO16 = '10.3982/ecta10486'; OW13 = '10.1016/j.finmar.2012.09.001'; FIM = '10.2139/ssrn.3229719'
GP13 = '10.1111/jofi.12080'; NFK = '10.1145/1143844.1143929'; QUEUE = '10.2139/ssrn.2996221'
ABIDES = '10.1145/3384441.3395986'; ABIDES_GYM = '2110.14771'; ABIDES_GH = 'https://github.com/jpmorganchase/abides-jpmc-public'

# Flow businesses
BPS = '10.1111/jofi.13285'; GPP = '10.1093/rfs/hhp005'; BDLM = '10.1016/j.jfineco.2021.04.029'
SVI = '10.1080/14697688.2013.819986'; KMPZ = '10.3386/w30039'; PZ = '10.2139/ssrn.3723406'
OZ = '10.1016/j.jfineco.2021.01.001'; MT = '10.2139/ssrn.4295453'

# Portfolios, crowding, decay
LW20 = '10.1214/19-AOS1921'; HRP = '10.3905/jpm.2016.42.4.059'; DGU = '10.1093/rfs/hhm075'
KL11 = '10.1016/j.finmar.2010.07.005'; COMOM = '10.1093/rfs/hhab117'; PENASSE = '10.1287/mnsc.2022.4353'
FV20 = '10.1257/aer.20171349'; DF18 = '10.1016/j.jfineco.2018.07.004'; BFV18 = '10.1016/j.jmoneco.2018.05.013'

# Infrastructure
KDB = 'https://code.kx.com/q/'; ARCTICDB = 'https://github.com/man-group/ArcticDB'
DUCKDB = '10.1145/3299869.3320212'; CLICKHOUSE = 'https://www.vldb.org/pvldb/vol17/p3731-schulze.pdf'
OCAML = 'https://ocaml.org/'

# Frontier
HKS = '10.1093/rfs/hhaa017'; ASNESS_TIMING = '10.3905/jpm.2017.43.5.072'
MS20 = '10.1016/j.jfineco.2019.07.001'; WASH = '10.3386/w30783'; CFI = '10.1017/9781009397315'
