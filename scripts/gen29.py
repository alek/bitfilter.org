# Article 2.05: sparse autoencoders for language-model interpretability, from Cunningham et al. (2023) to November 2026.
import json, sys, os, importlib
sys.path.insert(0, os.path.dirname(__file__))
import helpers11 as h
importlib.reload(h)
from helpers11 import essay, image, table, lines, quote, shout, opener, sec, head
ROOT = '/Users/alek/apps/bitfilter-zine'

def a(text, ref):
    if ref.startswith('http') or ref.startswith('/'): url = ref
    elif ref.startswith('10.'): url = f'https://doi.org/{ref}'
    else: url = f'https://arxiv.org/abs/{ref}'
    return f'<a href="{url}">{text}</a>'
n0 = lambda x: f'{x:,}'
pc = lambda x: f'{100 * x:.0f}%'
TC = 'https://transformer-circuits.pub'
CUNNINGHAM = '2309.08600'
TOYS = '2209.10652'
TOWARD = TC + '/2023/monosemantic-features/index.html'
SCALING = TC + '/2024/scaling-monosemanticity/index.html'
MAPPING = 'https://www.anthropic.com/research/mapping-mind-language-model'
GOLDEN = 'https://www.anthropic.com/research/golden-gate-claude'
SHARKEY22 = 'https://www.alignmentforum.org/posts/z6QQJbtpkEAX3Aojj/interim-research-report-taking-features-out-of-superposition'
GSCOPE_BLOG = 'https://deepmind.google/discover/blog/gemma-scope-helping-the-safety-community-shed-light-on-the-inner-workings-of-language-models/'
GSCOPE2 = 'https://deepmind.google/blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior'
SAELENS = 'https://github.com/decoderesearch/SAELens'
NEURONPEDIA = 'https://www.neuronpedia.org'
SPARSIFY = 'https://github.com/EleutherAI/sparsify'
XCODER = TC + '/2024/crosscoders/index.html'
XDIFF = TC + '/2025/crosscoder-diffing-update/index.html'
CT = TC + '/2025/attribution-graphs/methods.html'
BIO = TC + '/2025/attribution-graphs/biology.html'
CT_OSS = 'https://www.anthropic.com/research/open-source-circuit-tracing'
CT_GH = 'https://github.com/safety-research/circuit-tracer'
QK = TC + '/2025/attention-qk/index.html'
ART03 = '/issues/0/articles/03/'

essay('A note before we start', 'A NOTE', [
 "A trained language model computes with vectors of numbers that no one designed. Its individual neurons rarely mean one thing; most respond to many unrelated inputs. In September 2023 a group of independent researchers posted a paper called " + a('Sparse Autoencoders Find Highly Interpretable Features in Language Models', CUNNINGHAM) + ". It proposed a fix: learn a much larger set of directions in which only a few are active at a time, and read those instead of neurons.",
 "Within a year the method had been scaled to frontier models by Anthropic, OpenAI and Google DeepMind, released in open suites covering every layer of several models, and turned into tools for tracing circuits. Within two years it was also the subject of a backlash: benchmarks where simple baselines won, a lab deprioritizing it, and papers showing that the features depend on random seeds and appear even in untrained networks.",
 "This article follows that line from the 2023 paper to November 2026: the idea, the scaling, the architectures, the circuits built from it, how it is measured, what goes wrong, the debate about whether it is useful, the places it worked, and what is replacing it. We also trained sparse autoencoders ourselves, on the same small model the 2023 paper used, to test some of the claims."],
 "Papers checked against arXiv and their original pages. Results from companies and labs are reported as their claims. Our earlier " + a('article 0.03', ART03) + " covers mechanistic interpretability in general. Current to November 12, 2026.")

