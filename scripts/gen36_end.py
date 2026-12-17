# Assessment, glossary, reading list and colophon of article 2.12, run from gen36.py via exec().
h.part = None
essay('Assessment', 'ASSESSMENT', [
 "Quantitative finance research in the 2020s has been more vigorous than its reputation. Option pricing is not a closed subject: rough and path-dependent volatility have changed how researchers understand volatility, the joint SPX/VIX problem has been solved in several ways, and same-day options have created a new short-horizon pricing problem. Machine learning has entered the models themselves, as surrogate pricers, hedging policies and market generators, rather than only sitting beside them.",
 "In empirical asset pricing, machine learning has delivered a modest, real improvement and a large methodological one: bigger data sets, shared factor libraries, multiple-testing discipline and out-of-sample standards. Its boldest claims, such as virtuous complexity, are still contested. Language models are useful mainly as measuring instruments and labor savers, with look-ahead bias as the field's new methodological trap.",
 "Practice is changing in structure more than in method: platforms of small teams, pass-through economics, and competition over data and execution. The most consequential research for markets in 2026 may be the least mathematical, about Treasury market plumbing, clearing and private credit, because that is where the next crisis is most likely to be tested."])
shout('Closing', 'ROUGH|PATHS')
lines('Glossary', [
 ('Implied volatility', 'The volatility that makes the Black–Scholes formula match an option\'s market price.'),
 ('Hurst exponent H', 'Scaling exponent of a fractional process; 0.5 for Brownian motion, near 0.1 for rough volatility.'),
 ('ATM skew', 'Slope of implied volatility against strike at the money; for short maturities it grows like a power law.'),
 ('0DTE', 'Options with zero days to expiry, traded on the day they expire.'),
 ('Deep hedging', 'Learning a hedging strategy that minimizes a risk measure of P&L on simulated paths, with frictions.'),
 ('Signature', 'The sequence of iterated integrals of a path, used as features for path-dependent problems.'),
 ('Martingale optimal transport', 'Optimizing over all arbitrage-free models consistent with given option prices.'),
 ('Hawkes process', 'A point process in which each event raises the rate of future events.'),
 ('Factor zoo', 'The hundreds of published characteristics claimed to predict returns.'),
 ('Look-ahead bias', 'Using information in a backtest that was not available at the time.'),
 ('Convenience yield', 'The yield investors give up for an asset\'s safety and liquidity.'),
 ('LVR', 'Loss-versus-rebalancing: what an AMM\'s liquidity providers lose to arbitrageurs.')])
lines('Reading list', [
 ('Volatility', a('Volatility is rough', ROUGH) + '. ' + a('Rough Volatility (SIAM)', ROUGH_BOOK) + '. ' + a('Fact or artefact?', CONTDAS) + '. ' + a('Path-dependent volatility', PDV) + '. ' + a('Quadratic rough Heston', QRH)),
 ('Models and learning', a('Deep hedging', DEEPHEDGE) + '. ' + a('Deep learning volatility', DEEPVOL) + '. ' + a('Neural SDEs', NSDE) + '. ' + a('Signature-based models', SIGMODEL) + '. ' + a('Martingale optimal transport', MOT)),
 ('Microstructure', a('Trades, Quotes and Prices', TQP) + '. ' + a('Avellaneda–Stoikov', AS08) + '. ' + a('Hawkes processes in finance', HAWKES) + '. ' + a('Deep order flow imbalance', DEEPOFI)),
 ('Asset pricing', a('Gu, Kelly and Xiu', GKX) + '. ' + a('Replicating anomalies', HXZ) + '. ' + a('Is there a replication crisis?', JKP) + '. ' + a('Virtue of complexity', KMZ) + '. ' + a('Seemingly virtuous complexity', NAGEL) + '. ' + a('Financial machine learning', FINML)),
 ('Text, plumbing, DeFi', a('ChatGPT and returns', LLT) + '. ' + a('Look-ahead bias', GLASSLIN) + '. ' + a('Treasury inconvenience yields', HNS) + '. ' + a('Resilience redux', DUFFIE23) + '. ' + a('Loss-versus-rebalancing', LVR))])
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 2.12, December 12, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written from the papers, exchange statistics and regulatory notices linked throughout. Figures attributed to authors, exchanges and firms are their own claims. The demonstrations (scripts/demo36.py) run on synthetic data in under a minute and illustrate mechanisms; they make no claims about real markets and are not investment advice.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('2.12', 'December 12, 2026', 'Quantitative finance research since 2021: rough volatility, deep hedging, machine-learning asset pricing and market plumbing',
 'What quantitative finance has worked on since 2021: rough and path-dependent volatility, joint SPX/VIX calibration and same-day options, deep hedging, neural SDEs, signatures and optimal transport, order books and Hawkes processes, the factor zoo and machine learning in asset pricing, language models and look-ahead bias, Treasury market plumbing and private credit, automated market makers, and what hedge funds care about, with small demonstrations',
 'Article 2.12 of bitfilter: a survey of quantitative finance research 2021–2026. Rough volatility, path-dependent volatility, SPX/VIX calibration, 0DTE options, deep hedging, deep calibration, neural SDEs, signature models, martingale optimal transport, market making, Hawkes processes, execution, the factor zoo and replication, machine learning asset pricing, the virtue of complexity, inelastic markets, LLMs and look-ahead bias, Treasury clearing, private credit, climate finance, AMMs and loss-versus-rebalancing, and multi-manager hedge funds.',
 'ROUGH|PATHS', 'A jagged rough path above a smoother random path.', body)
os.makedirs(f'{ROOT}/issues/2/articles/12', exist_ok=True)
open(f'{ROOT}/issues/2/articles/12/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
