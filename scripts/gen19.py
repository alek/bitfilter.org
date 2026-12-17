# Article 1.07: theoretical open problems in time series analysis, since 2024.
import json, sys, os, importlib
sys.path.insert(0, os.path.dirname(__file__))
import helpers11 as h
importlib.reload(h)
from helpers11 import essay, image, table, lines, quote, shout, opener, sec, head
ROOT = '/Users/alek/apps/bitfilter-zine'
TD = json.load(open(f'{ROOT}/scripts/ts_data.json'))

def a(text, ref):
    if ref.startswith('http'): url = ref
    elif ref.startswith('10.'): url = f'https://doi.org/{ref}'
    else: url = f'https://arxiv.org/abs/{ref}'
    return f'<a href="{url}">{text}</a>'
n0 = lambda x: f'{x:,}'
pc = lambda x: f'{100 * x:.0f}%'

essay('A note before we start', 'A NOTE', [
 "Time series analysis is the oldest branch of statistics that deals with dependence: observations that come in order, each related to the last. It has a mature theory for the cases it was built for, linear models, stationary processes, Gaussian noise, and a large body of practice that runs well ahead of that theory. Since 2024 the gap has widened from both sides. Foundation models forecast series they were never trained on, and nobody can fully say why. Classical questions that had been open for decades moved, some toward answers and some toward proofs that no answer exists.",
 "This article is a map of the open problems: what is known, what has been proved impossible, and what the papers of 2024 to 2026 say remains to be done. It covers learning from dependent data, the things that cannot be tested, change points and long memory, high-dimensional series, calibration and forecast evaluation, conformal prediction, causality, chaos and the Koopman operator, and the theory of pretrained and deep forecasters.",
 "Article 0.10 covered the practice of foundation forecasters: which models win on which benchmarks. This one is about theory. We also ran two small experiments, on whether a pretrained forecaster learns simple dynamics in context and on how it handles chaos."],
 "Open problems are quoted from the papers where they are stated as such. Where a problem is our reading of a gap rather than a stated question, we say so. arXiv identifiers were checked against arXiv and DOIs against Crossref. Several 2026 results are preprints.")

# Part 1
opener(1, 'The situation', 'THE|SITUA|TION', 'Practice ran ahead; theory is catching up in places.')
lines('Three years in brief', [
 ('2024', 'Ziemann and colleagues remove the mixing-time penalty from the leading term of learning rates. Dagan and colleagues break the T^(2/3) barrier for sequential calibration.'),
 ('2024', 'Colbrook and Townsend\'s ResDMD computes Koopman spectra without spectral pollution. Zhang and Gilpin find foundation models forecasting chaos by copying their context.'),
 ('2024', 'Tan and colleagues find that the language model inside LLM forecasters can be removed without loss.'),
 ('2025', 'Zhou and colleagues prove that linear attention cannot beat linear regression for in-context forecasting of AR processes.'),
 ('2025', 'Barber and Pananjady explain why split conformal prediction works despite temporal dependence.'),
 ('2026', 'Colbrook, Mezić and Stepanenko prove when Koopman learning is impossible. The calibration exponent gets its first explicit value below 2/3.')])
essay('Two kinds of open problem', 'QUESTIONS', [
 "Open problems in time series theory come in two kinds. The first are old questions with precise statements: the optimal rate for estimating a linear system from one trajectory, the best achievable calibration error against an adversary, the minimax rate for locating a change point. These have the shape of mathematics, and several moved in the period covered here.",
 "The second are new questions without settled statements: why a transformer pretrained on synthetic series forecasts electricity demand, what it means for a forecaster to be universal, whether in-context learning on a time series is Bayesian. They arise because practice changed faster than theory, and the first task is often to find the right question. Many of the papers in Parts 10 and 11 are attempts to do that.",
 "Between them lies a layer of impossibility results, older and less well known than they deserve to be: proofs that some natural questions about time series have no uniformly valid answer. Part 3 collects them. Much of the recent progress consists of finding the minimal structure that makes a question answerable again."])
