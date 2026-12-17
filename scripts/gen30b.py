# Parts 6 to 11, assessment and colophon of article 2.06, run from gen30.py via exec().

# Part 6
opener(6, 'Worked circuits', 'WORKED|CIRCUITS', 'Induction, names, years, facts and clocks.')
essay('Induction heads', 'INDUCTION', [
 "The first circuit found in a real transformer is two heads. A previous-token head in an earlier layer writes, at each position, information about the token before it. An induction head in a later layer uses that information in its key (K-composition): at the current token A, it attends to positions whose previous token was A, and its OV circuit copies the token found there forward. The result completes [A][B] … [A] → [B].",
 a('Olsson et al.', '2209.11895') + " (Anthropic, 2022) found that induction heads form in a sudden phase change early in training, at the same point as a sharp improvement in in-context learning, visible as a bump in the training loss. For small attention-only models they gave causal evidence that induction heads drive in-context learning; for larger models with MLPs the evidence was correlational.",
 "Induction heads are the clearest case of universality: they appear in every transformer language model examined. " + a('Singh et al.', '2404.07129') + " studied which subcircuits must form for them to emerge, using causally clamped training runs on synthetic data."])
image('An induction head', 'induction', 480, 'Schematic. A row of tokens. The first and eighth are both A (bright); the second is B. A short dashed arc below shows a previous-token head linking B to the A before it. A long solid arc above shows the induction head at the second A attending back to B, and an arrow on the right shows B being copied forward as the prediction (an empty ring).', 'threshold')
essay('Indirect object identification', 'IOI', [
 "Given “When Mary and John went to the store, John gave a drink to”, GPT-2 Small predicts “Mary”. " + a('Wang et al.', '2211.00593') + " explained how, with path patching on a template dataset, in a circuit of 26 attention heads in seven classes.",
 "In outline: duplicate-token and induction heads notice that John appears twice; S-inhibition heads move that fact to the final position; name mover heads at the end attend to names in the context and copy the one that was not inhibited. Two more classes were surprises: backup name movers, which take over when the main ones are ablated, and negative name movers, which push against the answer, later explained as " + a('copy suppression', '2310.04625') + ".",
 "The circuit met the paper's own faithfulness, completeness and minimality criteria only approximately, which the authors reported. It remains the standard worked example and the default test case for new methods; many of the papers in Part 5 report results on it."])
essay('Greater-than and facts', 'YEARS AND|FACTS', [
 "In “The war lasted from the year 1732 to the year 17”, GPT-2 Small puts its probability on two-digit endings above 32. " + a('Hanna, Liu and Variengien', '2305.00586') + " found the circuit: attention heads move the start year to the final position, and the last MLP layers boost the logits of years greater than it. The mechanism is shared with related comparisons in other contexts.",
 "Factual recall has been dissected in stages. " + a('Meng et al.', '2202.05262') + " located it in mid-layer MLPs at the last subject token. " + a('Geva et al.', '2304.14767') + " then traced the information flow: early MLPs enrich the subject's representation with many of its attributes, information about the relation moves to the final position, and attention heads there extract the attribute from the enriched subject, often with the subject–attribute mapping stored in their own weights.",
 "In-context tasks have their own vocabulary. " + a('Todd et al.', '2310.15213') + " found function vectors: a few heads carry a compact representation of the task shown in the examples, which triggers the task when added in a new context. " + a('Feng and Steinhardt', '2310.17191') + " found binding IDs, vectors that tie entities to their attributes in context, in every sufficiently large Pythia and LLaMA model they tested."])
essay('Modular addition', 'MODULAR|ADDITION', [
 "A one-layer transformer trained on " + tex(r'a + b \bmod 113') + " first memorizes its training set and only much later generalizes, the phenomenon " + a('Power et al.', '2201.02177') + " called grokking. " + a('Nanda et al.', '2301.05217') + " reverse-engineered the generalizing solution completely, from weights and activations, and confirmed it with ablations in Fourier space.",
 "The model embeds each number as sines and cosines of a handful of key frequencies, uses attention and MLP to multiply them, which by trigonometric identities gives the sine and cosine of the sum, and reads out each candidate answer " + tex('c') + " by how close the angle of " + tex('a+b') + " is to the angle of " + tex('c')+ ". Addition becomes rotation around a circle.",
 "Knowing the algorithm made training dynamics measurable. The authors defined progress measures from it and split training into memorization, circuit formation and cleanup: the generalizing circuit grows gradually long before test accuracy jumps, and the jump comes when weight decay removes the memorizing components. " + a('Zhong et al.', '2306.17844') + " later found a different algorithm, “pizza”, in a variant architecture."])
