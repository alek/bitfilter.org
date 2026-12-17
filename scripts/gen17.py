# Article 1.05: decision models (typed judgments with probabilities), how they work and where they stop working.
import json, sys, os, importlib
sys.path.insert(0, os.path.dirname(__file__))
import helpers11 as h
importlib.reload(h)
from helpers11 import essay, image, table, lines, quote, shout, opener, sec, head
ROOT = '/Users/alek/apps/bitfilter-zine'
DD = json.load(open(f'{ROOT}/scripts/dec_data.json')) if os.path.exists(f'{ROOT}/scripts/dec_data.json') else {'models': {}}

def a(text, ref):
    if ref.startswith('http'): url = ref
    elif ref.startswith('10.'): url = f'https://doi.org/{ref}'
    else: url = f'https://arxiv.org/abs/{ref}'
    return f'<a href="{url}">{text}</a>'
n0 = lambda x: f'{x:,}'
pc = lambda x: f'{100 * x:.0f}%'
TS = lambda p: 'https://docs.typesafe.ai/' + p
TB = lambda p: 'https://typesafe.ai/blog/' + p

essay('A note before we start', 'A NOTE', [
 "A large language model is usually asked to write: an answer, an email, a program. But a growing share of what software asks of these models is not writing at all. It is judgment. Is this message a complaint? Which of these forty categories does this filing belong to? Is this answer supported by that document? How severe is this bug, on a scale of one to five? Each of these has a small, fixed set of possible answers, and what the program needs is one of them, with some idea of how sure to be.",
 "Models built for that job, which we call decision models in this article, return a typed answer and a probability instead of text. Some are old: spam filters, sentiment classifiers, the cross-encoders that rerank search results. Some are new: reward models and verifiers trained to judge other models, language models used as judges, and products like TypeSafe's Jev, which is sold as a model that never writes a word. Since 2024 they have become a layer of their own in AI systems.",
 "This article explains how they turn a context into a probability, why that works as well as it does, and where it stops working, in theory and in practice. We also ran our own test of small open models on yes-or-no and multiple-choice decisions."],
 "Sources are linked throughout; arXiv identifiers were checked against arXiv and DOIs against Crossref. TypeSafe's claims are quoted from its documentation and blog as of November 9, 2026. TypeSafe prefers to call Jev a “System One model” and says “Jev makes judgments, code makes decisions”; we use “decision model” for the whole class.")

# Part 1
opener(1, 'The situation', 'THE|SITUA|TION', 'Software needs judgments, not prose.')
lines('A short history', [
 ('1950', 'Brier proposes a score for probability forecasts: the squared distance between the forecast and what happened.'),
 ('1952', 'Bradley and Terry model paired comparisons. Every modern reward model is trained with their formula.'),
 ('1970', 'Chow shows that with true probabilities, the best rule for when to abstain is a threshold.'),
 ('2017', 'Guo and colleagues find modern neural networks overconfident, and fix most of it with a single temperature.'),
 ('2019–20', 'Cross-encoders (BERT, monoT5) become the standard way to judge whether a passage answers a query.'),
 ('2022–23', 'Reward models make RLHF work. GPT-4 is used as a judge of other models, with 85% agreement with people.'),
 ('2024', 'Generative verifiers, RewardBench, ModernBERT, JudgeBench. Papers show the limits of judges and of one forward pass.'),
 ('2025–26', 'Reasoning reward models; RLCR builds calibration into the reward. TypeSafe releases Jev, a model that only returns typed answers.')])
essay('What a decision model is', 'DEFINITION', [
 "A decision model takes a context, which TypeSafe calls the state, and a question with a closed answer space, and returns a probability distribution over that space. The answer space can be two outcomes (yes or no), a list of options (choose one), or ordered levels (a score). The output is never free text. A program can branch on it, threshold it, sum it, store it and test it, because it has a type.",
 "The definition covers a wide range of systems. A fine-tuned sentiment classifier is one. So is a cross-encoder that scores how relevant a passage is to a query, a reward model that says which of two answers a person would prefer, a verifier that says whether a math solution is right, and a frontier language model asked to answer “Yes” or “No” with its next-token probability read off. What they share is the shape of the interface, and that shape turns out to matter more than the architecture behind it.",
 "The contrast is with generation. A generative model asked the same question writes an answer, which a program must then parse, and whose confidence, if any, is a number the model wrote rather than a quantity it computed. A decision model's probability comes out of the same computation as its answer. That is the whole case for the class, and most of its limits follow from the same fact."])