table('A map of the open problems', ['Area', 'Best known', 'Open'], [
 ['Learning from one trajectory', 'Mixing-free leading terms (2024)', 'Burn-ins, heavy tails, long memory'],
 ['Partially observed systems', 'Polylog regret vs Kalman filter', 'Right dimension dependence'],
 ['Stationarity, mixing', 'Untestable without structure', 'Which checkable assumptions suffice'],
 ['Change points', '√(2 log log n) threshold, iid noise', 'Minimax under long memory'],
 ['Sequential calibration', 'O(T^0.663) and Ω(T^0.544)', 'The exponent'],
 ['Conformal under dependence', 'Sharp over β-mixing (2025)', 'Optimality; long memory'],
 ['Causal discovery', 'Consistent in the oracle case', 'Finite-sample guarantees'],
 ['Koopman spectra', 'Certified algorithms; impossibility', 'Rates for non-normal systems'],
 ['In-context forecasting', 'Linear attention ≤ linear regression', 'Softmax, depth, real data'],
 ['Long memory in deep models', 'Exponential-memory curse', 'Polynomial memory with rates']],
 'Sources in Parts 2 to 11.')

# Part 2
opener(2, 'Dependent data', 'DEPENDENT|DATA', 'Learning from one trajectory, and the mixing tax.')
essay('The mixing tax', 'DEPENDENCE', [
 "Statistical learning theory was built for independent samples. A time series is one long dependent sample, and the standard way to extend the theory was to assume mixing: that observations far apart in time are nearly independent, at a rate measured by mixing coefficients. Mehryar Mohri and Afshin Rostamizadeh's " + a('stability bounds', '0811.1629') + " for β- and φ-mixing processes are typical. The proof splits the series into blocks separated by gaps long enough to be nearly independent, and treats each block as one sample.",
 "The price is a deflated sample size. A series of n observations with mixing time τ behaves like n/τ independent ones, and the bounds scale accordingly. Vitaly Kuznetsov and Mohri extended the approach to " + a('non-stationary', '10.1007/s10994-016-5588-2') + " processes with a discrepancy term measuring how far the future differs from the past, and later to " + a('non-mixing processes', '10.1007/s10472-019-09683-1') + " where the discrepancy can be estimated from data.",
 "The deflation looked unavoidable and turned out to be partly an artifact of the proofs. Max Simchowitz and colleagues showed in 2018, in " + a('Learning Without Mixing', '1802.08334') + ", that least squares on a single trajectory of a linear system is nearly minimax optimal with no mixing-time penalty, and that “more unstable linear systems are easier to estimate.” Mixing-time arguments predict the opposite: an unstable system mixes slowly, but its growing signal excites every direction."])
essay('Learning with little mixing', 'HYPERCONTRACTIVITY', [
 "Ingvar Ziemann and Stephen Tu generalized the result in " + a('Learning with little mixing', '2206.08269') + " (2022). For square loss with martingale-difference noise, the least-squares estimator on dependent data matches the independent-data rate after a burn-in period, under a condition they call trajectory hypercontractivity. They note that many existing results “have rates where the effective sample size is deflated by a factor of the mixing-time.”",
 "In " + a('Sharp Rates in Dependent Learning Theory', '2402.05928') + " (2024), Ziemann, Tu, George Pappas and Nikolai Matni extended this to non-realizable problems: for a broad class of function classes, the leading term of the error depends only on the class's complexity and second-order statistics, and mixing enters only in a higher-order term. They are explicit about what remains: “this burn-in can be exponentially large (curse of dimensionality) unless the class is sufficiently smooth,” and a “unified analysis of the martingale and mixing situations” is future work.",
 "The direction of the field is clear. The mixing tax is being repealed for leading terms, and survives in burn-ins, in heavy tails and in long memory. Nabarun Deb and Debarghya Mukherjee found one positive result for " + a('long-range dependence', '2401.08978') + ": “even under long-range dependence, it is possible to attain the same rates as in the i.i.d. setting, provided the underlying function class is complex enough.” Slow nonparametric rates hide the dependence penalty."])
essay('System identification', 'IDENTIFICATION', [
 "Estimating a linear dynamical system from data is the canonical problem. For fully observed stable systems it is now essentially settled: Yassir Jedra and Alexandre Proutiere showed that least squares " + a('matches the lower bounds', '2003.07937') + " up to universal constants. Tuhin Sarkar and Alexander Rakhlin gave sharp bounds separately for " + a('stable, marginally stable and explosive', '1812.01251') + " systems, and warned that least squares “may be statistically inconsistent under certain conditions even when the signal-to-noise ratio is high.”",
 "Some systems are simply hard. Anastasios Tsiamis and Pappas showed that classes of under-actuated or weakly coupled linear systems have worst-case sample complexity " + a('exponential in the state dimension', '2104.01120') + ", whatever the algorithm. Partially observed systems are harder still. Tsiamis, Ziemann, Matni and Pappas's " + a('survey', '2209.05423') + " lists the open questions in numbered form.",
 "Open Problem 2: “What is the optimal sample complexity in the case of partial-observability? … What if the order is unknown?” Open Problem 4: “In the partially observed setting, we currently do not even know the correct dimensional-dependence.” Open Problem 5: “Can we refine existing analysis of the LASSO … to match minimax rates, or is there a fundamental computational barrier introduced by sparsity?” Online, the picture is better: Tsiamis and Pappas learned the " + a('Kalman filter with logarithmic regret', '2002.05141') + " for unknown partially observed systems, including marginally stable ones."])