image('Addition as rotation', 'clock', 480, 'Schematic. Residues modulo a small prime placed as dots around a circle, at angle proportional to frequency times residue. One arrow points to the angle of a; a dashed arc rotates it by the angle of b to a second arrow at the angle of a + b, which the readout compares with each candidate answer.', 'threshold', square=True)
math('The clock algorithm', [('Frequencies', '\\omega_k = \\frac{2\\pi k}{p}, \\qquad k \\in \\mathcal{K}'), ('Embed', 'a \\mapsto \\big(\\cos \\omega_k a,\\ \\sin \\omega_k a\\big)_{k \\in \\mathcal{K}}'), ('Multiply', '\\cos \\omega_k(a+b) = \\cos \\omega_k a \\cos \\omega_k b - \\sin \\omega_k a \\sin \\omega_k b'), ('', '\\sin \\omega_k(a+b) = \\sin \\omega_k a \\cos \\omega_k b + \\cos \\omega_k a \\sin \\omega_k b'), ('Read out', '\\mathrm{logit}(c) \\propto \\sum_{k \\in \\mathcal{K}} \\cos \\omega_k (a + b - c)'), ('Maximum', 'c \\equiv a + b \\pmod{p}')], 'From Nanda et al. (2023), with ' + tex('p = 113') + ' and ' + tex(r'\mathcal{K}') + ' a handful of key frequencies. The multiplications happen in the MLP; the readout is a property of the unembedding. Ablating the key frequencies destroys performance; ablating everything else barely changes it.')

# Part 7
opener(7, 'Superposition and dictionaries', 'SUPER|POSITION', 'When features outnumber dimensions.')
essay('Superposition', 'TOY|MODELS', [
 "Most neurons in language models are polysemantic, responding to unrelated inputs. " + a('Toy Models of Superposition', '2209.10652') + " (Elhage et al., 2022) explained why. A model " + tex(r"x' = \mathrm{ReLU}(W^{\top} W x + b)") + " trained to reconstruct " + tex('n') + " sparse features through " + tex('m < n') + " hidden dimensions stores more features than dimensions once features are sparse enough, as nearly orthogonal directions, and accepts interference when two are active together.",
 "The toy models showed phase changes between storing a feature, dropping it and superposing it, and geometric structure: features arranged as digons, triangles and pentagons. A nonlinearity is what makes superposition cheap, because it can filter out small interference.",
 "If real models do this, neurons are the wrong unit and so is any fixed basis. The features have to be recovered as an overcomplete set of directions, which is a dictionary-learning problem."])
essay('Sparse autoencoders', 'SPARSE|AUTO|ENCODERS', [
 "A sparse autoencoder maps an activation x to a much wider vector of latents with few non-zero entries and reconstructs x from them. " + a('Cunningham et al.', '2309.08600') + " and Anthropic's Towards Monosemanticity applied the method to language models in 2023, and found latents far more interpretable than neurons.",
 "It was scaled to Claude 3 Sonnet, GPT-4 and open suites such as " + a('Gemma Scope', '2408.05147') + ", and the L1 penalty was replaced by TopK, JumpReLU and nested Matryoshka objectives. It also met hard criticism: latents that " + a('absorb', '2409.14507') + " related features, " + a('dependence on the random seed', '2501.16615') + ", and simple baselines that beat it on " + a('steering and detection', '2501.17148') + ". Google DeepMind " + a('reported negative results', GDM_NEG) + " for downstream tasks and deprioritized the method in 2025.",
 "Our " + a('article 2.05', ART29) + " covers that story in full. For this introduction, what matters is the role SAEs play: they turn a dense activation into a sparse list of candidate features that the methods of Parts 4 and 5 can then patch, attribute and connect."])
