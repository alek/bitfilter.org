# Part 2 (machine learning inside stochastic models) and part 3 (microstructure) of article 2.12.
HG = D['hedge']; HT = HG['test']; hl = list(HT); HK = D['hawkes']

opener(2, 'Learning inside the model', 'DEEP|HEDGING', 'Neural networks where the PDEs used to be.')
essay('Deep calibration', 'CALIBRATE', [
 "Calibration is the daily chore of derivatives desks: find the model parameters that reproduce today's quoted prices, then use the model for everything that is not quoted. For models without closed-form prices, each evaluation is a Monte Carlo run or a PDE solve, and the optimizer needs thousands of them. That is why richer models such as rough ones stayed out of production for years.",
 "The machine-learning answer is to split the work. Offline, simulate prices across the parameter space and train a network to approximate the map from parameters to the implied-volatility surface. Online, calibrate against the network, which is fast and differentiable. Horvath, Muguruza and Tomas's " + a('deep learning volatility', DEEPVOL) + " approach made rough Bergomi calibration take milliseconds, by the authors' account. Desks now commonly use the same pattern for exotic products and XVA.",
 "The risk is the usual one for surrogates: the network is only as good as its training domain, and calibration tends to push toward the edges of that domain, where the network is least accurate. Good practice checks network prices against the true model at the calibrated point before using them."])
essay('Deep hedging', 'HEDGING', [
 "Black–Scholes hedging assumes trading is free and continuous. Real hedging pays spreads, faces liquidity limits, and rebalances at discrete times. Buehler, Gonon, Teichmann and Wood's " + a('Deep hedging', DEEPHEDGE) + " (2019) recast hedging as an optimization over strategies: choose the hedge at each time, as a function of the current state, to minimize a convex risk measure of the final profit and loss, including transaction costs, on simulated paths. A neural network represents the strategy.",
 "Three things make it influential. It needs no model of prices beyond a simulator, so any market generator will do. It handles frictions and constraints that classical theory cannot, and it recovers known results where they exist: complete-market delta hedges without costs, and no-trade bands with proportional costs. And it came from practice: its lead author, Hans Buehler, developed it while working on J.P. Morgan's equity derivatives analytics.",
 "The open problems are about the simulator. A hedge trained on a market generator is only as good as the generator's realism, especially in the tails. Work since 2019 has focused on data-driven market generators, robustness to model misspecification, and training stability."])
math('Hedging as optimization', [
 ('P&L of a hedged short claim', r'\mathrm{PL}(\delta) = -Z + p_0 + G(\delta) - C(\delta)'),
 ('Trading gains', r'G(\delta) = \sum_{k=0}^{n-1} \delta_k\,(S_{k+1}-S_k)'),
 ('Costs', r'C(\delta) = \sum_{k=0}^{n} c\,S_k\,\lvert \delta_k - \delta_{k-1}\rvert'),
 ('Objective', r'\min_{\delta}\ \rho\bigl(\mathrm{PL}(\delta)\bigr),\qquad \delta_k = f_\theta(S_0,\dots,S_k,\ \delta_{k-1})'),
 ('Expected shortfall', r'\rho(X) = \mathbb{E}\bigl[-X \mid -X \ge \mathrm{VaR}_{\alpha}(-X)\bigr]'),
 ('Indifference price', r'p^{*} = \text{the } p_0 \text{ that solves } \rho(\mathrm{PL}) = \rho(0)')],
 'Z is the payoff sold, c the proportional cost, δ<sub>k</sub> the hedge chosen at step k. Deep hedging lets f<sub>θ</sub> be a neural network and trains θ by stochastic gradient descent on simulated paths. ρ can be any convex risk measure; the demonstration uses expected shortfall at 95%.')
image('Hedging with costs', 'hedge', 480, f"Profit and loss of selling one 30-day at-the-money call (premium {HG['premium']:.2f}, spot 100, 20% volatility) on 20,000 test paths, with 0.2% proportional costs (scripts/demo36.py, section 2). Dark: no hedge, a spike at the premium and a long left tail. Gray: delta hedging every day. White: delta hedging with a no-trade band of ±{HG['wbest']:.2f}, the band chosen to minimize expected shortfall on separate training paths. The dashed line marks zero.")
code('Demonstration: a learned no-trade band', f"""# scripts/demo36.py, section 2. Short one ATM call, 30 daily steps.
# Strategy family: trade back to the Black-Scholes delta only when the
# position leaves a band of half-width w. w chosen on 20,000 training
# paths to minimize 95% expected shortfall; results on 20,000 new paths.

strategy             mean P&L   std    ES 95%   mean costs
""" + '\n'.join(f"{k:<20}{HT[k]['mean']:8.3f}{HT[k]['std']:8.3f}{HT[k]['cvar95']:8.3f}{HT[k]['costs']:10.3f}" for k in hl),
 f"With costs, hedging the delta every day spends {HT[hl[1]]['costs']:.2f} per option on trading. The band cuts costs to {HT[hl[2]]['costs']:.2f} and lowers the 95% expected shortfall. Deep hedging searches a far larger family of strategies with a neural network. Where theory exists, it rediscovers the band.")