essay('Three reasons for the shift', 'REASONS', [
 "The first reason is cost. A judgment read off a model's output distribution needs one pass over the context and, at most, one output token. A generated answer with reasoning needs hundreds or thousands of output tokens, each a separate pass through the model. The difference is one to three orders of magnitude in time and price, and it compounds when a program asks dozens of questions about the same document.",
 "The second is composition. A probability can be combined with other probabilities, compared with a threshold chosen for the cost of an error, and passed to a classical model as a feature. Text cannot. Calibrated probabilities make machine judgments programmable in the ordinary sense: code owns the control flow, and the model supplies the parts that need understanding.",
 "The third is evidence. Since 2023 a run of studies has found that for judgments, as opposed to calculation, asking a model to think out loud adds little. Zayne Sprague and colleagues' " + a('meta-analysis', '2409.12183') + " found that on MMLU, “directly generating the answer without CoT leads to almost identical accuracy as CoT unless the question or model's response contains an equals sign.” If thinking does not help, a single pass is the efficient way to decide."])
table('The family', ['Kind', 'Output', 'Examples'], [
 ['Fine-tuned classifier', 'Softmax over labels', 'BERT, ModernBERT, DeBERTa, SetFit'],
 ['Cross-encoder', 'Relevance probability', 'monoT5, bge-reranker, Qwen3-Reranker'],
 ['Zero-shot NLI', 'Entailment probability', 'BART-MNLI, DeBERTa-NLI'],
 ['Safety classifier', 'p(“unsafe”)', 'Llama Guard, ShieldGemma'],
 ['Reward model', 'Scalar; σ(rA − rB) is a preference probability', 'InstructGPT RM, Skywork-Reward-V2'],
 ['Generative verifier', 'p(“Yes”) after optional reasoning', 'GenRM, process reward models'],
 ['LLM as judge', 'A score or a choice, sampled or read off', 'MT-Bench judge, Prometheus 2, J1'],
 ['System One model', 'Typed distribution: yes/no, choice, score', 'TypeSafe Jev']],
 'Examples are discussed in Parts 2 to 6, with links.')

# Part 2
opener(2, 'Reading the answer', 'READING|THE|ANSWER', 'How a context becomes a probability.')
essay('One forward pass', 'FORWARDPASS', [
 "A language model reads a context and outputs a probability for every token in its vocabulary as the next one. If the question's answers are short and distinct, say “Yes” and “No”, the probabilities of those tokens, renormalized so they sum to one, are a decision. This needs one forward pass over the context. Nothing is generated, so nothing has to be parsed, and the probability is a by-product of the computation rather than a claim the model makes about itself.",
 "The idea is older than chat models. Timo Schick and Hinrich Schütze's " + a('PET', '2001.07676') + " (2020) turned classification into a cloze test, “It was ___”, and read the label from which word the model preferred. Rodrigo Nogueira and colleagues' " + a('monoT5', '2003.06713') + " (2020) trained T5 to output “true” or “false” for a query and a document and used the softmax over those two words as the relevance score. Llama Guard, ShieldGemma, GenRM and the Qwen3 reranker all do the same thing at larger scale.",
 "Jennifer Hu and Roger Levy " + a('showed', '2305.13264') + " in 2023 that this direct readout is a better measurement than asking. When a model was asked whether a sentence was grammatical, its answers were less consistent with what it had learned than the probabilities it assigned to the sentences themselves: “LLMs' metalinguistic judgments are inferior to quantities directly derived from representations.” The logits know more than the model will say."])