# Part 1
opener(1, 'The problem', 'THE|PROBLEM', 'Neurons that mean many things.')
lines('Since 2022', [
 ('Sep 2022', 'Anthropic\'s Toy Models of Superposition explains why neurons are polysemantic.'),
 ('Dec 2022', 'Sharkey, Braun and Millidge recover toy features with a sparse autoencoder.'),
 ('Sep 2023', 'Cunningham et al. apply sparse autoencoders to Pythia language models.'),
 ('Oct 2023', 'Anthropic\'s Towards Monosemanticity does the same for a one-layer transformer.'),
 ('May 2024', 'Anthropic extracts 34 million features from Claude 3 Sonnet.'),
 ('Jun 2024', 'OpenAI trains a 16-million-latent TopK autoencoder on GPT-4.'),
 ('Jul 2024', 'Google DeepMind releases Gemma Scope, autoencoders for every layer of Gemma 2.'),
 ('Mar 2025', 'Anthropic\'s attribution graphs trace circuits in Claude 3.5 Haiku; DeepMind deprioritizes SAE research.'),
 ('Dec 2025', 'Gemma Scope 2 covers the Gemma 3 family.'),
 ('2026', 'Sanity checks, parameter decomposition and natural-language autoencoders.')])
table('The board', ['Question', 'State in November 2026'], [
 ['Do SAEs find human-readable features?', 'Yes, many, in every model tried'],
 ['Are those the model\'s own units?', 'No consensus; strong evidence against a unique answer'],
 ['Do they scale?', 'To tens of millions of features on frontier models'],
 ['Do they beat simple baselines at probing and steering?', 'Mostly not'],
 ['Do they help find unknown behavior?', 'Yes, in several audits and studies'],
 ['Do they explain computation?', 'Partly, through transcoders and attribution graphs'],
 ['What comes next?', 'Transcoders, weight decompositions and language-based explanations']],
 'Sources in Parts 2 to 11.')
essay('Polysemantic neurons', 'NEURONS', [
 "Early interpretability looked at neurons, one coordinate at a time, hoping each would detect one thing. In image models some did: curve detectors, dog-head detectors. In language models most did not. A typical neuron fires on academic citations, on Korean text and on HTTP requests, with no common thread a person can name. Such neurons are called polysemantic.",
 "Polysemanticity is a practical problem. If a single unit mixes many concepts, then reading it tells you little, and editing it changes many things at once. Interpretability needs units that each mean one thing, monosemantic units, and the network does not seem to provide them.",
 "The question in 2022 was whether this was an accident of training, fixable with better architectures, or something structural, a consequence of what networks are trying to do with the room they have."])
essay('Superposition', 'SUPER|POSITION', [
 "Anthropic's " + a('Toy Models of Superposition', TOYS) + " (Elhage et al., 2022) argued it was structural. A network wants to represent more features than it has dimensions. If features are sparse, each rarely present, it can store them as directions that are almost but not quite orthogonal, and tolerate the small interference when two happen to be active together.",
 "In toy models trained to reconstruct sparse inputs, exactly this happened: five features in two dimensions, arranged as a pentagon; more features than neurons once sparsity crossed a threshold, with a sharp phase change. The features are directions in activation space, not neurons, so any one neuron participates in many of them.",
 "If that picture is right, the model's real vocabulary is a large set of directions, an overcomplete basis, and each activation vector is a sparse sum of a few of them. Recovering that set is a problem with a long history: dictionary learning."])
image('Five features in two dimensions', 'superposition', 480, 'Five arrows of equal length radiating from a center at equal angles, as a pentagon, inside a faint circle: the arrangement toy models learn when they store five sparse features in a two-dimensional space. A short dashed line between two arrow tips marks the interference when both are active.', 'threshold', square=True)
essay('Dictionary learning', 'SPARSE|CODES', [
 "Sparse coding comes from neuroscience. " + a('Olshausen and Field', '10.1038/381607a0') + " showed in 1996 that learning a sparse code for patches of natural images produces filters that look like receptive fields in the visual cortex. The idea is to explain each input as a combination of a few elements from a learned dictionary larger than the input's dimension.",
 "It was applied to language representations before the current wave. " + a('Arora and colleagues', '1601.03764') + " found that a word embedding is a linear superposition of its senses, recoverable by sparse coding; " + a('Yun, Chen, Olshausen and LeCun', '2103.15949') + " applied dictionary learning to transformer hidden states in 2021 and found “transformer factors” for word senses and longer patterns.",
 "The direct precursor came from Conjecture: " + a('Sharkey, Braun and Millidge', SHARKEY22) + " showed in late 2022 that a one-layer autoencoder with an L1 penalty on its hidden layer recovers the ground-truth features of a toy model in superposition. An autoencoder is cheaper to train at scale than classical sparse coding, and its encoder gives the code of a new input in one step."])
