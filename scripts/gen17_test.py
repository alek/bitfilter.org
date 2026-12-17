# Part 11 of article 1.05, run from gen17.py via exec(): our decision test. Numbers from dec_data.json (dec17.py).
DM = DD['models']
short = lambda m: m.split('/')[-1].replace('Qwen2.5-', 'Qwen ').replace('-Instruct', ' Instruct')
p1 = lambda x: f'{100 * x:.1f}%'
f2 = lambda x: f'{x:.2f}'
BQ = [m for m in DM if 'boolq' in DM[m]]; AR = [m for m in DM if 'arc' in DM[m]]; VB = [m for m in DM if DM[m].get('verbal')]
NB, NA = DD['n']['boolq'], DD['n']['arc']

opener(11, 'Our test', 'OUR|TEST', 'Small open models, asked to decide.')
essay('Method', 'METHOD', [
 f"We tested how small open models behave as decision models, using the methods of Parts 2 and 4. The models were from Alibaba's Qwen2.5 family: the 0.5-billion-parameter base model, which has had no instruction tuning, and the instruction-tuned 0.5- and 1.5-billion-parameter models. They are far smaller than the models in production systems, which keeps the test cheap and makes their failures easy to see; the patterns, not the levels, are the point.",
 f"The first task was " + a('BoolQ', '1905.10044') + f", yes-or-no questions about a passage of text, of which we sampled {NB} from the validation set. We read the decision off the next-token distribution, summing the probabilities of “yes” and “no” in their common spellings and renormalizing, under three wordings of the same question. For the instruction-tuned models we also asked for the answer and a confidence from 0 to 100 in words, and parsed what they wrote.",
 f"The second task was " + a('ARC-Challenge', '1803.05457') + f", four-option science questions, of which we sampled {NA}. Each question was asked four times, with the options rotated so that the correct answer appeared once under each letter, and the decision was read from the probabilities of the letters A to D. This measures how much the answer depends on the order of the options, and allows the debiasing of Part 2: average each option's probability over the four orders and pick the highest."],
 "Script: dec17.py, in the article's source. Run locally on an Apple laptop in November 2026, under an hour in total. Calibration error is binned ECE with ten bins, which Part 4 notes is a rough measure. With 400 questions, differences in accuracy below about five points are within noise.")
rows = []
for m in BQ:
    b = DM[m]['boolq']
    rows.append([short(m), p1(b['t0']['acc']), p1(b['t1']['acc']), p1(b['t2']['acc']), pc(b['disagree']), f2(b['t0']['ece']), f2(b['t0']['auroc'])])
table('Yes or no: BoolQ', ['Model', 'Wording 1', 'Wording 2', 'Wording 3', 'Disagree', 'ECE', 'AUROC'], rows,
 f"Accuracy of the token-probability decision under three wordings of the same question; the share of questions on which the three wordings did not all give the same answer; calibration error and AUROC for the first wording. In the sample {pc(DD['gold_yes_rate'])} of answers are yes.")
image('Calibration, read and said', 'reliability', 480, 'One panel per model, in the order of the table above, left to right. Each square is a bin of answers placed at its average confidence (horizontal) and actual accuracy (vertical); the dashed diagonal is perfect calibration. Filled squares: probabilities read off the next token. Outlined squares: confidences the instruction-tuned models wrote in words. Square size shows how many answers fall in the bin.', 'threshold')
def bq_sentence():
    best = max(BQ, key=lambda m: DM[m]['boolq']['t0']['acc'])
    spread = {m: max(DM[m]['boolq'][k]['acc'] for k in ('t0', 't1', 't2')) - min(DM[m]['boolq'][k]['acc'] for k in ('t0', 't1', 't2')) for m in BQ}
    worst = max(spread, key=spread.get)
    return best, spread, worst
best, spread, worst = bq_sentence()
vtxt = ' '.join(f"{short(m)} wrote an average confidence of {pc(DM[m]['verbal']['mean_conf'])} while being right {p1(DM[m]['verbal']['acc'])} of the time, a calibration error of {f2(DM[m]['verbal']['ece'])} against {f2(DM[m]['boolq']['t0']['ece'])} for its token probabilities; its written confidence separated right from wrong answers with an AUROC of {f2(DM[m]['verbal']['auroc'])}, barely above the 0.5 of a coin, against {f2(DM[m]['boolq']['t0']['auroc'])} for the token probabilities." for m in VB)
essay('Reading versus asking', 'READOUT', [
 f"Three findings stand out. First, wording matters. Asking the same question three ways changed accuracy by up to {spread[worst] * 100:.1f} points, and the wordings disagreed on between {pc(min(DM[m]['boolq']['disagree'] for m in BQ))} and {pc(max(DM[m]['boolq']['disagree'] for m in BQ))} of questions. A decision that depends this much on phrasing is partly a decision about the phrasing.",
 f"Second, the computed probability is better calibrated than the stated one. {vtxt} The written numbers cluster near the top of the scale whatever the answer, as Xiong and colleagues found for larger models; the token probabilities, for all their biases, track accuracy more closely.",
 "Third, the token probabilities carry information even when accuracy is modest, which is what AUROC measures. A program that acts only on confident answers can do much better than the overall accuracy suggests, as the next figure shows."])
