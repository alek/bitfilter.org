# Part 12 of article 1.07, run from gen19.py via exec(): our experiments. Numbers from ts_data.json (ts19.py).
AR = TD['ar']; LZ = TD['lorenz']
f2 = lambda x: f'{x:.2f}'
FMS = [k for k in AR['rows'][0]['mse'] if k.startswith('Chronos')]
first = lambda r, k: r['mse'][k][0]
rows = []
for r in AR['rows']:
    o = first(r, 'Oracle')
    rows.append([str(r['n']), f2(first(r, 'Least squares AR(2)') / o)] + [f2(first(r, k) / o) for k in FMS] + [f2(first(r, 'Last value') / o)])
r64 = next(r for r in AR['rows'] if r['n'] == 64); r512 = AR['rows'][-1]; r16 = AR['rows'][0]
ratio = lambda r, k: first(r, k) / first(r, 'Oracle')
best_fm = min(FMS, key=lambda k: min(ratio(r, k) for r in AR['rows']))
vpt = LZ['vpt']; dt = LZ['dt_sample']

opener(12, 'Our test', 'OUR|TEST', 'A pretrained forecaster on simple dynamics and on chaos.')
essay('Two experiments', 'EXPERIMENTS', [
 f"Part 10's central question is whether a pretrained forecaster learns the dynamics of a series in context, and how it compares with the optimal predictor and with simple fitted models. We tested two of Amazon's Chronos-Bolt models, Small and Base, which are widely used zero-shot forecasters, on series where the right answer is known.",
 f"The first experiment uses autoregressive processes of order 2, the setting of Zhou and colleagues' theorem. We drew {AR['series']} stable AR(2) processes with random coefficients, both oscillating and decaying, simulated each with standard Gaussian noise, and gave the forecasters contexts of {', '.join(str(n) for n in AR['n'][:-1])} and {AR['n'][-1]} observations. We compared their median forecasts with the optimal predictor, which knows the true coefficients, with least squares fitted to the same context, and with the last value. With unit noise, the optimal one-step error is 1.",
 f"The second uses the Lorenz-63 system, the classic chaotic attractor. For {LZ['series']} trajectories we gave each method {LZ['context']} observations of the x coordinate, sampled every {dt} time units, and asked for {LZ['horizon']} steps ahead. We compared Chronos-Bolt with context parroting, which finds the stretch of context most similar to the last 12 observations and copies what followed, with an AR(10) model fitted to the context, and with the context mean."],
 "Script: ts19.py, in the article's source. Run on a laptop CPU in about two minutes. Forecasts are the models' median. Errors are averaged over series; for the AR test, divided by the optimal predictor's error.")
table('One step ahead, AR(2)', ['Context', 'Least squares'] + FMS + ['Last value'], rows,
 'Mean squared one-step error divided by that of the optimal predictor with the true coefficients (1.00 is the best possible). Least squares is an AR(2) model fitted to the same context.')
image('Error against context length', 'arcontext', 480, 'Mean squared one-step error relative to the optimal predictor (vertical, logarithmic; the dashed line at the bottom is the optimum), against the length of the context (horizontal, 16 to 512, logarithmic). The line approaching the optimum is least squares fitted to the context; the upper lines are the two Chronos-Bolt models.', 'threshold')
essay('In-context learning, measured', 'INCONTEXT', [
 f"Least squares behaves as theory predicts: with 16 observations its error is {f2(ratio(r16, 'Least squares AR(2)'))} times the optimum, and with {r512['n']} it is {f2(ratio(r512, 'Least squares AR(2)'))}, the 1/n excess that Zhou and colleagues prove attention cannot beat. The pretrained models do much worse. Their one-step error stays between {f2(min(ratio(r, k) for r in AR['rows'] for k in FMS))} and {f2(max(ratio(r, k) for r in AR['rows'] for k in FMS))} times the optimum at every context length, and does not fall as the context grows.",
 f"On these series, then, Chronos-Bolt is not learning the dynamics in context in the way a fitted model does. It does better than the naive last value, which is {f2(ratio(r64, 'Last value'))} times the optimum at 64 observations, and its best case is at a context of 64 to 256. More context beyond that does not help, consistent with the look-back saturation reported in Part 10.",
 "This is a small test, with two models and one kind of process, and it does not show that pretrained forecasters cannot learn AR dynamics in context. It shows that two widely used ones do not, on a case where three lines of least squares do. It is a concrete instance of the gap between the existence results, in which transformers can implement least squares, and what trained models actually compute."])