essay('Forecasting as a game', 'REGRET', [
 "Online learning drops the probabilistic model altogether and treats forecasting as a game against an arbitrary sequence, measuring regret against the best predictor in a class. Oren Anava and colleagues gave regret bounds against the best " + a('ARMA model in hindsight', '1302.6927') + " with noise that need not be Gaussian, identically distributed or independent. Elad Hazan, Karan Singh and Cyril Zhang's " + a('spectral filtering', '1711.00946') + " made learning linear dynamical systems convex by projecting onto the eigenvectors of a fixed Hankel matrix, an idea later carried into " + a('sequence architectures', '2312.06837') + ".",
 "Dheeraj Baby and Yu-Xiang Wang found that for sequences of bounded total variation, the optimal cumulative error is " + a('Õ(n^(1/3))', '1906.03364') + " in their scaling, and that linear forecasters, including online gradient descent with restarts, are stuck at Ω̃(√n). The best forecaster for such sequences must be non-linear in its inputs.",
 "At the most general level, Steve Hanneke asked which processes admit " + a('universally consistent learning', '1706.01418') + " at all, with no stationarity or mixing assumptions, and posed open problems for the online case. Moïse Blanchard " + a('closed them', '2201.05947') + " in 2022 with a characterization and an optimistically universal rule. What remains open there is rates: when learning is possible, how fast."])

# Part 3
opener(3, 'What cannot be tested', 'UNTEST|ABLE', 'Impossibility results, old and new.')
essay('Bahadur and Savage', 'IMPOSSIBLE', [
 "In 1956 Raghu Raj Bahadur and Leonard Savage proved that over a rich enough family of distributions, such as all distributions with a finite mean, " + a('no test about the mean', '10.1214/aoms/1177728077') + " has power above its size uniformly. Whatever the sample, there are distributions consistent with the null that look like the alternative. The result is the template for a family of impossibility theorems in time series, most of which practitioners never meet.",
 "Jean-Marie Dufour showed in " + a('1997', '10.2307/2171740') + " that for parameters that are locally almost unidentified, such as long-run multipliers in dynamic models, any valid confidence set must be unbounded with positive probability, so the usual Wald intervals have true coverage zero. Jon Faust showed that any unit-root test has " + a('size equal to or greater than its power', '10.1017/s0266466600007003') + " against some stationary alternatives.",
 "Benedikt Pötscher proved that for the spectral density at frequency zero, persistence measures and " + a('long-memory parameters', '10.1111/1468-0262.00318') + ", the minimax risk is infinite and honest confidence sets have infinite expected diameter over standard nonparametric classes. Ulrich Müller proved in " + a('2008', '10.1017/s0266466608080250') + " that, with I(0) and I(1) defined through functional central limit theorems, no test can consistently discriminate between them while controlling its size."])
essay('Ryabko\'s program', 'ERGODIC', [
 "Daniil Ryabko has spent two decades mapping what can be done under the weakest assumption: that the process is stationary and ergodic. Some things can. Clustering series by their generating process, and estimating change points when their number is known, are possible, though only with consistency, never with rates. Some things cannot. He proved that " + a('discriminating between B-processes', '10.1007/s10959-009-0263-1') + ", deciding whether two samples come from the same process, is impossible even though the distance between processes can be estimated.",
 "His " + a('2019 book', '1904.00173') + " collects the results and states plainly that “it is provably impossible to distinguish between the cases of 0 and 1 change point for stationary ergodic samples.” It also states the open problems: “perhaps it would not be an exaggeration to say that the most important questions remain open.” Problem 5.1 asks for necessary and sufficient conditions on hypotheses for consistent tests to exist; Conjecture 5.2 orders the kinds of consistency.",
 "Forecasting has its own version. László Györfi, Gusztáv Morvai and Sidney Yakowitz proved in " + a('1998', '10.1109/18.661540') + " that no forecaster is consistent for the conditional expectation of the next value along the whole sequence for every stationary ergodic process. Only weaker notions, consistency on average or along special times, can be achieved. Part 10 returns to what this means for universal forecasters."])