essay('Biased priors', 'MARGINALS', [
 "The raw probabilities are biased in predictable ways. Tony Zhao and colleagues found in " + a('Calibrate Before Use', '2102.09690') + " (2021) that GPT-3's few-shot accuracy swung “from near chance to near state-of-the-art” with the format and order of the examples, because the model favored labels that were frequent, recent or common in its training text. Ari Holtzman and colleagues named a related problem " + a('surface form competition', '2104.08315') + ": the probability of the right answer is split among its synonyms.",
 "The fixes share one idea: estimate the model's prior over the labels and divide it out. Contextual calibration feeds the model a content-free input such as “N/A” and rescales so that it maps to uniform. " + a('Domain-context calibration', '2305.19148') + " uses random words from the task's own domain, with gains of up to 37 points of macro-F1. " + a('Batch calibration', '2309.17249') + " uses the average prediction over the test inputs themselves. PMI scoring and Sewon Min's " + a('noisy channel', '2108.04106') + " method, which scores p(input | label), remove the prior analytically.",
 "Zhongtao Jiang and colleagues gave the unifying " + a('explanation', '2310.10266') + ": the instability is label shift. The model's p(input | label) is fine; its p(label) is off. Correcting the marginal recovers up to 27 points. The same structure explains position bias in judges and option bias in multiple choice, and the same fix, estimate the prior and divide it out, works there too."])
essay('Option order', 'SELECTION', [
 "Multiple choice adds its own prior. Chujie Zheng and colleagues tested 20 models and found a " + a('selection bias', '2309.03882') + " toward particular option letters, which came mostly from the letters themselves: the model puts prior mass on “A”. Moving the correct answers to position A raised llama-30b by 15.2 points, past gpt-3.5-turbo. Their method, PriDe, estimates the prior by permuting the options on a few test questions and divides it out, without labels.",
 "Instruction tuning complicates the readout. Xinpeng Wang and colleagues found that for chat models the " + a('first-token answer', '2402.14499') + " disagreed with the answer the model then wrote more than 60% of the time, because the model starts with “Sure” or a refusal. In a " + a('follow-up', '2404.08382') + " the written answer was more robust to reordering than even debiased first-token probabilities. A probability readout is only as good as the control over where the answer appears.",
 "That is a practical lesson for every system in this article. Reading the answer off the distribution works when the model has been trained, or forced, to put the answer in a known place. The constrained decoding engines discussed next exist partly to make sure it does."])
essay('Constrained decoding', 'GRAMMARS', [
 "Structured-output engines mask the model's logits at each step so that only tokens allowed by a grammar can be chosen. Brandon Willard and Rémi Louf's " + a('Outlines', '2307.09702') + " precomputes, for each state of a finite automaton, which vocabulary tokens are valid, so masking is a lookup. " + a('XGrammar', '2411.15100') + " (2024) splits the vocabulary into tokens whose validity can be precomputed and those that must be checked against a stack at run time, and reports up to a hundredfold speed-up over earlier engines.",
 "For a decision with single-token labels, constrained decoding is exact. Renormalizing the probabilities over the allowed first tokens is the conditional distribution over labels. For longer outputs it is not. Kanghee Park and colleagues proved that greedy grammar-constrained decoding " + a('can distort', '2405.21047') + " the model's distribution: the output is grammatical but not sampled in proportion to the model's own probabilities. A JSON object filled in field by field is not the model's joint judgment of the fields.",
 "Forcing the answer immediately also has a cost when the task needs reasoning. Zhi Rui Tam and colleagues found “a significant decline in LLMs reasoning abilities under " + a('format restrictions', '2408.02442') + "”, worst under strict JSON modes and on math. On classification the restrictions cost little. That matches the CoT evidence: one pass is enough for judgments and not for calculation."])
essay('Encoders and cross-encoders', 'ENCODERS', [
 "The oldest decision models are encoders. A bidirectional encoder reads the whole input at once, every token attending in both directions, and a small head on top outputs a softmax over labels. A cross-encoder concatenates two texts, a query and a passage or a premise and a hypothesis, so attention can compare them token by token. Rodrigo Nogueira and Kyunghyun Cho's " + a('BERT reranker', '1901.04085') + " of 2019 is the template; ColBERT's " + a('late interaction', '2004.12832') + " trades some of that comparison for precomputed document vectors.",
 "Encoders had a revival after 2024. " + a('ModernBERT', '2412.13663') + " brought an 8,192-token context, modern attention and 2 trillion training tokens to a 149- or 395-million-parameter model. Orion Weller and colleagues' " + a('Ettin', '2507.11412') + " suite trained matched encoders and decoders from 17 million to 1 billion parameters on the same data with the same recipe, and found that “a 400M encoder outperforms a 1B decoder on MNLI.” For classification, seeing the whole input at once is worth more than size.",
 "Zero-shot classification with encoders uses natural language inference. Wenpeng Yin and colleagues' " + a('entailment approach', '1909.00161') + " turns any label into a hypothesis, “This text is about sports”, and reads the probability of entailment. Because NLI teaches a general function, does A support B, any label that can be written as a sentence becomes a yes-or-no decision. It is the same move that TypeSafe's Noul makes with a question."])

