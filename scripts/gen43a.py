# Note, part 1 (ground rules) and part 2 (formal languages) of article 3.07, run from gen43.py via exec().
SE = D['sensitivity']['avg']; LR = D['learn']['rows']

essay('A note before we start', 'A NOTE', [
 "What can a large language model compute, learn and guarantee, in principle? The question has a real literature now, mostly since 2020. It uses circuit complexity, formal languages, communication complexity, learning theory and statistics, and it has produced theorems, not just impressions. It has also produced a good deal of confusion, because results that sound alike rest on different assumptions, and a headline such as 'transformers cannot do X' is often true only for one idealization of a transformer.",
 "This survey sorts the results by what is actually proved and under which assumptions, and says where the proofs stop. Several earlier bitfilter articles touch the same ground, and this one links to them instead of repeating them. " + a('0.06', BF_AGENTS) + " covers the headline expressivity results (constant depth, failures of composition, chain of thought reaching P) and the empirical 'illusion of thinking' debate. " + a('0.09', BF_STORE) + " covers memorization capacity and compression, " + a('0.11', BF_ALT) + " the theory of state-space models, and " + a('1.04', BF_UNSOLVED) + " why deep learning generalizes as an open problem.",
 "Six small demonstrations go with it, all in numpy, all toys: sensitivity and learning parity, the rank of a softmax layer, the Good–Turing floor on hallucination, in-context regression as gradient descent, extrapolating a scaling law, and model collapse. Current to December 12, 2026."])
lines('Since 2019', [
 ('2019–2020', 'Pérez et al.: transformers with arbitrary precision are Turing complete. Hahn: hard attention cannot recognize parity or Dyck-2. Kaplan et al.: power-law scaling laws.'),
 ('2021–2022', 'RASP, a programming language for transformers. Hard attention sits in AC⁰. Chinchilla rebalances parameters and data. Transformers learn in context like least squares. SGD learns parities near the computational limit.'),
 ('2023', 'Log-precision transformers sit in uniform TC⁰. Chain of thought with polynomially many steps reaches exactly P. Representational strengths and limits via communication complexity. Calibrated models must hallucinate. The "mirage" critique of emergence.'),
 ('2024', 'Generation in the limit (Kleinberg and Mullainathan). Masked hard attention recognizes exactly the star-free languages. Sensitive functions are hard to learn. Model collapse in Nature, and the accumulation reply. Non-vacuous generalization bounds for LLMs.'),
 ('2025', 'Lower bounds on chain-of-thought length. Log-depth transformers recognize regular languages. Padding and looping reach exactly TC⁰ and NC. Why language models hallucinate: grading rewards guessing. Density and breadth in generation.'),
 ('2026', 'Kripke-style evaluation of generalization, finer lower bounds, and continued work on generation with breadth; much of the field moves from expressivity to learnability.')])

# Part 1
opener(1, 'Ground rules', 'FINE|PRINT', 'Every theorem about transformers is about an idealization.')
essay('Five knobs', 'FIVE|KNOBS', [
 "A theorem about 'transformers' fixes five things, often silently. The first is numeric precision: arbitrary (exact rationals), logarithmic in the input length (O(log n) bits, which is enough to index positions) or constant (a fixed number of bits, as on real hardware). The second is attention: unique hard attention (each position attends to exactly one other), averaging hard attention (ties are averaged), or ordinary softmax. The third is depth: constant, or growing with the input. The fourth is decoding: one forward pass, or a chain of thought of some length. The fifth is uniformity: whether one model must work for every input length, or a different model may be chosen for each length.",
 "Change any knob and the answer can change completely. With arbitrary precision and unbounded decoding a transformer is Turing complete. With constant precision and one pass it lives in AC⁰, a class that cannot even compute parity. The same architecture sits at both ends of the complexity hierarchy, depending on assumptions no practitioner would think of as architectural.",
 "So the first rule for reading this literature is to find the knobs. The " + a('survey by Strobl, Merrill, Weiss, Chiang and Angluin', SURVEY) + " (TACL 2024) is the standard map and tabulates results by exactly these choices. The second rule is that expressivity, what some setting of the weights can compute, says nothing yet about whether training will find that setting. Part 5 is about the gap."])