essay('Checking the assumptions', 'VERIFICATION', [
 "Most theorems about time series assume mixing at some rate. Daniel McDonald, Cosma Shalizi and Mark Schervish observed that “these mixing assumptions are " + a('never tested', '1103.0941') + ", nor are there methods for estimating mixing rates from data,” and gave a consistent estimator of β-mixing coefficients from a single path, with no rate. Daniel Hsu and colleagues showed that estimating the " + a('mixing time of a Markov chain', '1708.07367') + " to within a constant factor needs about as many observations as the mixing time itself, and only for finite reversible chains.",
 "The result is an uncomfortable structure. The guarantees of dependent-data learning depend on quantities that cannot be checked from the data the guarantees are about, or can be checked only at a cost similar to the cost of learning. A user who applies a mixing-based bound is trusting an assumption, not verifying it.",
 "Ryabko's Problem 5.1 is the formal version of the question this raises: which assumptions are both checkable and sufficient for rates? The mixing-free results of Part 2 are a partial answer from the other direction. They replace mixing with conditions on the function class, hypercontractivity or sub-Gaussianity, that are properties of the model rather than of the unknown process."])
essay('Koopman learning', 'SPECTRA', [
 "A new impossibility result came from dynamical systems. The Koopman operator turns a nonlinear dynamical system into a linear operator acting on functions of the state, so that its spectrum describes the system's oscillations and decay. Dynamic mode decomposition and its extensions estimate that spectrum from data, and are widely used in fluid dynamics and beyond. Matthew Colbrook, Igor Mezić and Stepanenko asked in " + a('2024', '2407.06312') + " when such learning can succeed at all.",
 "They give algorithms that are optimal and come with certificates under conditions common in physical systems, and matching impossibility results: “without these conditions, no single-sequence limiting procedure can guarantee learning, regardless of data quality.” The paper claims to resolve “a longstanding open problem in Koopman spectral analysis,” and is reported as accepted at Nature Communications. Its first version was titled “Limits and Powers of Koopman Learning.”",
 "The structure is the same as Ryabko's and Bahadur and Savage's: without structure, no procedure works; with the right structure, an optimal one exists; the work is in finding the structure. Part 9 covers what is known within the learnable regime."])

# Part 4
opener(4, 'Breaks and memory', 'BREAKS|AND|MEMORY', 'Change points, long memory, and why they are confused.')
essay('Change points', 'CHANGEPOINTS', [
 "A change point is a time at which the process generating a series changes: a mean shifts, a variance jumps, a regime begins. For changes in the mean of independent observations the theory is now sharp. Nicolas Verzelen, Magalie Fromont, Matthieu Lerasle and Patricia Reynaud-Bouret gave tight " + a('detection and localization rates', '2010.11470') + " and found that “the optimal detection threshold is √(2 log log(n)).” Above it, localization becomes “purely parametric.”",
 "In high dimensions Haoyang Liu, Chao Gao and Richard Samworth found the exact " + a('minimax testing rate', '1907.10012') + " for a sparse change in the mean of p-dimensional Gaussian data, with a phase transition at a sparsity of about √(p log log n) and, in one regime, “a triple iterated logarithmic factor in n.” The sharp constant is known only to within a factor of √2. Emmanuel Pilliat, Alexandra Carpentier and Verzelen extended this to " + a('multiple changes', '2011.07818') + ".",
 "Online detection, where a change must be flagged as soon as possible after it happens, has its own results. CUSUM, from E. S. " + a('Page', '10.1093/biomet/41.1-2.100') + " in 1954, is exactly optimal in Gary Lorden's minimax sense, as George Moustakides " + a('proved', '10.1214/aos/1176350164') + " in 1986. In 2026 Hüselitz, Housen Li and Axel Munk found that " + a('a jump', '2503.05270') + " in a segmented linear regression can be localized at rate log(n)/n online with constant memory, and a kink only at (log(n)/n)^(1/3)."])
