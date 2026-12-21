# Part 9 (modules over time and across owners) and the decision tables of part 10 of article 6.08, run from gen81.py.

opener(9, 'Modules over time and across owners', 'ADD|REMOVE|SHARE', 'Continual learning by adding modules, decentralized and collaborative development, data rights, and the economics of a model built from parts.')

essay('Continual learning by adding parts', 'CONTINUAL', [
 "Catastrophic forgetting, where training on a new task erases an old one, is the oldest practical argument for modules: if each task gets its own parameters, nothing is overwritten. " + a('Progressive neural networks', PROGNETS) + " (Rusu and colleagues, 2016) add a new column of layers for each task, with lateral connections to frozen earlier columns, so forgetting is impossible and transfer flows forward; the price is growth linear in the number of tasks. " + a('PathNet', PATHNET) + " (2017) evolves pathways through a fixed super-network and freezes the ones useful for earlier tasks. " + a('PackNet', PACKNET) + " (2018) prunes a network after each task and trains the freed weights on the next, packing several tasks into one set of parameters with binary masks.",
 a('Expert Gate', EXPERT_GATE) + " (Aljundi and colleagues, 2017) addressed the problem those methods leave open: at test time, which module? It trains a small autoencoder per task and sends each input to the expert whose autoencoder reconstructs it best. " + a('Supermasks in Superposition', SUPSUP) + " (Wortsman and colleagues, 2020) stores a binary mask per task over one fixed random network, and when the task is unknown infers it by optimizing a superposition of masks to minimize output entropy; a single gradient step often found the right mask among 2,500 tasks. Regularization methods such as " + a('elastic weight consolidation', EWC) + " (2017) are the non-modular alternative: protect important weights instead of separating them.",
 "For language models the same ideas reappear at larger scale. " + a('Lifelong-MoE', LIFELONG_MOE) + " (2023) adds experts as the data distribution shifts and regularizes old ones; " + a('O-LoRA', OLORA) + " (2023) learns each new task in a low-rank subspace orthogonal to earlier ones. The general trade-off has not changed since 2016: separate parameters prevent forgetting and prevent sharing; shared parameters allow transfer and allow interference. Every method chooses a point between them and needs a way to route inputs to the right parameters when the task is not labeled."])

essay('Decentralized and collaborative development', 'COLLABORATION', [
 "In 2023 Colin Raffel argued in <em>Communications of the ACM</em> for " + a('building machine learning models like open-source software', RAFFEL) + ": many contributors making small, cheap, mergeable updates to a shared model, with version control, review and continuous integration, instead of one organization retraining from scratch. " + a('Git-Theta', GIT_THETA) + " (2023) extends Git to track parameter changes at fine grain, with merges defined by model-merging methods. Much of the modular research of Parts 5 and 6 (task vectors, adapter libraries, MoErging, merging at scale) comes from that program and its collaborators.",
 "Training itself can be split. " + a('Branch-Train-Merge', BTM) + " trains experts on separate machines with no communication between them. " + a('DiPaCo', DIPACO) + " (Douillard and colleagues, 2024) co-designs a modular architecture and training method: computation is distributed by <em>paths</em> through a set of shared modules, each path trained on its own shard with DiLoCo-style infrequent synchronization, so workers can be poorly connected, heterogeneous and preemptible, and at inference only one path is executed per input. " + a('FlexOlmo', FLEXOLMO) + " (Part 2) trains experts on data that never leaves its owners. " + a('Pathways', PATHWAYS) + " (2022) was the systems side of an earlier vision of sparse, multi-task models activated by paths.",
 "The open-weight ecosystem already behaves in this way without anyone having designed it. Thousands of fine-tunes, adapters and merges of a few base models are published, recombined and re-published; " + a('MoECollab', MOECOLLAB) + " (2025) and similar proposals try to give that process a shared architecture. The research questions are those of this whole article, raised to the level of an ecosystem: whether separately trained parts compose, how to route among them, and how to tell when a combination has silently lost what one contributor added."])

essay('Data rights and removable parts', 'RIGHTS', [
 "Modularity has a governance use that has nothing to do with accuracy. If the parameters learned from a dataset live in a separable module, then removing the module removes (most of) what was learned from the data. " + a('FlexOlmo', FLEXOLMO) + " is built for this: data owners train their own experts, and users can include or exclude experts, and thus data sources, at inference without retraining. " + a('DEMix', DEMIX) + " proposed the same for domains in 2021, and SupSup-style masks offer it per task.",
 "This is weaker than it sounds. Shared parameters (attention, embeddings, the router, any shared expert) were trained with all the data, so removing an expert does not remove every trace of its data; and the 2026 lesion studies of Part 3 show that the experts a router prefers for some data are often not the ones the model needs for it. Modular removal is a practical form of opt-out, not a proof of unlearning.",
 "There is a reverse risk too. Modules travel: an adapter or task vector published for one base model can be applied by anyone who has that base, and a merge can carry a module's behavior into a model whose authors never inspected it. Merging and adapter libraries make provenance and auditing of components a real problem, analogous to software supply chains, and one the research literature has barely begun to address."])