math('The SAE objective', [('Encode', 'f(x) = \\sigma\\big(W_{\\mathrm{enc}}(x - b_{\\mathrm{dec}}) + b_{\\mathrm{enc}}\\big)'), ('Decode', '\\hat x = W_{\\mathrm{dec}}\\, f(x) + b_{\\mathrm{dec}}'), ('Loss', '\\mathcal{L} = \\lVert x - \\hat x \\rVert_2^2 + \\lambda \\sum_i f_i(x)\\, \\lVert W_{\\mathrm{dec},i} \\rVert_2'), ('Sparsity', 'L_0 = \\mathbb{E}_x \\big|\\{ i : f_i(x) > 0 \\}\\big|'), ('Fidelity', '\\mathrm{FVU} = \\frac{\\mathbb{E}\\lVert x - \\hat x \\rVert^2}{\\mathbb{E}\\lVert x - \\mathbb{E}x \\rVert^2}'), ('Loss recovered', '\\frac{\\mathrm{CE}_{\\mathrm{zero}} - \\mathrm{CE}_{\\mathrm{spliced}}}{\\mathrm{CE}_{\\mathrm{zero}} - \\mathrm{CE}_{\\mathrm{clean}}}')], 'Dictionary width is typically 8 to 256 times ' + tex(r'd_{\mathrm{model}}') + '; ' + tex(r'\sigma') + ' is ReLU, TopK or JumpReLU, and the L1 penalty is dropped for TopK. The spliced loss, measured with ' + tex(r'\hat x') + ' substituted for ' + tex('x') + ' in the forward pass, is the number that matters: a small FVU can still hide a large loss in model performance.')
essay('Replacement models and attribution graphs', 'ATTRIBUTION|GRAPHS', [
 "An SAE describes an activation, not a computation. " + a('Transcoders', '2406.11944') + " (Dunefsky, Chlenski and Nanda, 2024) are trained to imitate an MLP layer with a wide sparse layer, so that a circuit through them separates into what depends on the input and what is fixed in the weights. " + a('Sparse Feature Circuits', '2403.19647') + " (Marks et al., 2024) had already built circuits with SAE features as nodes, with error terms for what the dictionaries miss.",
 "Anthropic's " + a('Circuit Tracing', CT) + " (Ameisen et al., 2025) combined these ideas. A cross-layer transcoder, in which each feature reads from one layer and writes to all later MLP outputs, replaces every MLP. With attention patterns frozen at their values on a given prompt, the replacement is linear in the features, and the direct effect of each feature on every other is a product of weights and activations. The resulting attribution graph is pruned to the nodes that matter for the output.",
 "The companion " + a('Biology', BIO) + " paper read graphs from Claude 3.5 Haiku: two-step reasoning, planning a rhyme, shared multilingual features, arithmetic. Anthropic reported that the method gave satisfying insight on about a quarter of the prompts tried. The tools were open-sourced as " + a('circuit-tracer', CT_GH) + ", with graphs browsable on " + a('Neuronpedia', NEURONPEDIA) + "."])

# Part 8
opener(8, 'Steering', 'STEERING', 'Adding and removing directions.')
essay('Adding a vector', 'ACTIVATION|ADDITION', [
 "If a concept is a direction, adding the direction should add the concept. " + a('Turner et al.', '2308.10248') + " introduced activation addition: run the model on two prompts such as “Love” and “Hate”, take the difference of their residual streams at some layer, and add a multiple of it during generation. One pair of prompts was enough to shift sentiment and reduce toxicity.",
 a('Contrastive activation addition', '2312.06681') + " (Panickssery et al., 2023) averaged the difference over many pairs of positive and negative examples of a behavior and added it at every position after the prompt, steering Llama 2 Chat on sycophancy, hallucination, refusal and other behaviors. " + a('Inference-time intervention', '2306.03341') + " (Li et al., 2023) shifted a few attention heads along directions found by probes for truthfulness.",
 "Steering vectors are found with almost no compute and are easy to apply, which made them the most widely used product of the field outside research. They also show the limits of the linear picture: too large a coefficient breaks fluency, effects vary by layer, and the same vector can do different things on different prompts."])