image('The autoencoder', 'sae', 480, 'A narrow column of gray cells on the left (an activation vector, 512 numbers), fanning out to a very wide row of cells in which only a few are bright (the sparse code, thousands of latents, most zero), and narrowing back to a column on the right (the reconstruction).', 'threshold')
essay('The recipe', 'RECIPE', [
 "A sparse autoencoder, or SAE, takes an activation vector x from inside a model, say 512 numbers, and maps it through an encoder to a much wider vector of latents, say 4,096, passed through a ReLU so most are zero. A decoder maps the latents back to a reconstruction of x: a sum of a few decoder columns, each weighted by its latent's activation.",
 "Training minimizes reconstruction error plus a penalty on how many latents are active, classically the L1 norm of the latents. The decoder columns are the dictionary; each latent is a candidate feature; its activation tells you how much of that feature is present at that token.",
 "Two numbers describe a trained SAE: L0, the average number of active latents per token, and reconstruction quality, often given as the fraction of variance unexplained. A third matters most: put the reconstruction back into the model in place of the real activation, and see how much the model's loss gets worse. Every SAE trades these off."])

# Part 2
opener(2, 'The 2023 papers', 'TWO|PAPERS', 'Pythia and a one-layer transformer.')
essay('What the paper did', 'PYTHIA', [
 "Hoagy Cunningham, Aidan Ewart, Logan Riggs, Robert Huben and Lee Sharkey trained SAEs with a ReLU and an L1 penalty on the residual stream and MLP outputs of Pythia-70M and Pythia-410M, small open models from EleutherAI trained on the Pile. For the residual stream they mostly used dictionaries twice as wide as the activation, with an L1 coefficient of 8.6 × 10⁻⁴.",
 "They measured interpretability automatically, with the method OpenAI had introduced for neurons: a language model writes an explanation of a feature from its top-activating examples, then predicts activations from the explanation alone, and the correlation between predicted and real activations is the score.",
 "Splicing an SAE into Pythia-70M at layer 2 raised the model's perplexity on the Pile from 25 to 40, a substantial cost the paper reported plainly. The paper appeared at ICLR 2024; the proceedings list the authors in a different order, Huben, Cunningham, Smith, Ewart and Sharkey."])
quote('The claim', 'These autoencoders learn sets of sparsely activating features that are more interpretable and monosemantic than directions identified by alternative approaches.', 'Cunningham, Ewart, Riggs, Huben and Sharkey, abstract, 2023')
essay('Better than the alternatives', 'BASELINES', [
 "The comparison was against other ways of choosing directions: the default basis of the residual stream, principal component analysis (PCA), independent component analysis (ICA) and random directions. SAE features scored higher than all of them in early layers, “far more interpretable” in the paper's words.",
 "The advantage shrank with depth. By layer 4 of Pythia-70M, ICA was comparable, and in the final layer the improvement was small. Later work would find similar depth effects; deeper representations are more abstract and harder to explain from examples.",
 "The paper also tested causal usefulness. On indirect object identification (“When Mary and John went to the store, John gave a drink to …”), in Pythia-410M, patching a few SAE features changed the model's answer with smaller, more targeted edits than patching PCA directions, and this advantage disappeared when the sparsity penalty was removed."])
essay('Toward Monosemanticity', 'ONE|LAYER', [
 "Three weeks later Anthropic published " + a('Towards Monosemanticity', TOWARD) + " (Bricken et al., 2023). It trained SAEs on the 512-neuron MLP of a one-layer transformer, on 8 billion activation samples, with dictionaries from 512 to 131,072 features, and analyzed a 4,096-feature run in depth.",
 "The features were strikingly specific: Arabic script, DNA sequences, base64, Hebrew, legal language, HTTP requests. Anthropic checked many by hand, by steering with them, and by asking whether a feature's activations predicted its explanation better than neurons did.",
 "It also reported feature splitting: as the dictionary grows, one feature becomes several more specific ones, a “base64” feature splitting into features for particular kinds of base64 strings. That raised a question that has not gone away: if features keep splitting, which level is the real one?"])