# Part 3
opener(3, 'Why it works', 'WHY IT|WORKS', 'Pretraining, linear structure, and the evidence for small models.')
essay('The decision is already there', 'REPRESENTATION', [
 "The deepest reason decision models work is that the information they need is already computed. A model pretrained to predict text must, to predict well, represent whether a statement is true, whether a review is positive, whether a passage answers a question. Amos Azaria and Tom Mitchell found that a classifier on a model's hidden activations " + a('predicted', '2304.13734') + " whether a statement was true with 71 to 83% accuracy, better than the probability the model gave the sentence.",
 "Samuel Marks and Max Tegmark's " + a('Geometry of Truth', '2310.06824') + " (2023) showed that at scale truth is represented along a linear direction, that simple difference-of-means probes generalize across datasets, and that moving activations along the direction flips the model's behavior. If a judgment is a linear function of the residual stream, then a decision head, a token readout or a trained probe can read it out in one pass. Jannik Kossen and colleagues' " + a('semantic entropy probes', '2406.15927') + " read even the model's uncertainty from a single generation's hidden states.",
 "That is also why a decision model can be small relative to what it knows, or large and fast. The work is in the representation; the decision is a projection. TypeSafe describes Jev as trained from a pretrained language model with a different post-training objective, which is consistent with this picture, though it does not disclose the architecture."])
essay('Small models still win', 'SPECIALISTS', [
 "If the judgment is a projection of a good representation, a small model trained on the right labels should do as well as a large one prompted. The evidence since 2023 says it often does better. Martin Bucher and Marco Martini compared GPT-3.5, GPT-4 and Claude Opus zero-shot with fine-tuned BERT-style models on sentiment, stance, emotion and party position: “smaller, fine-tuned LLMs (still) consistently and significantly " + a('outperform', '2406.08660') + " larger, zero-shot prompted models.” Aleksandra Edwards and Jose Camacho-Collados found the " + a('same', '2403.17661') + " across 16 datasets.",
 "Distillation shows the same thing from the other side. MiniCheck, a 770-million-parameter " + a('fact checker', '2404.10774') + " trained on hard negatives synthesized by GPT-4, matches GPT-4 at checking whether a claim is supported by a document “for 400x lower cost.” RankGPT's authors " + a('distilled', '2304.09542') + " GPT-4's reranking into a 440-million-parameter model that beat a 3-billion-parameter supervised one. Skywork-Reward-V2's " + a('reward models', '2507.01352') + ", 0.6 to 8 billion parameters, were state of the art on seven reward-model benchmarks and “outperform generative reward models.”",
 "The pattern is that a decision can be learned from a better system's decisions, once, and then made cheaply forever. What the small model cannot do is generalize as far. A study of fine-tuned judges found that they beat GPT-4 in domain but " + a('fell behind', '2403.02839') + " out of it, because “the fine-tuned judge model inherently operates as a task-specific classifier.”"])
essay('When thinking helps', 'DELIBERATION', [
 "Chain of thought helps where a problem needs serial computation, and Part 7 explains why. On judgments it mostly does not. Sprague and colleagues' meta-analysis of over 100 papers found gains “primarily on math and symbolic reasoning” and concluded that “CoT can be applied selectively, maintaining performance while saving inference costs.” Ryan Liu and colleagues found tasks where it " + a('hurts', '2410.21333') + ", by up to 36.3 points for o1-preview against GPT-4o, on tasks where deliberation also makes people worse.",
 "Reasoning models also overthink. Xingyu Chen and colleagues documented " + a('o1-like models', '2412.21187') + " spending hundreds of tokens on “2+3”, and Aryo Pradipta Gema and colleagues found tasks with " + a('inverse scaling', '2507.14417') + " in test-time compute, where longer reasoning lowers accuracy as models “shift from reasonable priors to spurious correlations.”",
 "The design that follows is a cascade. Decide in one pass by default; when the decision's own probability says it is uncertain, escalate to a reasoning model or a person. FrugalGPT's " + a('cascade', '2305.05176') + " matched GPT-4 with up to 98% lower cost; RouteLLM's " + a('router', '2406.18665') + " cut cost by more than half; TypeSafe's " + a('cascade cookbook', TS('cookbooks/sde_cascade.md')) + " reports 96.5% accuracy on a calendar-planning task by escalating the 13% of answers Jev flagged, at a quarter of the reasoning model's price."])