essay('Neural SDEs and market generators', 'GENERATORS', [
 "If hedges and risk numbers are learned from simulated paths, the simulator becomes the model. Gierjatowicz, Sabate-Vidales, Šiška, Szpruch and Žurič's " + a('Robust pricing and hedging via neural SDEs', NSDE) + " parameterize the drift and diffusion of a stochastic differential equation with neural networks, calibrate them to vanilla option prices, and then search over the calibrated family to bound the price of exotics. Kidger and colleagues showed that " + a('neural SDEs can be trained as GANs', NSDE_GAN) + " on path data.",
 "Market generators are the data-driven version: generative models trained on historical paths, designed to produce realistic scenarios for stress tests, hedging and backtests where history is too short. They raise the same evaluation problem as all generative models, magnified: realistic marginal returns are easy, while realistic joint tails, volatility clustering and regime changes are hard, and these are exactly what matters for risk.",
 "The bitfilter article on " + a('time-series foundation models', BF_TSFM) + " covers the forecasting side of this. In finance the specific difficulty is that the distribution shifts as soon as people trade on a model, so generators are judged by robustness more than by fit."])
essay('Signatures', 'SIGNATURES', [
 "The signature of a path, from Terry Lyons's rough-path theory, is the sequence of its iterated integrals. It summarizes the path's order of events, and any reasonable function of a path can be approximated by a linear function of its signature (" + a('Lyons, 2014', LYONS) + "). That makes signatures a natural feature set for path-dependent problems in finance: payoffs that depend on the path, volatility that depends on the past, strategies that react to history.",
 "Cuchiero, Gazzani and Svaluto-Ferro's " + a('signature-based models', SIGMODEL) + " (2023) model an asset's volatility as a linear function of the signature of an underlying process, which keeps calibration close to linear regression and still spans a very wide model class. The same team used them to calibrate SPX and VIX jointly. Signatures also appear in market generators and in optimal stopping for path-dependent options.",
 "The general role of signatures in time-series learning is covered in " + a('article 1.07', BF_TSOPEN) + ". The finance-specific attraction is interpretability: a linear model on iterated integrals is easier to audit than a recurrent network, which matters to model-validation teams and regulators."])
essay('Optimal transport', 'TRANSPORT', [
 "Optimal transport is the mathematics of moving one distribution onto another at least cost. In finance it answers a robustness question. Given the market prices of vanilla options at two maturities, which fix the distributions of the asset at those dates, what are the possible prices of a path-dependent option across all arbitrage-free models? The answer is a martingale optimal transport problem, introduced in finance by Beiglböck, Henry-Labordère and Penkner (" + a('2013', MOT) + ").",
 "The resulting bounds are model-free, and dual solutions are semi-static hedges: a static portfolio of vanillas plus dynamic trading in the underlying. Since 2021 the field has turned computational, with entropic regularization and Sinkhorn-type algorithms, neural network solvers, and Schrödinger-bridge methods that pick the model closest to a reference while matching all prices. Guyon's exact SPX/VIX calibration is an example.",
 "The appeal for practice is calibration with no parametric model at all, and bounds that tell a desk how much model risk an exotic price carries. The cost is computational and the bounds are often wide, so they are used more for model-risk reserves than for quoting."])

# Part 3
opener(3, 'Microstructure', 'ORDER|BOOK', 'Prices, one order at a time.')
essay('The order book as data', 'LOB', [
 "Market microstructure studies how prices form from individual orders. Electronic limit order books record every order, cancellation and trade with nanosecond timestamps, and their volume of data has made microstructure one of the most empirical branches of quantitative finance. The standard reference, Bouchaud, Bonart, Donier and Gould's " + a('Trades, Quotes and Prices', TQP) + " (2018), organizes the field around a few regularities.",
 "The best known is the square-root law of market impact: executing a large order moves the price by roughly the daily volatility times the square root of the order's size relative to daily volume, across markets, periods and asset classes. Another is the long memory of order signs: buy orders follow buy orders for days, because large orders are split into many small ones. Prices stay close to unpredictable only because liquidity providers adjust to this flow.",
 "These regularities set the economics of trading. Impact limits how much capital a strategy can deploy before its own trading eats the profit, which is why 'capacity' is one of the first questions any hedge fund asks of a signal (part 8)."])