table('Two papers, one month', ['', 'Cunningham et al.', 'Bricken et al. (Anthropic)'], [
 ['Posted', 'September 2023', 'October 2023'], ['Model', 'Pythia-70M and 410M', 'One-layer transformer'],
 ['Activations', 'Residual stream and MLP', 'MLP (512 neurons)'], ['Dictionary', 'Mostly 2× width', '512 to 131,072 features'],
 ['Interpretability', 'Automated scoring vs PCA, ICA, basis', 'Manual review, steering, automated scoring'],
 ['Causal test', 'Indirect object identification', 'Feature steering and ablation']],
 'From the papers.')

# Part 3
opener(3, 'Scaling up', 'SCALING|UP', 'From thousands of features to tens of millions.')
essay('Claude 3 Sonnet', 'SONNET', [
 "In May 2024 Anthropic's " + a('Scaling Monosemanticity', SCALING) + " (Templeton et al.) trained SAEs with about 1, 4 and 34 million features on the middle-layer residual stream of Claude 3 Sonnet, a production model. Fewer than 300 features were active per token on average, and the reconstructions explained at least 65% of the variance.",
 "Many features were dead, never firing: roughly 2% in the 1-million SAE, 35% in the 4-million and 65% in the 34-million. The live ones were often abstract and multilingual, responding to the same concept in many languages and in images: famous people, places, code errors, and safety-relevant concepts such as deception, sycophancy and security vulnerabilities.",
 "Anthropic was explicit about the limits: “our suite of features is incomplete, and we lack rigorous methods for evaluating whether our features faithfully capture model computations.” The paper was posted to arXiv in May 2026 as " + a('2605.29358', '2605.29358') + "."])
essay('Golden Gate Claude', 'GOLDEN|GATE', [
 "The paper's best-known result was a feature for the Golden Gate Bridge, which responded to the bridge's name, to descriptions of it in several languages and to pictures of it. Clamping it to a high value changed the model's behavior: asked about itself, the model said it was the bridge.",
 "Anthropic " + a('released that version', GOLDEN) + " as a public demo, “Golden Gate Claude”, for about a day in May 2024. It was a vivid demonstration that SAE features could be causal handles, not just correlates, and it brought the method to a wide audience.",
 "It also set expectations the method would struggle to meet. A bridge is an easy concept to recognize and to amplify; most of what interpretability needs to find, such as a model's goals or a hidden deception, is neither."])
essay('TopK at OpenAI', 'TOPK', [
 "OpenAI's " + a('Scaling and evaluating sparse autoencoders', '2406.04093') + " (Gao et al., 2024) replaced the L1 penalty with a TopK activation: keep the k largest latents, zero the rest. Sparsity is set directly, and the L1 penalty's habit of shrinking every activation toward zero disappears.",
 "With an encoder initialized to the decoder's transpose and an auxiliary loss for latents that stop firing, they trained a 16-million-latent SAE on GPT-4 activations for 40 billion tokens, with only 7% dead latents. Splicing in its reconstruction degraded GPT-4 to a loss matching a model trained with about 10% of GPT-4's compute.",
 "The paper's most influential result was scaling laws: smooth power laws for reconstruction error against the number of latents and k, and for the training tokens needed. SAEs had become an engineering discipline with predictable returns to compute."])
image('Dictionaries by size', 'scale', 480, 'Number of features (vertical, logarithmic, from a thousand to a hundred million) against publication date (horizontal, 2023 to 2026). Dots mark Cunningham et al. (about a thousand), Towards Monosemanticity (131,072), OpenAI on GPT-4 (16 million), Scaling Monosemanticity (34 million) and Anthropic\'s cross-layer transcoders (30 million).', 'threshold')
essay('Open dictionaries', 'OPEN|SUITES', [
 "Google DeepMind released " + a('Gemma Scope', '2408.05147') + " in August 2024: JumpReLU SAEs on every layer and sublayer of Gemma 2 2B and 9B, and selected layers of 27B, more than 400 in its blog's count and over 2,000 counting several sparsities per site. DeepMind's " + a('announcement', GSCOPE_BLOG) + " put the training at about 15% of Gemma 2 9B's compute and the stored activations at about 20 pebibytes.",
 a('Llama Scope', '2410.20526') + ", from Fudan University, released 256 SAEs for Llama-3.1-8B with 32,000 and 128,000 features each. EleutherAI's " + a('sparsify', SPARSIFY) + " library trained TopK SAEs and transcoders on Llama 3 8B.",
 "The open suites changed who could do the research. With " + a('SAELens', SAELENS) + " to load them and " + a('Neuronpedia', NEURONPEDIA) + " to browse features, steer models and share examples, a graduate student could study the features of a 9-billion-parameter model without training anything. Most of the critical papers of 2025 were built on Gemma Scope."])