math('Steering and erasing', [('Direction', 'v = \\frac{1}{|P|}\\sum_{x \\in P} a_\\ell(x) - \\frac{1}{|N|}\\sum_{x \\in N} a_\\ell(x)'), ('Steer', 'a_\\ell(x) \\leftarrow a_\\ell(x) + \\alpha\\, v'), ('Erase', 'a(x) \\leftarrow a(x) - \\hat r \\hat r^{\\top} a(x), \\qquad \\hat r = v / \\lVert v \\rVert'), ('Bake in', 'W_{\\mathrm{out}} \\leftarrow W_{\\mathrm{out}} - \\hat r \\hat r^{\\top} W_{\\mathrm{out}}')], '' + tex('P') + ' and ' + tex('N') + ' are sets of prompts with and without the behavior; ' + tex(r'\alpha') + ' sets the strength. Difference of means is a strong baseline: in AxBench (Wu et al., 2025) it was among the best methods for concept detection, ahead of sparse autoencoders.')
essay('One direction for refusal', 'REFUSAL', [
 a('Arditi et al.', '2406.11717') + " found that refusal in 13 open chat models up to 72 billion parameters is mediated by a single direction. Erasing it from the residual stream at every layer stops the model refusing harmful requests; adding it makes the model refuse harmless ones. Projecting it out of the weights gives a permanent white-box jailbreak with little effect on other capabilities.",
 "The paper also showed how adversarial suffixes work mechanistically: they suppress the propagation of the refusal direction. It is a clean demonstration that interpretability gives leverage both ways: the same understanding that explains a safety behavior also removes it.",
 "Similar directions have been found for character traits. Anthropic's " + a('persona vectors', '2507.21509') + " (Chen et al., 2025) are extracted automatically from a natural-language description of a trait such as sycophancy or a propensity to hallucinate; they monitor shifts in a model's character during deployment and fine-tuning, and flag training data likely to cause them. OpenAI's " + a('persona features', '2506.19823') + " used SAE model diffing to trace emergent misalignment after narrow fine-tuning to “misaligned persona” latents, chief among them a toxic-persona feature that predicts and controls it."])
essay('Representation engineering', 'TOP|DOWN', [
 a('Representation engineering', '2310.01405') + " (Zou et al., 2023) named a top-down program: start from a concept such as honesty or power-seeking, find its representation with contrastive prompts and a low-rank reading method, and monitor or control the model with it. It treats the population of activations, not individual circuits, as the object of study.",
 "The contrast with bottom-up circuit work is useful. Top-down methods are quick and often work, but they explain little about mechanism: a direction that controls honesty says nothing about how the model decides what is true. Bottom-up methods explain mechanism but rarely reach behaviors that complex.",
 "In practice the two meet. Directions found top-down are checked with patching; features found bottom-up are used for steering. The strongest results of 2025–26, such as audits that found hidden objectives, used both."])

# Part 9
opener(9, 'Pitfalls', 'PITFALLS', 'Self-repair, illusions and weak baselines.')
essay('Self-repair', 'HYDRA', [
 a('McGrath et al.', '2307.15771') + " found that when one attention layer of a language model is ablated, later layers often compensate, which they called the Hydra effect, and that late MLP layers act to downregulate the most likely token. Both happen even in models trained without dropout.",
 "Self-repair breaks the simple reading of ablations. A component can be essential to the computation on the clean run, yet ablating it changes the output little because something else takes over. Total-effect measures then understate importance, and direct-effect measures can disagree with them in either direction.",
 "The practical response is to measure several effects: direct effects with downstream components frozen, total effects with them free, and the difference between the two, which estimates how much repair is happening. The backup name movers of the IOI circuit were the first well-documented case."])
essay('Interpretability illusions', 'ILLUSIONS', [
 a('Bolukbasi et al.', '2104.07143') + " showed in BERT that a neuron can appear to encode one simple concept on one dataset and a different one on another, because common corpora cover only narrow slices of possible inputs. Explanations need testing on several distributions.",
 a('Makelov, Lange and Nanda', '2311.17030') + " found a subtler illusion in subspace patching. A learned subspace intervention can change the output as if a feature were changed, while actually activating a dormant parallel pathway through a subspace causally disconnected from the output in normal operation. They found it in indirect object identification and factual recall, and connected it to the puzzle that rank-one fact editing works even where localization says the fact is not stored.",
 "The common lesson is that an intervention that works is not yet an explanation. Interventions that succeed by pushing the model into states it never visits explain the intervention, not the model."])
