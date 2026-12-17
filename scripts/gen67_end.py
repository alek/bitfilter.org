# Part 12 (assessment), glossary, reading list and colophon of article 5.07, run from gen67.py via exec().
opener(12, 'Assessment', 'STATE', 'What is settled, what is argued, what is open.')
table('Settled and open', ['Question', 'State', 'Main sources'], [
 ['Does selection bias explain most good backtests?', 'Settled; corrections exist but need the number of trials', a('Bailey and López de Prado', DSR) + ', ' + a('Harvey and Liu', LUCKY)],
 ['How much does the latency race cost?', 'Measured: about 0.5 bp of volume on the LSE', a('Aquilina et al.', AQUILINA)],
 ['Should markets batch?', 'Strong theory and lab evidence; adoption blocked by incentives', a('BCS', BCS) + ', ' + a('Budish, Lee and Shim', BLS)],
 ['Is the square-root law universal?', 'Strong support, including all-account TSE data', a('Tóth et al.', TOTH) + ', ' + a('Sato and Kanazawa', SATO)],
 ['Do deep order-book models generalize?', 'Not as benchmarked; targets and costs matter more than architecture', a('LOBCAST', LOBCAST) + ', ' + a('LOBFrame', LOBFRAME)],
 ['Does complexity help return prediction?', 'Contested', a('Kelly et al.', KMZ) + ', ' + a('Nagel', NAGEL)],
 ['Should ML portfolios be trained net of cost?', 'Yes; the implementable frontier dominates', a('Jensen et al.', JKMP)],
 ['Do time-series foundation models predict returns?', 'Mostly not, zero-shot; some gains with financial pretraining', a('Rahimikia et al.', TSFM_FIN) + ', ' + a('Kronos', KRONOS)],
 ['Can language-model agents find durable alphas?', 'Unproven; evaluations short and selection-prone', a('RD-Agent-Quant', RDQ) + ', ' + a('AlphaAgent', ALPHAAGENT)],
 ['Can crowding be measured before it unwinds?', 'Partly; comomentum-type measures and positioning data', a('Lou and Polk', COMOM) + ', ' + a('Khandani and Lo', KL11)],
 ['Where is the line between cross-market arbitrage and manipulation?', 'Open, being tested in India', a('SEBI', SEBI)]])
essay('Open problems', 'OPEN', [
 "Counting trials. Every correction for selection bias needs the effective number of independent trials, and no one has a satisfactory way to estimate it for a research organization whose trials are correlated, partly unrecorded and spread across people and years. Tools that log every experiment and estimate its effective dimension would make deflated statistics routine rather than aspirational; language-model research agents, which log everything by construction, may force the issue.",
 "Learning under one's own impact. A trading firm's data are generated partly by its own trading, so models learn from a distribution they helped create, and a model that trades on its forecasts changes the next period's data. This is an off-policy learning problem with an adversarial, adaptive environment, and the public literature on it, beyond execution, is thin.",
 "Simulators that respond. Strategy research needs markets that react to new strategies as real markets would. Agent-based simulators are a start, but calibrating them to the response of real markets requires data that only trading firms hold, and the incentive to publish it is absent. A public benchmark of market response, built from exchange message data like that used by Aquilina et al., would change the field."])
essay('Assessment', 'ASSESSMENT', [
 "Applied research at quantitative trading firms in 2026 has moved in a clear direction. The edges that defined the 2010s, speed and hand-built signals, have been competed down to a few firms and a fading margin. The edges that grow are breadth, data, compute and the integration of forecasting with pricing, execution and risk across thousands of instruments. The firms' own public statements, the competitions they sponsor and the GPU clusters they advertise all point the same way: toward large learned models, treated as an engineering problem in data and validation rather than a search for clever architectures.",
 "The academic literature has been most useful where it measured what practitioners could not see from inside one firm: the cost of the latency race across all participants, the universality of impact across all accounts, the failure of benchmarked models on new data, the bias in selected Sharpe ratios. It has been least useful where it scored forecasts without costs or capacity, which is most of the machine-learning-for-finance literature; the shift toward net-of-cost objectives is overdue.",
 "Two cautions follow. Much of what is said about these firms is self-description or allegation, and should be read as such. And the oldest problem remains the hardest: in a noisy, adaptive market, the main risk of more powerful tools is fooling oneself faster. The firms that describe their work most openly describe it the same way: the scarce skill is not modeling but knowing when a result is real."])
shout('Closing', 'SIGNAL|AND NOISE')
lines('Glossary', [
 ('IC', 'Information coefficient: correlation between forecasts and subsequent returns.'),
 ('Breadth', 'The number of independent bets per year in the fundamental law.'),
 ('Deflated Sharpe ratio', 'The probability that a Sharpe ratio exceeds the best expected among N trials of noise.'),
 ('PBO', 'Probability of backtest overfitting: how often the in-sample winner is below median out of sample.'),
 ('Purging, embargo', 'Removing training data that overlap, or immediately follow, the test period.'),
 ('Latency arbitrage race', 'Several firms trying to trade on or cancel the same stale quote within microseconds.'),
 ('Frequent batch auction', 'Uniform-price auctions at short intervals instead of continuous matching.'),
 ('OFI', 'Order-flow imbalance: net buy-side minus sell-side changes at the best quotes.'),
 ('Metaorder', 'A large order executed in many child orders over time.'),
 ('Square-root law', 'Impact of a metaorder grows with the square root of its size relative to volume.'),
 ('Queue position', 'An order\'s place among resting orders at its price; it determines fill probability and adverse selection.'),
 ('Payment for order flow', 'Payments by wholesalers to brokers for routing retail orders to them.'),
 ('Authorized participant', 'A firm that creates and redeems ETF shares against baskets of underlying assets.'),
 ('Portfolio trade', 'A basket of bonds traded as one piece of risk with one market maker.'),
 ('Nonlinear shrinkage', 'Shrinking each sample eigenvalue by its own estimated optimal amount.'),
 ('Comomentum', 'Abnormal return correlation among momentum stocks, a measure of crowding.')])