image('Accepting only confident answers', 'coverage', 480, 'Error rate among the answers accepted (vertical, 0 to 50%) against the share of answers accepted (horizontal), accepting the most confident first, for the yes-or-no decisions read off each model\'s token probabilities. The brightest line is the largest model. Dashed lines every 10 points.', 'threshold')
if any('temp' in DM[m]['boolq'] for m in BQ):
    ttxt = '; '.join(f"for {short(m)}, a temperature of {DM[m]['boolq']['temp']['T']:.2f} took calibration error on held-out questions from {f2(DM[m]['boolq']['temp']['before']['ece'])} to {f2(DM[m]['boolq']['temp']['after']['ece'])}" for m in BQ)
    essay('One parameter', 'TEMPERATURE', [
     f"Temperature scaling, Part 4's oldest fix, worked as expected. We fitted a single temperature on half the BoolQ questions and measured calibration on the other half: {ttxt}. The accuracy does not change, since dividing by a temperature cannot change which answer is more probable; only the confidence does.",
     "A temperature above one means the model was overconfident and its probabilities needed softening; below one, underconfident. It is a one-number summary of how far a model's probabilities are from meaning what they say on a particular task, and it has to be fitted on that task.",
     "That is the general lesson about calibration in miniature. It is cheap to fix on a distribution you have labels for, and the fix does not travel: the same model needs a different temperature on a different task, and Ovadia and colleagues found the fitted temperature fails under shift."])
rows = []
for m in AR:
    r = DM[m]['arc']
    rows.append([short(m), p1(r['acc']), p1(min(r['acc_rot'])) + '–' + p1(max(r['acc_rot'])), pc(r['consistent']), ' / '.join(pc(x) for x in r['letters']), p1(r['debiased_acc'])])
table('Four options: ARC-Challenge', ['Model', 'Accuracy', 'Range over orders', 'Same answer in all four', 'Chose A / B / C / D', 'Debiased'], rows,
 'Each question asked four times with the options rotated, so the correct answer is under each letter once. Debiased: average each option\'s probability over the four orders and choose the highest.')
image('Which letter', 'letters', 480, 'How often each model chose A, B, C and D across all four rotations of every question (one group of four bars per model, in the order of the table above). Because the correct answer was placed under each letter equally often, an unbiased model would choose each about 25% of the time (dashed line).', 'threshold')
cons = {m: DM[m]['arc']['consistent'] for m in AR}
essay('Order matters', 'POSITIONAL', [
 "The multiple-choice test shows the selection bias of Part 2 directly. Each model preferred some letters over others even though the correct answer was evenly spread across them: " + '; '.join(f"{short(m)} chose its favorite letter {pc(max(DM[m]['arc']['letters']))} of the time" for m in AR) + ".",
 "The answer often depended on the order. " + '; '.join(f"{short(m)} gave the same answer in all four orders for {pc(cons[m])} of questions" for m in AR) + ". For the rest, which option the model picked depended on where it was listed. Since the content of the question did not change, that part of the decision is noise added by the format.",
 "Averaging over orders, the simplest version of PriDe's debiasing, changed accuracy to " + '; '.join(f"{p1(DM[m]['arc']['debiased_acc'])} for {short(m)} (from {p1(DM[m]['arc']['acc'])})" for m in AR) + ". It costs four forward passes instead of one. TypeSafe's documentation says the same of Jev: “Jev leans toward the option that comes first. Reorder and check for consistency.”"])
essay('What it shows', 'IMPLICATIONS', [
 "Small models are worse decision makers than large ones, and nothing here measures a production system. But the failure modes the literature describes in large models appear clearly in small ones: sensitivity to wording, preference for particular option letters, answers that change with the order of options, and stated confidences that are high whatever the answer. The fixes the literature proposes, reading probabilities instead of asking, averaging over orders, fitting a temperature, work at this scale too.",
 "The most useful single finding for practice is the coverage curve. Even when a model's overall accuracy is modest, its probability ranks its answers well enough that accepting only the most confident ones gives a much lower error rate. That is the case for decision models in one figure: the number is useful even when the answer is often wrong, provided it is computed rather than written, and checked on the data where it will be used.",
 "The test took under an hour on a laptop, with three open models and two public datasets, and the script is in the article's source. Anyone deploying a decision model can run the same three checks, wording, order and calibration, on their own questions before trusting a threshold."])