essay('Baselines and explanations', 'BASELINES', [
 "Methods must beat simple baselines to show they are finding structure in the model. " + a('Heap et al.', '2501.17727') + " found that automated interpretability scores for SAE latents were often similar for trained and randomly initialized transformers; " + a('Korznikov et al.', '2602.14111') + " found that SAEs with random feature directions or activation patterns matched fully trained ones on interpretability, sparse probing and causal editing, and that on synthetic data with known features SAEs recovered only 9% of them. Random networks, random directions and shuffled labels are the controls every claim needs.",
 "Natural-language explanations are especially easy to over-trust. " + a('Bills et al.', BILLS) + " at OpenAI had GPT-4 explain every neuron in GPT-2 XL in 2023; " + a('Huang et al.', '2309.10312') + " tested those explanations observationally and causally and found that even the most confident had high error rates and little causal efficacy.",
 "Finally, the input distribution. Most circuits are found on templated datasets, a few hundred prompts of the same shape. A circuit that is faithful on the template may be one of several the model uses on natural text, which is why later work favors tasks with varied phrasing and checks on held-out distributions."])
lines('Before believing a result', [
 ('Ablation', 'Which kind? Does the result survive resample and mean ablation, not just zero?'),
 ('Direction', 'Were both noising and denoising run? Do they agree?'),
 ('Metric', 'Logit difference, not probability; normalized against clean and corrupted baselines.'),
 ('Repair', 'Were direct and total effects compared?'),
 ('Controls', 'Random directions, random-init models, shuffled labels, control tasks.'),
 ('Distribution', 'Does it hold off-template and on natural text?'),
 ('Faithfulness', 'Does the circuit alone reproduce the behavior, and does removing it destroy it?'),
 ('Illusion', 'Could a subspace intervention be using a dormant pathway?')])

# Part 10
opener(10, 'Tools', 'TOOLS', 'Libraries and a workflow.')
code('Patching every head', '''from functools import partial
from transformer_lens import HookedTransformer

model = HookedTransformer.from_pretrained("gpt2")
clean   = "When Mary and John went to the store, John gave a drink to"
corrupt = "When Mary and John went to the store, Mary gave a drink to"
mary, john = model.to_single_token(" Mary"), model.to_single_token(" John")
_, cache = model.run_with_cache(clean)

def logit_diff(logits):  return (logits[0, -1, mary] - logits[0, -1, john]).item()
def patch_head(z, hook, h):          # z: [batch, pos, head, d_head]
    z[:, :, h] = cache[hook.name][:, :, h]
    return z

effect = {}
for l in range(model.cfg.n_layers):
    for h in range(model.cfg.n_heads):
        logits = model.run_with_hooks(corrupt,
            fwd_hooks=[(f"blocks.{l}.attn.hook_z", partial(patch_head, h=h))])
        effect[l, h] = logit_diff(logits)''', 'Denoising patch of each head\'s output in GPT-2 Small with TransformerLens (Nanda and Bloom). The two prompts have the same length in tokens, so positions line up. Normalize against the clean and corrupted logit differences to get the fraction recovered. 144 forward passes; attribution patching estimates all of them from two forward passes and one backward pass.')
code('The same, in nnsight', '''from nnsight import LanguageModel

model = LanguageModel("openai-community/gpt2", device_map="auto")

with model.trace(clean):
    h6 = model.transformer.h[6].output[0].save()      # residual after block 6

with model.trace(corrupt):
    model.transformer.h[6].output[0][:, -1] = h6[:, -1]   # patch last position
    logits = model.lm_head.output.save()''', 'nnsight (Fiotto-Kaufman et al., 2024) wraps any PyTorch model and records interventions as a graph, which NDIF can run remotely on models too large for a laptop. Exact syntax varies between versions; check the library documentation.')
essay('Libraries', 'LIBRARIES', [
 a('TransformerLens', TLENS) + " reimplements popular models with hook points at every interesting activation, standardized names and caches; it is the most common teaching and research library for models up to a few billion parameters. " + a('nnsight', NNSIGHT) + " instead wraps the original Hugging Face model and works remotely through the " + a('National Deep Inference Fabric', '2407.14561') + ", so the same code can patch a 70-billion-parameter model on shared hardware.",
 a('pyvene', PYVENE) + " (" + a('Wu et al.', '2403.07809') + ") expresses interventions, including interchange interventions and learned ones such as DAS, as configuration, which suits causal-abstraction work. SAELens loads and trains sparse autoencoders; circuit-tracer builds attribution graphs; Neuronpedia hosts features, graphs and steering for open models.",
 "For learning, Neel Nanda's " + a('glossary', GLOSSARY) + " defines the field's vocabulary, the " + a('Ferrando et al. primer', '2405.00208') + " covers transformer internals and methods in one place, and " + a('Rai et al.', '2407.02646') + " and " + a('Bereska and Gavves', '2404.14082') + " survey the literature by task and by safety relevance."])