table('What each idealization can compute', ['Precision', 'Attention', 'Depth and decoding', 'Upper bound or class', 'Source'], [
 ['Arbitrary', 'Hard', 'Unbounded decoding', 'Turing complete', a('Pérez et al. 2019', PEREZ)],
 ['Constant', 'Softmax', 'Constant depth, one pass', 'AC⁰', a('Li et al. 2024', COT_LI)],
 ['Any', 'Unique hard', 'Constant, one pass', 'AC⁰ (not all of it)', a('Hao et al.', HAO) + '; ' + a('Barceló et al.', BARCELO)],
 ['Any', 'Averaging hard', 'Constant, one pass', 'Within TC⁰; includes MAJORITY', a('Hao et al.', HAO)],
 ['Logarithmic', 'Softmax', 'Constant, one pass', 'Uniform TC⁰', a('Merrill and Sabharwal', PARALLEL)],
 ['Logarithmic', 'Softmax', 'Depth Θ(log n)', 'Regular languages, graph connectivity', a('Merrill and Sabharwal 2025', LOGDEPTH)],
 ['Logarithmic', 'Softmax', 'Polynomial chain of thought', 'Exactly P', a('Merrill and Sabharwal', COT_MS)],
 ['Constant', 'Softmax', 'T chain-of-thought steps', 'Circuits of size T', a('Li et al. 2024', COT_LI)],
 ['Logarithmic', 'Averaging hard', 'Polynomial padding', 'Exactly FO-uniform TC⁰', a('Merrill and Sabharwal 2025', PADDING)]],
 'Simplified; each result carries further conditions (layer normalization variants, positional encodings, masking). "Within" is an upper bound, "exactly" a characterization.')
math('The circuit classes', [
 ('Inclusions', r'\mathsf{AC}^0 \subsetneq \mathsf{TC}^0 \subseteq \mathsf{NC}^1 \subseteq \mathsf{L} \subseteq \mathsf{NL} \subseteq \mathsf{P}'),
 ('AC⁰', r'\text{depth } O(1),\ \text{size } n^{O(1)},\ \text{AND, OR, NOT}'),
 ('TC⁰', r'\mathsf{AC}^0 \text{ plus MAJORITY gates}'),
 ('Parity', r'\mathsf{PARITY} \notin \mathsf{AC}^0'),
 ('What is open', r'\mathsf{TC}^0 \overset{?}{=} \mathsf{NC}^1, \qquad \mathsf{TC}^0 \overset{?}{=} \mathsf{P}')],
 'AC⁰ gates have unbounded fan-in. Parity lies outside AC⁰ (Furst, Saxe and Sipser 1984; Håstad 1987). Only the first inclusion is known to be strict. So "transformers cannot solve P-complete problems" holds only if TC⁰ ≠ P, which is believed but unproved; see ' + a('0.04', BF_ETH) + ' and ' + a('1.04', BF_UNSOLVED) + ' on why such separations are hard. Uniformity, which requires a simple algorithm to build the circuit for each length, is what links circuit classes to real models that use the same weights for every length.')
essay('Turing complete, with conditions', 'TURING', [
 "Pérez, Marinković and Barceló's " + a('On the Turing Completeness of Modern Neural Network Architectures', PEREZ) + " (2019; journal version 2021) showed that a transformer can simulate any Turing machine. Its decoding steps play the role of computation steps, and it writes its state into its own output. The result is often quoted as 'transformers are Turing complete', with the conditions dropped.",
 "The conditions are strong. The proof uses arbitrary-precision rational arithmetic, so that unboundedly long histories can be packed into numbers. It uses hard attention and specific positional encodings, and it decodes an unbounded number of steps. Take away arbitrary precision and the construction fails: a model with a fixed number of bits per value and a bounded context has finitely many states.",
 "The result is better read as a statement about chain of thought than about transformers. What makes the machine universal is the ability to write intermediate results and read them back, an unbounded tape. That is why the later, more realistic results in part 3 are about how long the chain must be, not whether the model is universal."])