names = list(vpt)
table('Lorenz-63', ['Method', 'Steps forecast within tolerance', 'Time units', 'Error at step 1'],
 [[k, f'{vpt[k]:.1f}', f'{vpt[k] * dt:.2f}', f2(LZ['nrmse'][k][0])] for k in sorted(names, key=lambda k: -vpt[k])],
 f'Average number of steps before the absolute error first exceeds 0.4 standard deviations of the series (valid prediction time), and the normalized error of the first step. Each step is {dt} time units; the Lorenz system\'s largest Lyapunov exponent is about 0.9 per unit time.')
image('Forecasting chaos', 'lorenz', 480, 'Normalized forecast error (vertical; 1 means no better than the long-run spread) against steps ahead (horizontal, 1 to 64) for the Lorenz-63 system. The thick line is context parroting: it stays low longest, and late in the horizon rises above the spread, since a copied trajectory that has diverged is worse than the mean. The broken lines are the two Chronos-Bolt models and the thin line the fitted AR(10) model; all three reach the level of the spread (dotted) within a few steps.', 'threshold')
cp, fmv = vpt['Context parroting'], max(vpt[k] for k in FMS)
essay('Parroting wins', 'COPYING', [
 f"On the Lorenz system the simplest method wins by a wide margin. Context parroting stayed within tolerance for {cp:.1f} steps on average, about {cp * dt:.1f} time units, against {fmv:.1f} for the better Chronos-Bolt model and {vpt['Least squares AR(10)']:.1f} for the fitted AR model. Its first-step error was {f2(LZ['nrmse']['Context parroting'][0])} of the series' spread, against about {f2(min(LZ['nrmse'][k][0] for k in FMS))} for Chronos-Bolt, whose median forecasts are smoothed from the first step.",
 "This reproduces Zhang and Gilpin's finding on a single system. A chaotic attractor revisits similar states, so a context of 512 observations almost always contains a close match to the present, and copying what followed is a good forecast for about as long as nearby trajectories stay together. That horizon is set by the Lyapunov exponent; beyond it every method, including parroting, falls to the level of the spread.",
 "It also suggests what the pretrained models are missing. Parroting is a nearest-neighbor method in delay coordinates, the method Takens's theorem justifies. A transformer can represent it easily, and Zhang and Gilpin found that foundation models often do. The Chronos-Bolt models we tested, which forecast through quantile heads trained for accuracy across many kinds of series, smooth instead."])
essay('What it means', 'LESSONS', [
 "Both experiments point at the same open problem. Theory shows that transformers can represent the right predictors, least squares, Kalman filters, nearest neighbors, and that linear attention cannot beat least squares on linear processes. What pretrained models actually compute in context is a different question, and on these two simple cases the answer is neither of the predictors the theory constructs.",
 "That does not contradict the strong benchmark results of foundation forecasters. Real series are mostly trends, seasonality and noise, where a smoothed forecast is often close to optimal, and their benchmarks reward that. Clean AR dynamics and low-dimensional chaos are the cases where a model that has really learned the dynamics would show it.",
 "The experiments are deliberately small, and the article's source contains the script. They are the kind of test the open problems of Part 10 call for: cases with a known optimum, on which a theory of in-context forecasting has to make a prediction, and against which any trained model can be checked."])