essay('Statistical and computational gaps', 'COMPUTATION', [
 "In some detection problems the best rate is achievable only by an algorithm too slow to run. Yi Yu, Oscar Hernan Madrid Padilla, Daren Wang and Alessandro Rinaldo found an explicit case in " + a('online change detection in networks', '2101.05477') + ": an NP-hard procedure nearly matches the minimax lower bound on detection delay, while the best polynomial-time procedure is slower by a factor that grows with the network's rank.",
 "Whether such gaps are fundamental, as they are believed to be for sparse principal components and planted clique, or merely reflect missing algorithms, is open for change points. The same question appears for sparse system identification as Tsiamis and colleagues' Open Problem 5.",
 "Practical methods keep improving within the polynomial world. Yudong Chen, Tengyao Wang and Samworth's " + a('ocd', '2003.03668') + " detects sparse high-dimensional changes online with per-observation cost independent of the history. Moen showed how to turn offline tests into online procedures with " + a('logarithmic cost', '2504.09573') + ", converting finite-sample power directly into delay bounds."])
essay('Long memory', 'PERSISTENCE', [
 "A long-memory process has autocorrelations that decay like a power of the lag rather than exponentially, so that the distant past still matters. Clive Granger and Roselyne Joyeux and, independently, Jonathan " + a('Hosking', '10.1093/biomet/68.1.165') + " introduced fractional differencing in 1980–81: (1 − B)^d Xₜ = εₜ with 0 < d < 1/2 gives autocovariances decaying like k^(2d−1). River flows, volatility and network traffic show it.",
 "Long memory breaks most of the theory above. Long-memory processes are not mixing at summable rates, so mixing-based bounds do not apply. Pötscher showed that honest inference on the memory parameter d is ill-posed. And a long-memory process and a short-memory process with a change in mean produce similar statistics: a shift in level looks like persistence, and persistence looks like shifts. This is the problem of spurious long memory.",
 "Rank-based tests help. Annika Betken showed that with a fixed shift, the 1/n localization rate " + a('survives long-range dependence', '1612.08261') + "; Betken and Martin Wendler showed rank tests are as " + a('efficient as CUSUM', '2004.06574') + " under Gaussianity. Haeran Cho and Piotr Fryzlewicz detected changes in " + a('autocorrelated series', '2011.13884') + " without estimating the long-run variance. But minimax theory for change points under long memory is essentially missing; the optimal-rate papers assume independent noise."])

# Part 5
opener(5, 'High dimensions', 'HIGH|DIMENSIONS', 'Many series at once: VARs, factors and tensors.')
essay('Sparse autoregressions', 'AUTOREGRESSION', [
 "A vector autoregression with p variables has p² coefficients per lag, more than the observations in most applications. Sumanta Basu and George Michailidis showed in " + a('2015', '1311.4175') + " that the Lasso estimates sparse VARs consistently for stable Gaussian processes, with the dependence entering through bounds on the spectral density. Kam Chung Wong, Zifan Li and Ambuj Tewari extended " + a('Lasso guarantees', '1602.04265') + " to β-mixing processes with sub-Gaussian marginals that need not come from a VAR at all.",
 "Heavy tails are handled by truncation. Di Wang and Ruey Tsay's " + a('robust estimator', '2107.11002') + " is near-minimax assuming only 2 + 2ε finite moments and matches sub-Gaussian rates when ε ≥ 1. Di Wang, Yao Zheng and Guodong Li modeled the transition as a " + a('low-rank tensor', '2101.04276') + " for matrix- and tensor-valued series.",
 "The open questions are about the dependence of rates on dependence. Basu and Michailidis's bounds carry a factor of the spectral density's condition number; the mixing-free results of Part 2 avoid deflation in leading terms. Whether high-dimensional VAR rates can do the same is not settled, and whether polynomial-time estimators reach the minimax rate in sparse VARs is the same open question as Tsiamis and colleagues' Problem 5."])
essay('Factor models', 'FACTORS', [
 "Factor models explain many series with a few common factors. The generalized dynamic factor model of Mario Forni, Marc Hallin, Marco Lippi and Lucrezia " + a('Reichlin', '10.1162/003465300559037') + " and the principal-component forecasts of James Stock and Mark " + a('Watson', '10.1198/016214502388618960') + " are standard in macroeconomics. Jushan Bai and Serena Ng gave " + a('consistent criteria', '10.1111/1468-0262.00273') + " for the number of factors as both the number of series and their length grow.",
 "Tensor-valued series, such as trade flows between countries by product over time, led to tensor factor models. Rong Chen, Dan Yang and Cun-Hui Zhang introduced " + a('tensor factor models', '1905.07530') + "; Babii, Eric Ghysels and Pan showed that for strong factors simple " + a('tensor PCA', '2212.12981') + " is optimal and proposed “the first test to select the number of factors.” Matteo Barigozzi, Haeran Cho and Maeng made " + a('tail-robust', '2407.09390') + " estimators whose rates depend explicitly on the number of finite moments.",
 "What is missing is finite-sample theory for choosing the number of factors. Every criterion is consistent asymptotically; none has a minimax rate or a finite-sample guarantee, and weak factors, which load on only some series, remain delicate."])