essay('Why it is fast', 'LATENCY', [
 "Transformer inference has two phases. Prefill reads the context in parallel; it is bound by arithmetic and fast per token. Decode produces output one token at a time, each a full pass through the model; it is bound by memory bandwidth and slow per token. A decision is almost all prefill and one token of decode. A reasoning trace of 500 tokens adds 500 serial steps, typically ten to a hundred times the latency.",
 "Many questions about the same context cost little more than one. Serving systems keep the attention state of a shared prefix and reuse it: vLLM's " + a('paged attention', '2309.06180') + ", SGLang's " + a('RadixAttention', '2312.07104') + " with up to 6.4 times the throughput, " + a('Prompt Cache', '2311.04934') + " with an eightfold faster first token on GPU. " + a('Hydragen', '2402.05099') + " computes attention over a shared prefix once for the whole batch, for up to 32 times the throughput.",
 "TypeSafe measured the effect on its own API: 13 questions about a 54,000-character article, asked in one request, cost $0.000497 and took 0.24 seconds; asked as 13 separate calls one after another, they cost 12.2 times as much and took 11.8 times as long, and the " + a('answers agreed', TS('cookbooks/parallel_questions.md')) + " to within 0.004. The page notes that firing the calls concurrently would shrink the time gap. The cost gap is the context, read once instead of thirteen times."])

# Part 4
opener(4, 'Calibration', 'CALIBRA|TION', 'What a probability is worth, and how training changes it.')
essay('What calibration means', 'CALIBRATED', [
 "A model is calibrated if, among all the cases where it says 0.8, the answer is right 80% of the time. Calibration is not accuracy. A model that says 0.5 on every coin flip is perfectly calibrated and useless. What makes probabilities valuable is calibration together with sharpness: being calibrated while also often saying something close to 0 or 1. Dean Foster and Rakesh Vohra showed in 1998 that a forecaster can be " + a('calibrated', '10.1093/biomet/85.2.379') + " against any sequence, even an adversarial one, which is why calibration alone carries no information about skill.",
 "Calibration is usually measured as expected calibration error, ECE: sort predictions into bins by confidence, and average the gap between confidence and accuracy in each bin. It is a convenient number and a flawed one. Jarosław Błasiok and colleagues showed that binned ECE is " + a('discontinuous', '2211.16886') + " and not a consistent measure of distance from calibration, and proposed smooth alternatives. Small ECE differences between models should not be over-read.",
 "Scoring rules reward calibration directly. The Brier score, the squared error of a probability, and the log score are proper: a forecaster maximizes their expected score by reporting their true belief. Tilmann Gneiting and Adrian Raftery's " + a('review', '10.1198/016214506000001437') + " is the standard reference. Training a model with log loss, as pretraining does, is training it with a proper scoring rule."])
essay('Why pretraining calibrates', 'PRETRAINING', [
 "Next-token prediction is trained with log loss, which is proper. A model that minimizes it on its training distribution has no incentive to be over- or underconfident there. Błasiok, Gopalan, Hu and Nakkiran made this precise: minimizing a proper loss over a model family yields calibration exactly when the model is " + a('locally optimal', '2305.18764') + ", when no small post-processing of its outputs would lower the loss. That is why pretrained networks are calibrated in distribution, and why anything that moves a model away from loss minimization can break it.",
 "Anthropic's Saurav Kadavath and colleagues found that large pretrained models are " + a('well calibrated', '2207.05221') + " on multiple-choice and true-or-false questions “when they are provided in the right format”, and that asking a model whether its own proposed answer is true, P(True), gives a usable confidence. Classifiers fine-tuned with cross-entropy inherit the property: Shrey Desai and Greg Durrett found fine-tuned BERT and RoBERTa " + a('calibrated in domain', '2003.07892') + " out of the box.",
 "Chuan Guo and colleagues' " + a('2017 paper', '1706.04599') + " found the exception. Deep image classifiers trained to high accuracy were overconfident, and the fix was a single parameter: divide the logits by a temperature fitted on held-out data. Temperature scaling does not change which answer wins, only how sure the model is, so accuracy is untouched. It is still the first thing to try."])