essay('Gemma Scope 2', 'GEMMA 3', [
 "In December 2025 DeepMind released " + a('Gemma Scope 2', GSCOPE2) + " for the Gemma 3 family, from 270 million to 27 billion parameters, base and instruction-tuned. It includes not only SAEs but transcoders, skip transcoders and cross-layer transcoders, several trained with the Matryoshka method described in Part 4.",
 "DeepMind claims about 110 petabytes of stored data and over a trillion parameters trained across the suite, and calls it the largest open-source release of interpretability tools by an AI lab. The release added tools for chat behavior: jailbreaks, refusals and the faithfulness of reasoning.",
 "The contents of Gemma Scope 2 show how the field changed in sixteen months. The first suite was SAEs; the second treats them as one tool among several, with transcoders for circuits and nested training against the pathologies Part 7 describes."])
table('The large dictionaries', ['Work', 'Model', 'Size'], [
 ['Toward Monosemanticity (2023)', 'One-layer transformer', 'Up to 131,072 features'],
 ['Scaling Monosemanticity (2024)', 'Claude 3 Sonnet', '1M, 4M and 34M features'],
 ['Gao et al. (2024)', 'GPT-4', '16M latents, 40B tokens'],
 ['Gemma Scope (2024)', 'Gemma 2 2B, 9B, 27B', 'Over 400 SAEs, over 30M features'],
 ['Llama Scope (2024)', 'Llama-3.1-8B', '256 SAEs, 32K and 128K'],
 ['Circuit Tracing (2025)', 'Claude 3.5 Haiku', 'Cross-layer transcoders up to 30M'],
 ['Gemma Scope 2 (2025)', 'Gemma 3, 270M to 27B', 'SAEs and transcoders on every layer']],
 'From the papers and announcements; company figures are their claims.')

# Part 4
opener(4, 'Architectures', 'ARCHI|TEC|TURES', 'Fixing the L1 penalty.')
essay('Shrinkage', 'SHRINK|AGE', [
 "The L1 penalty does two jobs badly at once. It decides which latents fire and it penalizes how strongly they fire, so every active latent is pulled toward zero. The reconstruction is systematically too small, a bias called shrinkage.",
 "DeepMind's " + a('Gated SAEs', '2404.16014') + " (Rajamanoharan et al., 2024) separated the two jobs: one path decides whether a feature is present, another estimates its magnitude, and only the first is penalized. They needed “half as many firing features to achieve comparable reconstruction fidelity”, on models up to 7 billion parameters.",
 "The broader lesson was that the penalty is a proxy. What researchers want is few active latents, the L0 norm, which cannot be differentiated directly. Most architectures since 2024 are ways of optimizing something closer to L0."])
essay('Thresholds', 'JUMP|RELU', [
 a('JumpReLU SAEs', '2407.14435') + " (Rajamanoharan et al., 2024) give each latent a learned threshold: below it the latent is zero, above it the latent passes its full value. Training uses straight-through estimators to optimize an L0 penalty directly, despite the discontinuity.",
 "On Gemma 2 9B, JumpReLU matched or beat Gated and TopK SAEs on reconstruction at a given sparsity, without losing interpretability by DeepMind's measures. It became the architecture of Gemma Scope.",
 "Thresholds also make a latent's behavior easier to read: it is either off or on with a meaningful size, rather than leaking small activations everywhere, which matters for the token-by-token displays people use to understand features."])