lines('A workflow', [
 ('1. Behavior', 'Pick a behavior the model does reliably. Build a dataset of minimal pairs where one variable changes.'),
 ('2. Metric', 'Logit difference between the correct and the alternative answer, at the final position.'),
 ('3. Read', 'Direct logit attribution and a lens: which components write the answer, and from which layer it is available.'),
 ('4. Localize', 'Attribution patching over heads, MLPs or features; verify the top sites with exact patching, both directions.'),
 ('5. Connect', 'Path patching or edge attribution between the important sites; look at attention patterns and OV/QK tables.'),
 ('6. Hypothesize', 'Write the algorithm as a small causal model with named variables.'),
 ('7. Test', 'Interchange interventions, faithfulness and completeness, off-template data, random controls.'),
 ('8. Report', 'What is explained and what is not, including error terms and the ablation used.')])

# Part 11
opener(11, 'The frontier', 'FRONTIER', 'Parameters, sparse weights and audits.')
essay('Decomposing parameters', 'PARA|METERS', [
 "Activation-based methods explain what is represented on some dataset; they do not directly explain the weights. Apollo Research's " + a('attribution-based parameter decomposition', '2501.14926') + " (Braun et al., 2025) decomposes the weights themselves into a sum of components, each used sparsely across inputs, chosen to minimize a description length of the mechanism. " + a('Stochastic parameter decomposition', '2506.20790') + " (Bushnaq et al.) made it more scalable and robust, and better at recovering ground-truth mechanisms in toy models.",
 "Goodfire, which employs several of the authors, has " + a('applied parameter decomposition', VPD) + " to language models; its results are its own claims. The promise is explanations that hold for every input, because they are about the weights rather than a sample of activations.",
 a('Bilinear MLPs', '2410.08417') + " (Pearce et al., 2024) take the same goal through architecture: a gated linear unit without an elementwise nonlinearity is a third-order tensor, and its eigendecomposition reveals interpretable low-rank structure, letting the authors find small circuits directly from weights."])
essay('Models built to be read', 'SPARSE|WEIGHTS', [
 "OpenAI's " + a('weight-sparse transformers', '2511.13653') + " (Gao et al., 2025) train models with most weights forced to zero, so each neuron has few connections, then prune to the part responsible for a task. The resulting circuits often contain neurons and residual channels for natural concepts with a few readable connections between them.",
 "Sparsity trades capability for interpretability, and scaling the model size improves the trade-off, but the authors report that keeping interpretability beyond tens of millions of non-zero parameters remains a challenge. They give preliminary results on using the method to explain existing dense models.",
 "Interpretable-by-design and post-hoc interpretation are converging: the same ideas of sparsity and locality appear in transcoders, parameter decomposition and sparse training, applied at different points in a model's life."])
essay('What labs use it for', 'AUDITS', [
 "Interpretability moved into model release processes in 2025–26. Anthropic's " + a('auditing game', '2503.10965') + " (Marks et al., 2025) trained a model with a hidden objective and gave teams the job of finding it; three of four blind teams found it, using interpretability with SAEs, behavioral attacks and training-data analysis. Anthropic has since described interpretability checks in its system cards; the details are its claims.",
 "Anthropic's " + a('introspection study', INTROSPECT) + " (Lindsey, 2025) injected concept vectors into Claude models' activations and asked whether the model noticed; the most capable models sometimes reported the injected concept, unreliably. It is an example of interpretability tools used to test claims about models' self-reports.",
 "The field's own agenda is set out in " + a('Open Problems in Mechanistic Interpretability', '2501.16496') + " (Sharkey et al., 2025), 29 authors from most of the groups in this article: conceptual and practical improvements to methods, applying them to concrete goals, and the socio-technical questions the work raises."])