# Part 6
opener(6, 'Calibration', 'CALIBRA|TION', 'The T^(2/3) barrier, and what a good forecast is.')
essay('Calibration against an adversary', 'ADVERSARY', [
 "A forecaster is calibrated if, among the days it says 70% chance of rain, it rains on about 70%. Philip Dawid showed in " + a('1982', '10.1080/01621459.1982.10477856') + " that a coherent Bayesian expects to be calibrated. David Oakes showed in " + a('1985', '10.1080/01621459.1985.10478117') + " that no deterministic forecaster is calibrated against every sequence: an adversary who sees the forecast can always make it wrong. Randomization is necessary.",
 "Dean Foster and Rakesh Vohra showed in " + a('1998', '10.1093/biomet/85.2.379') + " that a randomized forecaster can keep its calibration error over T rounds to O(T^(2/3)) against any adversary. The trivial lower bound is Ω(√T). For a quarter of a century neither bound moved. Mingda Qiao and Gregory Valiant raised the lower bound to " + a('Ω(T^0.528)', '2012.03454') + " in 2021, “the first super-√T lower bound.”",
 "In 2024 Yuval Dagan, Constantinos Daskalakis, Maxwell Fishelson, Noah Golowich, Robert Kleinberg and Princewill Okoroafor broke the upper bound in " + a('Breaking the T^(2/3) Barrier for Sequential Calibration', '2406.13668') + ": O(T^(2/3 − ε)) for some ε > 0 that the paper does not quantify, with a lower bound of Ω(T^0.54389), achieved by an oblivious adversary."])
essay('The exponent', 'EXPONENT', [
 "In October 2026 Dai and Maxwell Fishelson gave the first explicit exponent below 2/3: “an " + a('explicit bound of O(T^0.662942288)', '2610.07623') + ",” through a recursive labeling strategy for the game at the heart of Dagan and colleagues' proof. In July Z. Zhang had given an " + a('efficient algorithm', '2607.12928') + " achieving O(T^(2/3 − ε)). The optimal exponent is somewhere between 0.544 and 0.663, one of the cleanest open problems in the theory of forecasting.",
 "Other definitions of calibration behave differently. Qiao and Zheng showed that the " + a('distance from calibration', '2402.07458') + ", the smallest change to the forecasts that would make them calibrated, can be kept to O(√T) against adversaries. Lunjia Hu and Yifan Wu defined " + a('calibration decision loss', '2404.13503') + ", how much a decision-maker who trusts the forecasts loses, and achieved O(log T / √T), “bypassing the Ω(T^−0.472) lower bound for ECE.”",
 "Nika Haghtalab, Qiao, Yang and Zhao asked whether calibration measures reward honesty, and found that “" + a('all of them are far from being truthful', '2407.13979') + "”: a forecaster can score better by misreporting its beliefs. Which measure is simultaneously consistent, truthful and relevant to decisions is open."])
image('The calibration exponent', 'exponent', 480, 'The known bounds on the exponent of optimal sequential calibration error, T^x, by year. The upper bound (bright) stood at 2/3 from 1998 until 2024, then fell slightly; the lower bound (outlined) rose from 1/2 in 2021 and 2024. The gap between them is what is still open.', 'threshold')
essay('Proper is not enough', 'SCORES', [
 "Probabilistic forecasts are compared with scoring rules. A rule is proper if it rewards reporting your true belief, and Tilmann Gneiting and Adrian Raftery's " + a('review', '10.1198/016214506000001437') + " made the energy score the standard for multivariate forecasts. Gneiting, Fadoua Balabdaoui and Raftery's " + a('paradigm', '10.1111/j.1467-9868.2007.00587.x') + ": maximize sharpness subject to calibration.",
 "Propriety is a property of expectations. With finite data, a proper score may be unable to tell a good forecast from a bad one. Étienne Marcotte and colleagues mapped the " + a('regions of reliability', '2304.09836') + " of multivariate scores and found that propriety “is not sufficient to guarantee good discrimination in the non-asymptotic regime.” Romain Pic and colleagues agreed that “" + a('propriety alone', '2407.00650') + " does not ensure an informative characterization of predictive performance.”",
 "Whether the energy score detects errors in dependence between variables is disputed. The variogram score of Michael Scheuerer and Thomas " + a('Hamill', '10.1175/MWR-D-14-00269.1') + " targets dependence but is not strictly proper. Florian Ziel and Kevin Berk found the energy score " + a('detects dependence errors', '1910.07325') + " comparably well, which “contradicts other studies.” A theory of the power of multivariate scores does not exist."])