essay('What alignment does', 'ALIGNMENT', [
 "Reinforcement learning from human feedback optimizes a reward, not a log loss. It sharpens the model's distribution toward answers people prefer, and the probabilities stop meaning what they did. The GPT-4 technical report " + a('showed', '2303.08774') + " the effect on an MMLU subset: the pretrained model's calibration plot lay on the diagonal, the post-trained model's did not. Chiwei Zhu and colleagues tracked calibration through " + a('alignment', '2311.13240') + " and found the same.",
 "Part of the cause is the reward model. Jixuan Leng and colleagues found that reward models “exhibit inherent biases towards " + a('high-confidence', '2410.09724') + " scores regardless of the actual quality of responses,” so policies trained on them learn to sound sure. Kaitlyn Zhou and colleagues found deployed models rarely express uncertainty, and when they do, " + a('47% of confident answers', '2401.06730') + " are wrong. Reasoning models trained with right-or-wrong rewards have a further incentive to guess, since a guess is never worse than an abstention.",
 "The decision-model response is to put calibration back into the objective. Mehul Damani and colleagues' " + a('RLCR', '2507.16806') + " (2025) adds a Brier score on the model's stated confidence to the correctness reward, and proves that any bounded proper scoring rule in the reward gives optima that are both accurate and calibrated: “While ordinary RL hurts calibration, RLCR improves it.” TypeSafe's RLCD, reinforcement learning for calibrated decisions, is described in the " + a('same spirit', TS('introduction/machine-learning-primer.md')) + ", though its objective is not published."])
essay('Saying it versus computing it', 'VERBALIZED', [
 "One way around broken token probabilities is to ask the model for a number. Katherine Tian and colleagues found that for RLHF models, " + a('verbalized confidence', '2305.14975') + " was better calibrated than token probabilities, “often reducing the expected calibration error by a relative 50%.” Stephanie Lin and colleagues had " + a('fine-tuned', '2205.14334') + " GPT-3 to say “90% confidence” and found the stated numbers well calibrated.",
 "Others found the opposite. Miao Xiong and colleagues found " + a('verbalized confidence overconfident', '2306.13063') + ", “potentially imitating human patterns of expressing confidence”, with values clustering at the top of the scale. For reasoning models the literature is split: Dongkeun Yoon and colleagues found them " + a('better calibrated', '2505.14489') + " than their non-reasoning counterparts in 33 of 36 settings; Zhiting Mei and colleagues found them " + a('overconfident', '2506.18183') + ", more so with deeper reasoning.",
 "The difference that matters is what kind of quantity the number is. A token probability is computed; a verbalized confidence is generated, and is subject to everything that shapes generation, including the reward model's taste for confident language. Sanyam Kapoor and colleagues found that prompting alone cannot fix this, but that " + a('a thousand graded examples', '2406.08391') + " of right and wrong answers, used to fine-tune the model, give uncertainty estimates that generalize. Part 11 tests both kinds of number on small models."])
essay('Why calibration makes decisions programmable', 'PROGRAMMABLE', [
 "Decision theory says what to do with a calibrated probability. If acting on a wrong yes costs c_FP and missing a true yes costs c_FN, the action that minimizes expected cost is to act exactly when p is greater than c_FP / (c_FP + c_FN). The threshold depends only on the costs, so it can be set by the people who know them and changed without touching the model. C. K. Chow showed in " + a('1970', '10.1109/TIT.1970.1054406') + " that adding an option to abstain gives a second threshold, and a whole curve of error against coverage.",
 "Yonatan Geifman and Ran El-Yaniv turned that curve into a guarantee: choose the confidence threshold so that the error among the cases the model accepts is " + a('below a target', '1705.08500') + " with high probability, and hand the rest on. Conformal prediction goes further, turning any score into sets of answers with a " + a('finite-sample guarantee', '2107.07511') + " of containing the right one, for any model, if future cases resemble the calibration cases. Christopher Mohri and Tatsunori Hashimoto used it to give language model output " + a('80 to 90% correctness guarantees', '2402.10978') + ".",
 "None of this works with text. A program cannot threshold an essay. The practical value of a decision model is that it turns a judgment into a quantity to which a century of statistics already applies. The value lasts only as long as the probabilities are calibrated on the cases at hand, which is the subject of Part 8."])