lines('Open problems', [
 ('Units', 'What are the right units: features, subspaces, manifolds, parameter components?'),
 ('Completeness', 'How to explain all of a model\'s behavior, not the easy fraction.'),
 ('Attention', 'Attribution graphs still freeze attention; how to explain where it looks.'),
 ('Validation', 'Ground truth for real models; benchmarks that reward faithful rather than plausible explanations.'),
 ('Scale', 'Methods whose cost grows gently with model size and prompt length.'),
 ('Use', 'Which safety and engineering decisions interpretability can actually support today.')])

essay('Assessment', 'ASSESSMENT', [
 "Mechanistic interpretability has a settled core. The residual stream view, QK and OV circuits, direct logit attribution, activation and path patching, attribution patching and causal abstraction are well understood, with known failure modes and best practices. With them a researcher can reliably localize a behavior in a small or medium model and often explain it.",
 "Full explanations remain rare. The fully reverse-engineered networks are small or toy; the circuits in real language models explain templated behaviors approximately; attribution graphs explain part of a prompt in a replacement model, not the model itself. Superposition means every method has to choose a basis, and no choice is known to be right.",
 "The tools nonetheless work well enough to use. They find hidden objectives, explain refusals, monitor character traits and catch training data that would shift them. The open question is whether explanation can keep pace with capability; the parameter-level and sparse-by-design work of 2025–26 is the field's current bet that it can."])
shout('Closing', 'MECHA|NISMS')
lines('Glossary', [
 ('Residual stream', 'The per-token vector that every layer reads from and adds to.'), ('QK circuit', tex(r'W_Q^{\top} W_K') + ': decides where a head attends.'),
 ('OV circuit', tex('W_O W_V') + ': decides what a head moves.'), ('Logit difference', 'Correct-answer logit minus an alternative; the usual metric.'),
 ('Activation patching', 'Copying one activation between runs on two inputs to measure its effect.'), ('Denoising / noising', 'Patching clean into corrupted (sufficiency) or corrupted into clean (necessity).'),
 ('Attribution patching', 'Gradient approximation to patching every site at once.'), ('Circuit', 'A subgraph of components and edges that implements a behavior.'),
 ('Interchange intervention', 'Swapping a variable\'s representation between inputs to test a causal model.'), ('Superposition', 'More features than dimensions, stored as nearly orthogonal directions.')])
lines('Reading list', [
 ('Framework', a('Zoom In', ZOOM) + '. ' + a('Mathematical framework', FRAMEWORK) + '. ' + a('Causal abstraction', '2301.04709') + '. ' + a('Linear representations', '2311.03658')),
 ('Methods', a('Patching best practices', '2309.16042') + '. ' + a('How to use patching', '2404.15255') + '. ' + a('AtP*', '2403.00745') + '. ' + a('Tuned lens', '2303.08112')),
 ('Circuits', a('Induction heads', '2209.11895') + '. ' + a('IOI', '2211.00593') + '. ' + a('Grokking', '2301.05217') + '. ' + a('Attribution graphs', CT)),
 ('Surveys', a('Primer', '2405.00208') + '. ' + a('Practical review', '2407.02646') + '. ' + a('Quest for the right mediator', '2408.01416') + '. ' + a('Open problems', '2501.16496'))])
h.part = None
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 2.06, November 13, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written for this article from the papers, lab publications and library documentation linked throughout. arXiv identifiers were checked against arXiv and claims against the papers' abstracts; other pages were fetched directly. Results from labs and companies are reported as their claims. Figures are schematics, not data.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('2.06', 'November 13, 2026', 'Introduction to mechanistic interpretability', 'A technical introduction to mechanistic interpretability: the residual stream and QK/OV circuits, probes and lenses, ablation and activation patching, causal abstraction, attribution patching and circuit discovery, worked circuits from induction heads to modular addition, superposition and dictionaries, steering, pitfalls, tools and the frontier',
 'Article 2.06 of bitfilter: a technical introduction to mechanistic interpretability, from the transformer circuits framework, probing, the logit and tuned lens, activation and path patching, causal abstraction and DAS, attribution patching and ACDC to induction heads, IOI, grokking, sparse autoencoders, attribution graphs, steering vectors, the refusal direction, pitfalls, TransformerLens and nnsight, and parameter decomposition.',
 'MECHA|NISTIC|INTERP', 'A thick bright vertical line, the residual stream, with boxes on either side that read from it and write back to it; two of the connections are bright.', body)
os.makedirs(f'{ROOT}/issues/2/articles/06', exist_ok=True)
open(f'{ROOT}/issues/2/articles/06/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