essay('Precision is not a detail', 'PRECISION', [
 "Why should precision matter so much? With O(log n) bits, attention can compute averages over n positions accurately enough to count, so a softmax layer can implement a majority vote over its inputs, which is the defining gate of TC⁰. Merrill and Sabharwal's " + a('The Parallelism Tradeoff', PARALLEL) + " (TACL 2023) shows that the converse also holds: every log-precision transformer can be simulated by uniform TC⁰ circuits. " + a('A Logic for Expressing Log-Precision Transformers', LOGIC) + " (NeurIPS 2023) sharpens this to first-order logic with majority quantifiers.",
 "With constant precision the averages can no longer count, and " + a('Li, Liu, Zhou and Ma', COT_LI) + " (ICLR 2024) prove that constant-depth, constant-precision transformers sit in AC⁰, strictly below TC⁰. Real models run in 16-bit or 8-bit arithmetic, which is constant precision. But real inputs are also bounded in length, and at a fixed length every function is computable by some circuit, so asymptotic classes describe the trend as inputs grow, not any single model.",
 "The practical lesson is a warning about extrapolation. A model that appears to count or compare over contexts of a few thousand tokens may be relying on precision it does not have at a million tokens. Several empirical failures of long-context counting fit this pattern, though no one has shown that precision is their cause."])

# Part 2
opener(2, 'Formal languages', 'PARITY', 'What one pass of attention can recognize.')
essay('Sensitivity', 'HAHN', [
 "Michael Hahn's " + a('Theoretical Limitations of Self-Attention', HAHN) + " (TACL 2020) began the modern literature. For unique hard attention he proved that transformers cannot recognize PARITY (is the number of ones even?) or Dyck-2 (well-nested brackets of two kinds) on unbounded inputs. For soft attention he proved a subtler result. With bounded weights and Lipschitz layers, changing a single input symbol moves the output by only O(1/n). So the model cannot be both correct and confident on long inputs for functions where every symbol matters, and its cross-entropy on parity approaches chance.",
 "The key notion is sensitivity: how many input positions, when flipped, change the output. Parity is maximally sensitive (every bit matters), majority is moderately so, and most functions people care about are less. Chiang and Cholak's " + a('Overcoming a Theoretical Limitation of Self-Attention', CHIANG) + " (ACL 2022) then built a soft-attention transformer that does recognize parity exactly, with confidence that shrinks as inputs grow, which layer normalization can restore. So parity is expressible. Hahn's bound describes robustness, not impossibility.",
 "In 2024 Hahn and Rofin's " + a('Why Are Sensitive Functions Hard for Transformers?', SENSHARD) + " connected sensitivity to learning. Transformers computing highly sensitive functions occupy isolated, sharp points in parameter space, which biases training toward low-sensitivity solutions. That turns an expressivity curiosity into an explanation of an empirical fact: transformers struggle to learn parity even when it is expressible."])
math('Sensitivity, stated', [
 ('Average sensitivity', r'\mathrm{as}(f) = \mathbb{E}_{x \sim \{0,1\}^n} \bigl|\{\, i : f(x) \neq f(x^{\oplus i}) \,\}\bigr|'),
 ('Parity', r'\mathrm{as}(\mathsf{PARITY}_n) = n'),
 ('Majority', r'\mathrm{as}(\mathsf{MAJ}_n) = \Theta(\sqrt{n})'),
 ('Soft attention', r'\bigl|\, y(x) - y(x^{\oplus i}) \,\bigr| = O\!\left(\tfrac{1}{n}\right)')],
 'x<sup>⊕i</sup> is x with bit i flipped. The last line is Hahn\'s bound for bounded-weight soft-attention transformers with Lipschitz components, informally stated: one position moves the output by at most a constant over n.')
code('Demonstration: sensitivity and learning', f"""# scripts/demo43.py, section 1. Average sensitivity, computed exactly over
# all 2^16 inputs of length 16:

parity           {SE['parity']:6.2f}     every bit matters
majority         {SE['majority']:6.2f}     about sqrt(n)
first = last     {SE['first = last']:6.2f}     two bits matter
AND of all bits  {SE['AND of all bits']:6.4f}   almost never changes

# A one-hidden-layer network (128 ReLU units, Adam, 3,000 steps of 256
# random examples) trained on each length; test accuracy:

bits    parity   majority
""" + '\n'.join(f"{int(k):4d}    {v['parity']:6.3f}   {v['majority']:6.3f}" for k, v in sorted(LR.items(), key=lambda kv: int(kv[0]))),
 "Same network, same budget. Majority is learned perfectly at every length; parity degrades and reaches chance at 24 bits. This is an MLP, not a transformer, and the budget is arbitrary. The point is the shape: maximally sensitive functions are hard to learn by gradient descent even when they are easy to express.")