table('Calibration methods', ['Method', 'How', 'Cost'], [
 ['Temperature scaling', 'One scalar on the logits, fitted on held-out data', 'Negligible; needs labels'],
 ['Contextual / batch calibration', 'Estimate the label prior and divide it out', 'Negligible; no labels'],
 ['Adaptive temperature', 'Per-token temperature from features (' + a('ATS', '2409.19817') + ')', 'Small model'],
 ['Thermometer', 'Predict the temperature for a new task (' + a('paper', '2403.08819') + ')', 'Trained across tasks'],
 ['Verbalized confidence', 'Ask for a number', 'Generation; often overconfident'],
 ['Semantic entropy', 'Sample answers, cluster by meaning (' + a('Nature', '10.1038/s41586-024-07421-0') + ')', '5–10 extra samples'],
 ['Fine-tuned uncertainty', 'Train on graded right/wrong answers', '≈1,000 labels'],
 ['Proper score in the reward', 'RLCR; reportedly RLCD', 'Training time']])

# Parts 5-10
exec(open(f'{ROOT}/scripts/gen17b.py').read())
# Part 11: our test
exec(open(f'{ROOT}/scripts/gen17_test.py').read())

# Part 12
opener(12, 'What follows', 'WHAT|FOLLOWS', 'Rules of thumb, a glossary and a reading list.')
lines('Rules that follow from the evidence', [
 ('Ask narrow questions', 'One judgment per question. Broad questions hide several decisions behind one probability.'),
 ('Read, do not ask', 'Prefer a computed distribution to a written confidence; control where the answer appears.'),
 ('Divide out the prior', 'Permute options, average both orders, calibrate on content-free input.'),
 ('Threshold on costs', 'Act when p exceeds c_FP / (c_FP + c_FN); give the uncertain band its own path.'),
 ('Calibrate on your data', 'Every calibration result is local to a distribution. Measure it where you use it.'),
 ('Escalate, do not think', 'One pass by default; a reasoning model or a person for the uncertain cases.'),
 ('Never optimize against it', 'A judge used as a target stops being a judge. Keep evaluation and training separate.'),
 ('Keep inputs clean', 'Untrusted text in the state can move the answer. Treat it as an attack surface.')])
essay('What a decision model is for', 'ASSESSMENT', [
 "The evidence of the past three years supports a clear view. For judgments that a knowledgeable person could make quickly, a single pass of a well-trained model is as accurate as reasoning at a fraction of the cost, and its probability, if it is calibrated, makes it a component that ordinary software can use. That covers a large share of what businesses actually ask language models to do: classify, route, screen, extract, check, rank.",
 "The limits are as clear. A single pass cannot do serial computation, so counting, arithmetic, state tracking and multi-step logic belong in code or in a reasoning model. Calibration is a property of a distribution and breaks when the distribution shifts. Judges have biases that can be measured and partly removed, and attackers who can write into the input can exploit what remains. And any judgment that becomes an optimization target becomes a weaker judgment.",
 "Decision models are not a new kind of intelligence. They are an old idea, the classifier with a calibrated output, made general by pretraining. What is new is that one model can now be asked an arbitrary question in plain language and answer with a number that means something. The work ahead is mostly in measuring when that number means what it says."])