table('The economics of modular systems', ['Approach', 'Training cost', 'Inference cost', 'Memory', 'Who can do it'], [
 ['Sparse MoE from scratch', 'Lower per unit of quality than dense', 'Low arithmetic, high communication', 'All experts resident', 'Large labs'],
 ['Upcycling a dense model', 'About half the original pre-training, reported', 'As MoE', 'As MoE', 'Anyone with the dense model and a cluster'],
 ['Branch-train experts', 'Embarrassingly parallel', 'As MoE or ensemble', 'All experts', 'Several teams, poorly connected'],
 ['Adapter per task', 'Tiny per task', 'Near base model; batched across tenants', 'Base + small deltas', 'Anyone'],
 ['Merging', 'None after fine-tuning; search optional', 'Same as one model', 'One model', 'Anyone with the fine-tunes'],
 ['Routing over models', 'Router only', 'One call, or several in a cascade', 'All candidate models (or APIs)', 'Anyone with API access'],
 ['Mixture of agents', 'None', 'Several calls per request', 'All models', 'Anyone with API access']])

opener(10, 'Decisions and assessment', 'WHEN|TO|SPLIT', 'Which form of modularity fits which problem, rules of thumb, the critiques, open problems and an assessment.')

table('When to use which', ['Situation', 'Reach for', 'Avoid', 'Why'], [
 ['Pre-training a large model with fixed compute', 'Sparse MoE, fine-grained experts, bias balancing', 'Coarse experts; heavy auxiliary losses', 'Best established quality per unit of arithmetic'],
 ['Serving at batch 1 on local hardware', 'Dense model of similar active size; or MoE with expert offloading if memory forces it', 'Large MoE kept in slow memory', 'Bandwidth, not arithmetic, sets speed'],
 ['Many customers, one base', 'Adapter per customer, batched serving', 'Full fine-tunes per customer', 'One base copy serves thousands of adapters'],
 ['Combine related fine-tunes of one base', 'Task arithmetic or TIES, λ tuned on held-out data', 'Merging unrelated bases', 'Shared basin; cheapest inference'],
 ['Combine rare or exclusive knowledge', 'Keep modules separate and route, or retrain jointly', 'Plain weight averaging', 'Averaging filters out what only one model knew'],
 ['New task, existing adapter library', 'Zero-shot routing (Arrow, PHATGOOSE) as a baseline, then a small fine-tune', 'Assuming composition will beat fine-tuning', 'Gains are real but modest'],
 ['Cut API costs', 'Cascade with a calibrated escalation signal', 'Learned routers trained on small evaluation sets', 'Most apparent specialization is noise'],
 ['Different architectures or owners', 'Fusion by distillation; CALM-style composition; cascades', 'Weight merging', 'No shared coordinate system'],
 ['Continual updates without forgetting', 'New adapters or experts per update, with a router', 'Repeated full fine-tuning', 'Separation prevents overwriting'],
 ['Data that must be removable', 'Separately trained experts (FlexOlmo pattern)', 'Claims of full unlearning', 'Shared layers still saw the data']])

lines('Rules of thumb', [
 ('Name the sparsity', 'Say whether a design is sparse in parameters, compute, gradients or combinations. Most disagreements about efficiency are about which one.'),
 ('Measure memory, not only FLOPs', 'Active parameters set arithmetic; total parameters set memory and, at small batch, latency.'),
 ('Do not read routing as meaning', 'Routing tracks representation geometry. Domain labels on experts need lesions, not activation counts.'),
 ('Share an ancestor before merging', 'Weight-space composition needs a common basin. Without one, align first or do not merge.'),
 ('Tune λ and expect it to shrink', 'The best task-arithmetic coefficient falls as tasks are added. Plain averaging is a reasonable, not optimal, default.'),
 ('Audit at the level of the claim', 'Evaluate merges on individual facts and the worst task, not averages; evaluate routers against always calling the best model.'),
 ('Replicate evaluations before routing', 'Run evaluations more than once; differences under a few points between models are often noise.'),
 ('Prefer simple sampling baselines', 'Before mixing agents or models, compare with sampling the best model several times and aggregating.'),
 ('Keep a monolithic baseline', 'For every modular method, report the dense or multitask model with the same budget. Modular wins often shrink at scale.')])