essay('Market making', 'MARKET|MAKING', [
 "A market maker quotes bids and offers, earns the spread, and bears the risk of inventory it did not want. Avellaneda and Stoikov's " + a('High-frequency trading in a limit order book', AS08) + " (2008) gave the canonical model. The market maker skews quotes against inventory, around a reservation price below the mid when long and above when short, and widens the spread with risk aversion and volatility. Guéant, Lehalle and Fernandez-Tapia (" + a('2013', GLFT) + ") solved the version with inventory limits in closed form.",
 "Research since 2021 has extended this framework in three directions: multi-asset and option market making, where inventory risk is a vector of Greeks; learning, with reinforcement learning agents trained in simulated order books; and adverse selection, quoting against traders who know more. The reinforcement-learning results are promising in simulation and hard to verify in real markets, because the simulator rarely captures how other participants react.",
 "Market making is also where the largest quantitative trading firms earn much of their revenue, and where the gap between published models and practice is widest. Published models describe the shape of the solution. Production systems are about latency, data and risk limits."])
math('The Avellaneda–Stoikov quotes', [
 ('Reservation price', r'r_t = S_t - q_t\,\gamma\,\sigma^2\,(T-t)'),
 ('Total spread', r'\delta^{a}_t + \delta^{b}_t = \gamma\,\sigma^2\,(T-t) + \frac{2}{\gamma}\ln\!\Bigl(1+\frac{\gamma}{k}\Bigr)'),
 ('Fill intensity', r'\lambda(\delta) = A\,e^{-k\delta}')],
 'S<sub>t</sub> is the mid price, q<sub>t</sub> the inventory, γ risk aversion, σ volatility, and T the horizon. Orders at distance δ from the mid are filled at rate λ(δ). Quotes are centered on r<sub>t</sub>, not S<sub>t</sub>: a long market maker lowers both quotes to sell more and buy less.')
essay('Self-exciting order flow', 'HAWKES', [
 "Trades cluster: one trade makes the next more likely, at every timescale from microseconds to minutes. Hawkes processes, point processes whose intensity jumps after each event and then decays, capture this directly, and Bacry, Mastromatteo and Muzy's " + a('Hawkes processes in finance', HAWKES) + " (2015) surveys their use. Multivariate versions model how buys trigger buys, sells trigger sells, and trades trigger quote changes.",
 "The key number is the branching ratio n: the average number of events each event triggers. Below one the process is stable, at one it is critical. Studies of liquid markets have repeatedly estimated values close to one, meaning most activity is endogenous, triggered by earlier activity rather than by news. Jaisson and Rosenbaum showed that the limit of such nearly critical processes is a rough volatility model, which connects this page to part 1.",
 "In practice Hawkes models are used to forecast short-term order arrival for execution and market making, to detect anomalous bursts, and as building blocks of order-book simulators for testing strategies."])
image('Self-exciting order flow', 'hawkes', 480, f"Intensity of a simulated Hawkes process over its first 120 seconds (white), with each event as a tick along the bottom (scripts/demo36.py, section 3). Baseline rate 0.5 per second, branching ratio 0.8, decay 2 per second. The dashed line is the long-run average rate, {HK['expected_rate']:.1f} per second. Bursts form when events trigger events.")
code('Demonstration: fitting a Hawkes process', f"""# scripts/demo36.py, section 3. Exponential-kernel Hawkes process,
# simulated by Ogata thinning for 2,000 seconds, then refit by
# maximum likelihood (Nelder-Mead on log-parameters).

events                     {HK['n_events']:,}  (expected {HK['expected_rate'] * 2000:,.0f})
                           true     fitted
baseline rate mu           {HK['true']['mu']:.2f}     {HK['fit']['mu']:.3f}
branching ratio n          {HK['true']['n']:.2f}     {HK['fit']['n']:.3f}
decay beta                 {HK['true']['beta']:.2f}     {HK['fit']['beta']:.3f}

variance / mean of counts in 10 s windows:
  Hawkes                   {HK['fano_hawkes']:.1f}
  Poisson, same rate        {HK['fano_poisson']:.2f}""",
 f"Counts in a Poisson process have variance equal to their mean. In the Hawkes process the variance is about {HK['fano_hawkes']:.0f} times the mean, the clustering seen in real trade data. With 80% of events triggered by earlier events, only one in five is 'news'.")
essay('Execution and deep order flow', 'EXECUTION', [
 "Optimal execution asks how to split a large order over time to balance impact against price risk. Almgren and Chriss's " + a('2001 model', AC01) + " gave the classic answer: a trajectory that trades faster when risk aversion or volatility is high. Modern versions add transient impact that decays, signals that predict short-term returns, and learned impact models fitted to a firm's own trades. A firm's execution data is one of its most valuable assets, since it is the only record of its own market impact.",
 "Deep learning has had real success at short horizons. Kolm, Turiel and Westray's " + a('Deep order flow imbalance', DEEPOFI) + " (2023) trained networks on order books of 115 Nasdaq stocks and found that inputs built from order-flow imbalance, the net change in queues at each price, forecast returns better than raw order-book states, at the short horizons they studied. Feature design still beats raw data, even for deep networks.",
 "These forecasts decay within seconds and require infrastructure to use. They are valuable to firms that trade at those speeds and nearly irrelevant to everyone else, which is a recurring theme in the field: a result can be real and still be useless to most readers."])