essay('Choosing k', 'BATCH|TOPK', [
 "TopK fixes the number of active latents per token, but tokens differ: a piece of boilerplate needs few features, a dense technical sentence many. " + a('BatchTopK', '2412.06410') + " (Bussmann, Leask and Nanda, 2024) keeps the top latents across a whole batch, so the average is fixed while individual tokens vary.",
 "It outperformed TopK on GPT-2 Small and Gemma 2 2B and matched JumpReLU. At inference a single learned threshold replaces the batch, so the trained SAE works on one token at a time.",
 "Other proposals in the same period included " + a('p-annealing', '2408.00113') + " (Karvonen et al., 2024), which moves the penalty gradually from L1 toward L0 during training and was tested on chess and Othello models where the true features are known."])
essay('Training on the outcome', 'END TO|END', [
 "Reconstruction error treats every direction in activation space as equally important, but the model does not. Apollo Research's " + a('end-to-end SAEs', '2405.12241') + " (Braun et al., 2024) instead minimize the change in the model's output distribution when the reconstruction is spliced in.",
 "They explained more of the network's performance with fewer total features and fewer active ones. The authors argued that ordinary SAEs may learn “more about the structure of the dataset than the computational structure of the network”, a sentence many later critiques would echo.",
 "The trade-off is cost and generality: an end-to-end SAE is tied to the downstream layers it was trained through, and training needs the whole model in the loop."])
essay('Nested dictionaries', 'MATRY|OSHKA', [
 "In 2025 two groups independently proposed Matryoshka SAEs, named for nesting dolls. " + a('Bussmann, Nabeshima, Karvonen and Nanda', '2503.17547') + " train a dictionary in which the first few latents must reconstruct the input on their own, the first larger set must too, and so on. Early latents are forced to be general; later ones add detail.",
 "On Gemma-2-2B and TinyStories this reduced feature absorption, the pathology described in Part 7, and improved sparse probing and concept removal, at a small cost in reconstruction. " + a('Zaigrajew, Baniecki and Biecek', '2502.20578') + " built the same idea for the image model CLIP.",
 "Matryoshka training addresses the splitting problem by keeping the hierarchy, a general feature and its specific children, inside one dictionary. It was adopted in Gemma Scope 2 and does best on SAEBench's disentanglement measures."])
table('Architectures', ['Method', 'Year', 'Sparsity mechanism', 'Main gain'], [
 ['ReLU + L1', '2023', 'L1 penalty', 'Simple; the original'], ['Gated', '2024', 'Separate gate and magnitude', 'Less shrinkage'],
 ['TopK', '2024', 'Keep k largest', 'Direct control of L0; scaling laws'], ['JumpReLU', '2024', 'Learned thresholds, L0 penalty', 'Best fidelity at given L0 (Gemma 2)'],
 ['BatchTopK', '2024', 'Top latents per batch', 'Variable L0 per token'], ['End-to-end', '2024', 'L1, trained on output KL', 'Fewer features for same loss'],
 ['Matryoshka', '2025', 'Nested prefixes', 'Less absorption; better probing']],
 'From the papers.')

# Part 5
opener(5, 'Features to circuits', 'CIR|CUITS', 'Transcoders, crosscoders and attribution graphs.')
essay('Sparse feature circuits', 'FEATURE|GRAPHS', [
 a('Sparse Feature Circuits', '2403.19647') + " (Marks et al., 2024) built causal graphs whose nodes are SAE features rather than neurons or heads, with error terms for what the SAEs miss. Attribution approximations make it cheap to find which features matter for a behavior.",
 "Its demonstration, called SHIFT, used the graph to improve a classifier: a human looked at the features the classifier relied on, judged some irrelevant to the task (features for gender, in a profession classifier), ablated them, and the classifier generalized better.",
 "It was the first convincing case of SAE features being used to do something with a model that would have been hard otherwise, and it set the pattern for the circuit work that followed: use features as the vocabulary, and attribution to find the sentences."])