lines('Reading list', [
 ('Firms on the record', a('OCaml for the masses', MINSKY) + '. ' + a('Signals and Threads', SNT) + '. ' + a('Jane Street machine learning', JS_ML) + '. ' + a('XTX Markets', XTX) + '. ' + a('SEBI interim order', SEBI) + '. ' + a('Senate basket options report', PSI) + '. ' + a('101 Formulaic Alphas', ALPHA101) + '.'),
 ('Selection and validation', a('Fundamental law', GRINOLD) + '. ' + a('Deflated Sharpe ratio', DSR) + '. ' + a('Probability of backtest overfitting', PBO) + '. ' + a('Lucky factors', LUCKY) + '. ' + a('Open-source asset pricing', CZ) + '. ' + a('False discoveries', BSW) + '.'),
 ('Learning and portfolios', a('Implementable efficient frontier', JKMP) + '. ' + a('Gârleanu and Pedersen', GP13) + '. ' + a('Nonlinear shrinkage', LW20) + '. ' + a('HRP', HRP) + '. ' + a('1/N', DGU) + '. ' + a('Re(Visiting) TSFMs in finance', TSFM_FIN) + '. ' + a('Kronos', KRONOS) + '.'),
 ('Speed and market design', a('BCS 2015', BCS) + '. ' + a('Aquilina, Budish and O\'Neill', AQUILINA) + '. ' + a('Budish, Lee and Shim', BLS) + '. ' + a('Laughlin et al.', LAUGHLIN) + '. ' + a('Shkilko and Sokolov', SHKILKO) + '. ' + a('Baron et al.', BARON) + '. ' + a('Menkveld', MENKVELD) + '.'),
 ('Order flow and impact', a('Cont, Kukanov and Stoikov', CKS) + '. ' + a('Cross-impact of OFI', CCZ) + '. ' + a('LOBCAST', LOBCAST) + '. ' + a('Tóth et al.', TOTH) + '. ' + a('Sato and Kanazawa', SATO) + '. ' + a('Invariance', KO16) + '. ' + a('Trading costs', FIM) + '. ' + a('Queue position', QUEUE) + '.'),
 ('Flow businesses', a('Retail options', BPS) + '. ' + a('Demand-based option pricing', GPP) + '. ' + a('Intraday momentum', BDLM) + '. ' + a('Bond ETF baskets', KMPZ) + '. ' + a('Electronic bond dealers', OZ) + '. ' + a('Portfolio trading', MT) + '.'),
 ('Crowding and decay', a('August 2007', KL11) + '. ' + a('Comomentum', COMOM) + '. ' + a('Alpha decay', PENASSE) + '. ' + a('McLean and Pontiff', MP16) + '. ' + a('Farboodi and Veldkamp', FV20) + '.'),
 ('In bitfilter', a('2.12 Quantitative finance since 2021', BF_QF) + '. ' + a('3.01 Causal inference', BF_CAUSAL) + '. ' + a('4.08 Marketplaces', BF_MARKETS) + '. ' + a('4.11 Startups', BF_STARTUP) + '. ' + a('5.05 Site reliability', BF_SRE) + '. ' + a('5.06 GPUs and accelerators', BF_GPU) + '.')])
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 5.07, December 17, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written from the papers, regulatory and court records and firm publications linked throughout, with DOIs checked against Crossref, arXiv identifiers against the arXiv API and other addresses for a live page on December 17, 2026. Statements about firms come only from public sources: the firms' own websites, podcasts and code, which are their claims, and court and regulatory documents, whose allegations are allegations. Nothing here describes a firm's non-public practice. Figures attributed to papers are the papers' own. The demonstrations (scripts/demo67.py, about half a minute; figures by scripts/art67.py) use synthetic data only and illustrate methods; they are not evidence about markets.</dd>
    <dt>Left out</dt><dd>Firm revenues and profits reported in the financial press are omitted because the primary documents are not public. A Bank of Canada presentation by XTX Markets on machine learning in market making could not be retrieved and is not used. Topics covered in bitfilter 2.12 (rough volatility, deep hedging, the factor zoo, the virtue-of-complexity debate, language-model forecasting, Avellaneda-Stoikov market making, March 2020, automated market makers, multi-manager economics) are linked rather than repeated. Kaggle competition details are paraphrased from the competition pages; winning-solution descriptions summarize public write-ups in general terms.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('5.07', 'December 17, 2026', TITLE, SUBTITLE, DESC, 'QUANT|RESEARCH', 'Hundreds of dim random-walk lines fanning out from one point; the one that ends highest is drawn bright, and past a dashed vertical line it continues as noise.', body)
os.makedirs(f'{ROOT}/issues/5/articles/07', exist_ok=True)
open(f'{ROOT}/issues/5/articles/07/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