image('Learning parity', 'parity', 480, f"Test accuracy against input length (4 to 24 bits) for a small network trained with a fixed budget. Gray: majority, perfect throughout. White: parity, falling to {LR['24']['parity']:.0%} at 24 bits, the dashed chance line. A toy (scripts/demo43.py); Barak et al. explain why: for k-sparse parities, gradient methods need about n to the k steps ({a('Hidden Progress', HIDDENPAR)}).")
essay('Hard attention, exactly', 'STAR|FREE', [
 "Hard-attention models are crude, but they allow exact characterizations, which soft attention has so far resisted. Hao, Angluin and Frank's " + a('Formal Language Recognition by Hard Attention Transformers', HAO) + " (TACL 2022) proved that unique-hard-attention encoders recognize only languages in AC⁰, which recovers Hahn's parity and Dyck results, since those lie outside AC⁰. Averaging hard attention escapes AC⁰: it recognizes MAJORITY and Dyck-1.",
 "Barceló, Kozachinskiy, Lin and Podolskii's " + a('Logical Languages Accepted by Transformer Encoders with Hard Attention', BARCELO) + " (ICLR 2024) showed that unique hard attention does not even reach all of AC⁰, and identified a logic it does capture. Yang, Chiang and Angluin's " + a('Masked Hard-Attention Transformers Recognize Exactly the Star-Free Languages', STARFREE) + " (NeurIPS 2024) gave the first exact characterization. With strict causal masking and no position embeddings, these transformers are equivalent to linear temporal logic, which defines exactly the star-free regular languages.",
 "Star-free languages are the regular languages definable without iteration of groups. They include patterns like 'no b ever follows an a', and exclude anything that requires counting modulo a number, such as parity. The result gives a crisp, checkable boundary for a simplified transformer, and a tool for transferring decades of results about temporal logic."])
essay('Programs for transformers', 'RASP', [
 "Weiss, Goldberg and Yahav's " + a('Thinking Like Transformers', RASP) + " (ICML 2021) introduced RASP, a programming language whose primitives (select, aggregate, elementwise maps) correspond to attention and feed-forward layers. A RASP program can be compiled into transformer weights, so the language gives constructive upper estimates of what transformers can do and of how many layers they need. Writing a sorting or histogram program in RASP is a quick way to see why some tasks need several layers.",
 "Yang and Chiang's " + a('Counting Like Transformers', CRASP) + " (COLM 2024) defined C-RASP, a version with counting, and showed it equivalent to a temporal counting logic, K<sub>t</sub>[#]. Every formula compiles into a future-masked softmax transformer, which makes it the best-known lower bound on what such transformers can express with unbounded inputs. Between C-RASP below and uniform TC⁰ above lies the current uncertainty about soft attention.",
 "These languages have become working tools. Interpretability researchers use compiled RASP programs as ground truth for testing circuit-finding methods (see " + a('1.14', BF_INTERP) + "). Length-generalization research (part 5) uses a restricted RASP to predict which tasks will extrapolate."])
table('Selected languages and simplified models', ['Language', 'Unique hard attention', 'Averaging hard', 'Softmax, log precision', 'Fixed-size recurrence'], [
 ['Star-free patterns', 'Yes (masked)', 'Yes', 'Yes', 'Yes'],
 ['MAJORITY', 'No', 'Yes', 'Yes', 'Needs a counter'],
 ['Dyck-1 (one bracket type)', 'No', 'Yes', 'Yes', 'Needs a counter'],
 ['PARITY', 'No', 'Depends on further assumptions', 'Yes, but not robustly', 'Yes (two states)'],
 ['Permutation composition (S₅)', 'No', 'No unless TC⁰ = NC¹', 'No unless TC⁰ = NC¹', 'Yes, with the right recurrence']],
 'Simplified from the ' + a('Strobl et al. survey', SURVEY) + ' and the papers cited in this part. "No unless" marks results conditional on unproved separations. The recurrence column is covered in ' + a('0.11', BF_ALT) + ', where linear SSMs turn out to share the TC⁰ ceiling.')