essay('Transcoders', 'TRANS|CODERS', [
 "An SAE explains an activation, not a computation. " + a('Transcoders', '2406.11944') + " (Dunefsky, Chlenski and Nanda, 2024) are trained to imitate an MLP layer: a wide, sparse layer that maps the MLP's input to its output. Because the transcoder replaces the MLP, a circuit through it separates into what depends on the input and what is fixed in the weights.",
 "On models from 120 million to 1.4 billion parameters transcoders were at least on par with SAEs, and EleutherAI found in 2025 that " + a('transcoders beat sparse autoencoders', '2501.18823') + " for interpretability on the same model and data. Their skip transcoders add a linear bypass that lowers reconstruction error at no interpretability cost.",
 "Transcoders became the basis of most circuit work in 2025–26. An SAE describes what is represented; a transcoder describes what a layer does, which is closer to what interpretability set out to explain."])
essay('Crosscoders', 'CROSS|CODERS', [
 "Anthropic's " + a('sparse crosscoders', XCODER) + " (Lindsey et al., 2024) read from and write to several layers at once, or to two different models. A feature that persists across layers becomes one latent rather than many, and two models' shared and exclusive features can be separated.",
 "That second use, model diffing, became important. Comparing a base model with its chat-tuned version should reveal what chat training added. But " + a('Minder and colleagues', '2504.02922') + " showed that the usual L1 crosscoder falsely labels some shared concepts as chat-only; BatchTopK crosscoders largely fixed this, and recovered genuine chat-specific latents in Gemma 2 2B, for false information, personal questions and several kinds of refusal.",
 "Anthropic's own " + a('follow-up on diffing', XDIFF) + " reported similar difficulties. Diffing remains one of the most promising uses of dictionaries, because the question it answers, what changed, is one no one knows the answer to in advance."])
essay('Attribution graphs', 'TRACING', [
 "In March 2025 Anthropic published " + a('Circuit Tracing', CT) + " (Ameisen et al.), with Hoagy Cunningham among its authors. It trains cross-layer transcoders, in which each feature reads from one layer and writes to all later MLP outputs, and assembles them into a replacement model. For a given prompt, it then builds an attribution graph of features, tokens and logits, with attention frozen.",
 "The replacement is imperfect. On Claude 3.5 Haiku, a 30-million-feature transcoder left 21.7% of the normalized reconstruction error, and in an 18-layer test model the replacement matched the model's next token about half the time. Error nodes in the graph mark what is not explained.",
 "The companion paper, " + a('On the Biology of a Large Language Model', BIO) + ", applied the method to case studies: two-hop reasoning (Dallas to Texas to Austin), planning a rhyme before writing the line, shared multilingual features, refusals, a jailbreak and arithmetic. Anthropic reported that the method gave satisfying insight on about a quarter of the prompts it tried."])
essay('Open circuit tracing', 'OPEN|GRAPHS', [
 "In May 2025 Anthropic " + a('open-sourced', CT_OSS) + " its tools as " + a('circuit-tracer', CT_GH) + ", built by Anthropic Fellows with Decode Research, with graphs viewable on Neuronpedia for Gemma-2-2B and Llama-3.2-1B. Neuronpedia reported almost 5,000 user-generated graphs within two weeks.",
 a('CLT-Forge', '2603.21014') + " (2026) added distributed training of cross-layer transcoders. Work on attention followed: " + a('Lorsa', '2504.20938') + ", a sparse replacement for attention heads, and Anthropic's " + a('tracing of attention computation', QK) + " through feature interactions, filling the largest gap in the original graphs.",
 "By 2026 attribution graphs had become a standard instrument: a way to ask a model why it produced a token and get a partial, checkable answer in terms of features. The features themselves come from dictionaries, but no longer from plain SAEs."])
table('Replacement models', ['Method', 'Replaces', 'Use'], [
 ['SAE', 'An activation', 'Read what is represented'], ['Transcoder', 'One MLP layer', 'Circuits through MLPs'],
 ['Skip transcoder', 'One MLP layer, plus a linear bypass', 'Lower error, same interpretability'], ['Crosscoder', 'Several layers or two models', 'Cross-layer features; model diffing'],
 ['Cross-layer transcoder', 'All MLP outputs', 'Attribution graphs'], ['Lorsa', 'Attention heads', 'Sparse attention circuits']],
 'From the papers cited in this part.')

exec(open(f'{ROOT}/scripts/gen29b.py').read())
exec(open(f'{ROOT}/scripts/gen29_end.py').read())