essay('The combination puzzle', 'COMBINATION', [
 "Since John Bates and Clive Granger's " + a('1969 paper', '10.2307/3008764') + ", forecasters have combined forecasts, and since then the simple average has kept beating combinations with estimated optimal weights. Jeremy Smith and Kenneth Wallis " + a('explained', '10.1111/j.1468-0084.2008.00541.x') + " this by the estimation error in the weights; Gerda Claeskens and colleagues gave a " + a('theoretical version', '10.1016/j.ijforecast.2015.12.005') + ": estimated weights are random, so the combined forecast gains variance and bias.",
 "The puzzle kept attracting explanations. David Frazier and colleagues argued that the tests used to compare combinations have " + a('non-standard distributions', '2308.05263') + " with poor power, which favors the average. Graham Elliott and Liao argued in " + a('2026', '10.1080/07350015.2026.2661980') + " that the gains from optimal weights are small in practice. Chu-An Liu and Andrey Vasnev found that combined errors are serially correlated, and that " + a('correcting for it', '2601.09999') + " “substantially mitigates the forecast combination puzzle.”",
 "There is still no finite-sample theory saying when estimated weights beat equal weights. The puzzle is a small instance of a general question that recurs in every part of this article: when does fitting more structure to a time series pay for the estimation it requires?"])

# Parts 7-11
exec(open(f'{ROOT}/scripts/gen19b.py').read())
# Part 12: our test
exec(open(f'{ROOT}/scripts/gen19_test.py').read())

# Part 13
opener(13, 'What is open', 'WHAT IS|OPEN', 'Ten problems, a glossary and a reading list.')
lines('Ten open problems', [
 ('1. Calibration', 'The optimal exponent of sequential calibration error, between 0.544 and 0.663.'),
 ('2. Partial observation', 'The sample complexity and dimension dependence of identifying partially observed linear systems.'),
 ('3. Memory', 'Learning rates, change-point rates and deep-model approximation rates under long memory.'),
 ('4. Testability', 'Assumptions that are both checkable from data and sufficient for rates.'),
 ('5. Conformal', 'Whether the coverage bounds for split conformal under dependence are optimal for any method.'),
 ('6. Causal discovery', 'Finite-sample guarantees for temporal causal discovery with latent confounders.'),
 ('7. Koopman', 'Non-asymptotic spectral rates for non-normal systems in the learnable regime.'),
 ('8. In-context forecasting', 'Whether softmax transformers can beat linear predictors on linear processes at finite context.'),
 ('9. Universality', 'What a universal forecaster should be held to when the truth is outside its prior.'),
 ('10. Evaluation', 'Valid benchmarks when test series are correlated with training series.')])
essay('Structure is the price', 'SYNTHESIS', [
 "The open problems have a common shape. Without assumptions, many time series questions have no answer: no consistent stationarity test, no uniformly consistent forecaster, no general Koopman spectral learner, no calibrated deterministic forecaster. Every positive result buys its answer with structure, mixing, linearity, smoothness, a prior, a learnable spectral class. The progress since 2024 has largely been in finding cheaper structure: conditions on the model instead of the process, switch coefficients instead of mixing rates, minimal conditions for spectral learning.",
 "Foundation models make the price concrete. A pretrained forecaster is a prior over processes, bought with synthetic data and compute. When the series in front of it fits that prior, it forecasts well with no fitting at all; when it does not, nothing in the model says so. The theoretical questions about these models, whether they are Bayesian, whether they are consistent, what they are universal over, are questions about that prior.",
 "The classical and the new problems are therefore the same problems at different scales. A theory that explained why a pretrained transformer forecasts electricity demand would have to say what structure demand has and how the model's prior captures it, which is what time series theory has always tried to say about its models."])