shout('Closing', 'DECISION|MODELS', loud=True)
lines('Glossary', [
 ('Calibration', 'Among cases given probability p, the answer is right about p of the time.'), ('ECE', 'Expected calibration error: the average gap between confidence and accuracy over bins.'),
 ('Brier score', 'Mean squared error of a probability. A proper scoring rule.'), ('Proper scoring rule', 'A score maximized in expectation by reporting one\'s true belief.'),
 ('Temperature scaling', 'Dividing logits by one fitted constant to fix over- or underconfidence.'), ('Cross-encoder', 'A model that reads two texts together and outputs one score.'),
 ('Bradley–Terry', 'P(A beats B) = σ(rA − rB). The loss behind reward models.'), ('Reward model', 'A model that scores outputs to train another model.'),
 ('Verifier', 'A model that judges whether an answer is correct.'), ('Selective prediction', 'Answering only above a confidence threshold, abstaining otherwise.'),
 ('Conformal prediction', 'Prediction sets with a coverage guarantee under exchangeability.'), ('TC⁰', 'Problems solvable by constant-depth threshold circuits; the class of one transformer pass.'),
 ('Reward hacking', 'Optimizing a proxy so hard that the true objective falls.'), ('Noul, Choice, Score', 'TypeSafe\'s yes/no, one-of-n and ordered-level questions.')])
lines('Reading list: mechanisms', [
 ('Readout', a('PET', '2001.07676') + '. ' + a('monoT5', '2003.06713') + '. ' + a('Hu and Levy', '2305.13264') + '. ' + a('Calibrate Before Use', '2102.09690') + '. ' + a('Generative calibration', '2310.10266') + '. ' + a('PriDe', '2309.03882')),
 ('Encoders', a('ModernBERT', '2412.13663') + '. ' + a('Ettin', '2507.11412') + '. ' + a('Entailment zero-shot', '1909.00161') + '. ' + a('SetFit', '2209.11055') + '. ' + a('MiniCheck', '2404.10774')),
 ('Calibration', a('Guo et al.', '1706.04599') + '. ' + a('Kadavath et al.', '2207.05221') + '. ' + a('Just ask', '2305.14975') + '. ' + a('Taught to know', '2406.08391') + '. ' + a('RLCR', '2507.16806')),
 ('Speed', a('SGLang', '2312.07104') + '. ' + a('Hydragen', '2402.05099') + '. ' + a('XGrammar', '2411.15100') + '. ' + a('To CoT or not', '2409.12183'))])
lines('Reading list: limits', [
 ('One pass', a('Parallelism tradeoff', '10.1162/tacl_a_00562') + '. ' + a('CoT expressivity', '2310.07923') + '. ' + a('Serial problems', '2402.12875') + '. ' + a('State-space models', '2404.08819')),
 ('Calibration', a('Must hallucinate', '2311.14648') + '. ' + a('Why models hallucinate', '2509.04664') + '. ' + a('Multicalibration', '1711.08513') + '. ' + a('Dataset shift', '1906.02530')),
 ('Judges', a('MT-Bench', '2306.05685') + '. ' + a('Not fair evaluators', '2305.17926') + '. ' + a('Null models', '2410.07137') + '. ' + a('One token', '2507.08794') + '. ' + a('JudgeBench', '2410.12784')),
 ('Goodhart', a('Overoptimization', '2210.10760') + '. ' + a('Ensembles', '2312.09244') + '. ' + a('Resampling limits', '2411.17501') + '. ' + a('Twice the data', '2410.13341'))])
h.part = None
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 1.05, November 9, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written for this article from the papers and documentation linked throughout. arXiv identifiers were checked against arXiv and DOIs against Crossref. TypeSafe material is quoted from docs.typesafe.ai and typesafe.ai as of November 9, 2026; TypeSafe did not review the article.</dd>
    <dt>Data</dt><dd>Decision test run locally on open weights from the Qwen2.5 family, on BoolQ and ARC-Challenge (dec17.py, in the article's source).</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('1.05', 'November 9, 2026', 'Decision models with typed, probabilistic answers', 'Decision models since 2024: how language models become calibrated classifiers, judges, verifiers and System One models like Jev, why a single forward pass is enough for most judgments, and the limits of calibration, judges and reward models, with our own tests',
 'Article 1.05 of bitfilter: decision models that return typed answers with probabilities, from token readouts and cross-encoders to reward models, LLM judges and TypeSafe\'s Jev; why they work, and their limits.',
 'DECISION|MODELS', 'A spread of bars of different heights narrowing into a single bright bar, beside a threshold line.', body)
os.makedirs(f'{ROOT}/issues/1/articles/05', exist_ok=True)
open(f'{ROOT}/issues/1/articles/05/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