shout('Closing', 'TIME|SERIES|THEORY', loud=True)
lines('Glossary', [
 ('Mixing', 'Dependence between observations that fades with the time between them, at a measured rate.'), ('Burn-in', 'The amount of data before a rate bound starts to apply.'),
 ('Long memory', 'Autocorrelations decaying like a power of the lag; ARFIMA with 0 < d < 1/2.'), ('Change point', 'A time at which the generating process changes.'),
 ('Minimax rate', 'The best worst-case error achievable by any method over a class.'), ('Calibration error', 'Total gap between forecast probabilities and observed frequencies.'),
 ('Proper score', 'A score that rewards reporting one\'s true forecast distribution.'), ('Conformal prediction', 'Prediction sets with coverage guarantees under exchangeability or weak dependence.'),
 ('Granger causality', 'X Granger-causes Y if X\'s past improves forecasts of Y.'), ('Koopman operator', 'A linear operator describing a nonlinear system\'s action on functions of its state.'),
 ('Lyapunov exponent', 'Rate at which nearby trajectories diverge in a chaotic system.'), ('Signature', 'The sequence of iterated integrals that characterizes a path.'),
 ('In-context learning', 'Adapting to a new series from its context alone, without changing weights.'), ('Prior-fitted network', 'A network trained to approximate Bayesian prediction under a synthetic prior.')])
lines('Reading list: statistics and learning', [
 ('Dependence', a('Learning without mixing', '1802.08334') + '. ' + a('Sharp rates', '2402.05928') + '. ' + a('Control survey', '2209.05423') + '. ' + a('Hard to learn', '2104.01120')),
 ('Impossibility', a('Bahadur–Savage', '10.1214/aoms/1177728077') + '. ' + a('Ryabko', '1904.00173') + '. ' + a('Koopman limits', '2407.06312') + '. ' + a('Mixing times', '1708.07367')),
 ('Change points', a('Optimal detection', '2010.11470') + '. ' + a('Sparse high-dimensional', '1907.10012') + '. ' + a('Networks', '2101.05477')),
 ('Calibration', a('Breaking T^(2/3)', '2406.13668') + '. ' + a('Explicit exponent', '2610.07623') + '. ' + a('Truthfulness', '2407.13979') + '. ' + a('Regions of reliability', '2304.09836'))])
lines('Reading list: models', [
 ('Conformal', a('Adaptive conformal', '2106.00170') + '. ' + a('Beyond exchangeability', '2202.13415') + '. ' + a('Why split conformal works', '2510.02471')),
 ('Dynamics', a('ResDMD', '2111.14889') + '. ' + a('Sharp Koopman rates', '2302.02004') + '. ' + a('Universal reservoirs', '2405.02536')),
 ('In context', a('Linear beats LSA', '2510.09776') + '. ' + a('Kalman filter', '2312.06937') + '. ' + a('Context parroting', '2505.11349') + '. ' + a('PFN foundations', '2305.11097')),
 ('Deep models', a('Linear models', '2403.14587') + '. ' + a('Curse of memory', '2009.07799') + '. ' + a('LLMs for forecasting', '2406.16964') + '. ' + a('Leakage', '2510.13654'))])
h.part = None
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 1.07, November 9, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written for this article from the papers linked throughout. arXiv identifiers were checked against arXiv and DOIs against Crossref. Open problems are quoted where the papers state them; others are marked as our reading.</dd>
    <dt>Data</dt><dd>Experiments with Chronos-Bolt models on simulated AR(2) and Lorenz-63 series, run locally (ts19.py, in the article's source).</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('1.07', 'November 9, 2026', 'Open problems in time series theory', 'Theoretical open problems in time series analysis since 2024: learning from dependent data, untestable assumptions, change points and long memory, calibration and forecast evaluation, conformal prediction, causality, Koopman operators and chaos, and the theory of foundation forecasters, with our own experiments',
 'Article 1.07 of bitfilter: the open theoretical problems of time series analysis since 2024, from mixing and impossibility results to calibration, conformal prediction, Koopman learning and the theory of pretrained forecasters.',
 'TIME|SERIES|THEORY', 'A wavy line running from the left that splits into a fan of diverging paths on the right.', body)
os.makedirs(f'{ROOT}/issues/1/articles/07', exist_ok=True)
open(f'{ROOT}/issues/1/articles/07/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
