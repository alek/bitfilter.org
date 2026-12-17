# Note, part 1 (the cache as an asset) and part 2 (timing) of article 3.02, run from gen38.py via exec().
TM = D['timing']; IS = D['isolation']; PT = D['plaintext']; CX = D['context']
def pc(x): return f'{x:.0%}'

essay('A note before we start', 'A NOTE', [
 "Large language model services now keep a great deal of state between requests. Article " + a('2.02', BF_KV) + " described how the key-value cache became a tiered, network-attached store: paged, indexed by prefix hashes, offloaded to host memory and SSDs, shipped between machines, partly rebuilt from cached fragments. This article asks what that store leaks, who can corrupt it, how it is being defended, and what becomes possible once caches are this large.",
 "It is a survey of the published literature from 2024 to 2026: peer-reviewed papers at NDSS, USENIX Security and ICML, preprints, vendor advisories and the providers' own documentation. Results are reported as their authors state them. Many of the 2026 papers are preprints that have not yet been reviewed, and the text says so where it matters.",
 "The demonstrations are simulations and a tiny random model that runs on a laptop in seconds. None of them sends a request to any real service. Current to December 12, 2026."])
essay('What this article leaves out', 'LEFT OUT', [
 "This is a defender's survey. It reports each paper's threat model, what it showed, the impact its authors measured and the defenses they propose. It does not reproduce attack procedures: no probing strategies, search algorithms, timing classifiers, optimization recipes for poisoned prefixes, or kernels that read leftover GPU memory. No proof-of-concept repositories are linked, even where the papers publish them.",
 "Several papers, notably the prompt-extraction attacks in part 2 and the cache-hijacking and poisoning papers in part 5, are mostly attack engineering. They are summarized from their abstracts, introductions, threat models and defense sections. Their technical cores were not reproduced or tested for this article.",
 "The demonstrations are built to show why a defense is needed, not how to attack. They simulate timing distributions with stated assumptions, measure how much cache reuse each isolation policy keeps, and show on a toy model why a stored KV row must be treated as sensitively as the text it came from."])
lines('Two years of KV-cache security', [
 ('January 2024', 'LeftoverLocals (CVE-2023-4969): GPU local memory on several vendors\' chips can be read by another process, including during LLM inference.'),
 ('March 2024', 'Token-length side channel in streamed AI assistant responses (USENIX Security 2024).'),
 ('September to November 2024', 'First timing attacks on shared prefix and semantic caches in LLM serving: EarlyBird, InputSnatch, and work on speculative decoding.'),
 ('February 2025', 'Prompt leakage through KV-cache sharing at NDSS 2025; an audit finds shared prompt caches in commercial APIs (ICML 2025).'),
 ('July to August 2025', 'Inversion of internal states to prompts (USENIX Security 2025); attacks on stored KV caches and the KV-Cloak defense; selective sharing (SafeKV).'),
 ('November 2025', 'Whisper Leak: topic inference from encrypted streaming traffic across 28 models.'),
 ('2026', 'Cache poisoning across serving frameworks (NDSS 2026); bit flips in shared blocks; hijacking position-independent reuse; poisoned reasoning caches; fine-grained private sharing (CachePrune); limits of hiding cache hits.')])

# Part 1
opener(1, 'The cache as an asset', 'SHARED|STATE', 'Why a performance feature became a security boundary.')
essay('An old lesson, a new cache', 'OLD|LESSON', [
 "Every shared cache in computing history has eventually been turned into a side channel. CPU caches gave Flush+Reload and, at the far end, Spectre. Browser caches leaked browsing history until browsers started keying them by site ('double keying'). DNS caches were poisoned. Page deduplication in hypervisors leaked memory contents across virtual machines. The pattern is always the same: two parties share a structure for efficiency, one party's activity changes its state, and the other party can observe the change.",
 "The KV cache fits the pattern exactly. Prefix caching shares computed attention state across every request that starts with the same tokens. A hit makes the response faster and cheaper, and the speed and the price are both observable. And unlike a CPU cache line, a KV block encodes the actual text of someone's prompt, plus everything the model computed about it.",
 "What is new is the scale and the incentive. A CPU cache is megabytes. A KV-cache store at a large provider is terabytes to petabytes, retained for minutes to a day, shared across machines. Caching cuts input-token prices sharply, so providers and customers both want as much sharing as possible. Security asks for the opposite."])
essay('What a KV row holds', 'A ROW', [
 "As " + a('2.02', BF_KV) + " explained, a transformer stores one key and one value vector per token per layer. At the first layer these vectors are a fixed linear function of the token's embedding: the layer normalizes the embedding and multiplies it by the key and value weight matrices. Nothing else enters. So a first-layer KV row is a deterministic encoding of one token, and anyone who has the model's weights can compute the same encoding for every word in the vocabulary and look the row up.",
 "Deeper layers mix in context. Each token's vectors depend on all the tokens before it, which makes them harder to invert directly but also richer: they encode the meaning of the passage, not just its words. Research on inverting internal states (part 4) shows that depth gives less protection than one might hope.",
 "The practical conclusion runs through this whole article. A KV cache is not an opaque performance artifact. It is the user's text in another encoding, with the model's interpretation attached. Every place it is stored, copied, shared or logged should be treated as a place where the plaintext prompt is stored."])
math('Why the first layer is a codebook', [
 ('First-layer key', r'k^{(0)}_t = \mathrm{LN}(e_{x_t})\, W_K,\qquad v^{(0)}_t = \mathrm{LN}(e_{x_t})\, W_V'),
 ('Lookup', r'\hat{x}_t = \arg\max_{w \in \mathcal{V}} \cos\!\bigl(k^{(0)}_t,\ \mathrm{LN}(e_w) W_K\bigr)'),
 ('Deeper layers', r'k^{(\ell)}_t = f_\ell\bigl(x_1, \dots, x_t\bigr),\qquad \ell \ge 1'),
 ('Cache key', r'h_i = \mathrm{H}\bigl(h_{i-1} \,\|\, x_{iB+1}, \dots, x_{(i+1)B}\bigr),\qquad h_{-1} = \mathrm{H}(\text{salt})')],
 'e<sub>w</sub> is token w\'s embedding, LN layer normalization, W<sub>K</sub> and W<sub>V</sub> the key and value weights, V the vocabulary. With open weights the first-layer table can be computed for every token, so a first-layer row identifies its token. Real models add positional rotations to keys, which the lookup must account for. The last line is the chained block key used by vLLM-style prefix caches, where a salt in the first block separates tenants.')
table('Who can observe the cache', ['Observer', 'What they see', 'Published examples'], [
 ['Another tenant of the same service', 'Latency, response order, price, cache-hit fields in the API', 'Timing and scheduling attacks (part 2)'],
 ['A network observer', 'Packet sizes and timing of encrypted streams', 'Token-length, Whisper Leak, speculative decoding (part 3)'],
 ['A co-located process on the GPU', 'Leftover device memory', 'LeftoverLocals (part 4)'],
 ['Whoever holds offloaded KV', 'Stored rows in DRAM, SSD, remote stores', 'Inversion and collision attacks (part 4)'],
 ['A tenant who can write to a shared cache', 'Nothing; they change what others are served', 'Poisoning and hijacking (part 5)'],
 ['The operator itself', 'Everything, unless the cache is keyed by a client secret or kept in an enclave', 'Confidential inference designs (part 6)']],
 'The rows are ordered roughly by how far the observer is from the data. The defenses in part 6 map onto them one to one.')
essay('The incentive to share', 'INCENTIVE', [
 "Prompt caching is now a pricing feature. The large APIs charge a fraction of the normal input price for cached tokens and keep cached prefixes for minutes to hours. OpenAI's documentation describes retention of up to 24 hours for some models, with key and value tensors held 'encrypted' in GPU-local storage. Agents that resend a long transcript at every step depend on these discounts, and serving engines compete on hit rates.",
 "Sharing is what produces hits. A cache scoped to one user only helps that user's own follow-up turns. A cache scoped to an organization also shares its system prompts and common documents. A global cache shares everything, including popular system prompts used by many customers' applications. Every step outward raises the hit rate and widens the set of people who can observe or affect each entry.",
 "So the design question is not whether to share, but at what boundary, and the published attacks are best read as measurements of what each boundary leaks. The demonstration in part 6 puts numbers on what each boundary costs in hit rate."])

# Part 2
opener(2, 'Timing', 'FAST|MEANS|SEEN', 'A cache hit is faster, and fast is observable.')
essay('Auditing the APIs', 'AUDIT', [
 "The clearest measurement of the problem came from Stanford. Gu, Li, Kuditipudi, Liang and Hashimoto's " + a('Auditing Prompt Caching in Language Model APIs', AUDIT) + " (ICML 2025) built statistical hypothesis tests for one question: does a given API cache prompts, and does it share the cache across users? Their tests compare response-time distributions for prompts that should and should not be cached, with controlled false-positive rates.",
 "They report detecting global cache sharing across users in seven API providers, including OpenAI, and disclosed the results to each provider in October 2024. They also found that timing reveals architecture: OpenAI's text-embedding-3-small showed caching behavior consistent with a decoder-only transformer, which had not been public. A cache leaks facts about the model as well as about its users.",
 "Providers' documentation today is explicit about scope. OpenAI's " + a('prompt-caching guide', OPENAI_CACHE) + " states that caches are not shared across organizations. Anthropic's " + a('documentation', CLAUDE_CACHE) + " states that organizations never share caches and that, on its own API and some cloud platforms, caches are also isolated between workspaces. The audit is a model for how outside researchers can check such statements without access to the provider's systems."])
essay('Extracting prompts from shared caches', 'EXTRACTION', [
 "Three groups showed, independently and at about the same time, that a shared prefix cache in a multi-tenant serving engine can be used to recover other users' prompts, not just to detect that they were cached. The threat model in each is a tenant who can send ordinary requests to the same engine instance as the victim and observe timing.",
 "Wu and colleagues' " + a('I Know What You Asked', PROMPTPEEK) + " (NDSS 2025, Southern University of Science and Technology and ByteDance) targets vLLM- and SGLang-style sharing. Its key observation is that a scheduler that prioritizes requests with longer cached prefixes turns the order of responses into a signal, alongside latency. The " + a('EarlyBird', EARLYBIRD) + " preprint reports a per-token hit detector with about 99% accuracy and prompt recovery of about 89% on its test setup, and black-box tests that observed caching on several online services. " + a('InputSnatch', INPUTSNATCH) + " uses prefill time, extends the idea to semantic caches that return stored answers for similar questions, and reports 87% accuracy in determining the length of a cache hit.",
 "The common lesson is that per-request latency is not the only channel. Queue order, batching and any visible price or usage field that reports cached tokens carry the same information. A " + a('2026 preprint', KVGOV) + " that surveys these attack families reports success rates up to 100% against unprotected vLLM and SGLang, and measures a cold-to-cached time-to-first-token ratio of 0.22 on an A100, so the gap is large."])
essay('Prices and usage fields', 'USAGE', [
 "Latency is a noisy channel. Billing is not. Both large APIs report cached tokens explicitly in every response: OpenAI's usage object includes " + tex(r'\texttt{cached\_tokens}') + ", and Anthropic's includes " + tex(r'\texttt{cache\_read\_input\_tokens}') + ". These fields exist so customers can see their discounts and tune prompts for reuse, and within one organization they are exactly what a developer needs.",
 "Across a trust boundary the same field would be a perfect side channel, needing no timing at all: it states how many tokens of the request were already in the cache. That is why the scope of sharing matters more than the noise in latency. When a cache is shared only within an organization, the field tells a developer what their own application did. If it were shared globally, it would tell anyone what other customers had sent.",
 "Self-hosted deployments should apply the same reasoning. Serving engines expose hit counts in metrics endpoints and sometimes in responses. In a multi-tenant deployment those counters should be per tenant and kept away from other tenants, or they will leak what salting was meant to protect."])
math('How many timings an observer needs', [
 ('Gap in log time', r'\delta = \ln t_{\text{miss}} - \ln t_{\text{hit}} = -\ln \rho'),
 ('Averaged test', r'\Pr[\text{error}] \approx \Phi\!\left(-\frac{\delta \sqrt{n}}{2\sigma}\right)'),
 ('Probes needed', r'n \approx \left(\frac{2\sigma\, z_{1-\varepsilon}}{\delta}\right)^{2}'),
 ('Salted', r'\Pr[\text{shared entry}] = 0 \;\Rightarrow\; \delta = 0 \;\Rightarrow\; \Pr[\text{error}] = \tfrac12')],
 'ρ is the hit-to-miss time ratio and σ the standard deviation of log latency. With ρ = 0.22 and σ = 0.25, δ ≈ 1.5 and one timing suffices. With ρ = 0.97 (a short cached prefix in a long prompt), δ ≈ 0.03 and thousands are needed. Random delays raise σ for every user. Salting is the only change that drives δ to zero. A simplification that treats timings as independent and lognormal.')
image('Telling a hit from a miss', 'timing', 480, f"Simulated accuracy of deciding whether a prefix was cached, against the number of timings averaged (1 to 64, log scale), with 25% multiplicative jitter on every response (scripts/demo38.py, section 1). White: a long cached prefix, hits at 0.22 of the miss time. Gray: a gap of 20%. Darker: a gap of 3%, a short prefix in a long prompt. Darkest, flat at 50%: the same long prefix when the observer's requests are salted and never share an entry. Assumed distributions, not measurements of any service.")
code('Demonstration: hits, misses and salt', f"""# scripts/demo38.py, section 1. Time to first token ~ lognormal, sigma 0.25;
# a hit's median is a fixed fraction of a miss's. The observer averages
# n log-timings and thresholds. Accuracy over 4,000 trials; 0.5 = chance.

timings averaged   """ + '  '.join(f"{n:>5d}" for n in TM['ns']) + '\n' +
 '\n'.join(f"{k:<26s}" + '  '.join(f"{v:5.2f}" for v in TM['curves'][k]) for k in TM['curves']) + f"""

random delay added to every response, 20% gap, 16 timings:
""" + '\n'.join(f"  delay up to {J:>5.0f} ms  (gap is 40 ms)   accuracy {acc:.2f}" for J, acc in TM['jitter']),
 "Two lessons. Large gaps need almost no repetition, so rate limits alone do not help. Random delays must be many times the gap before they hurt the observer much, and they slow every request. Salting changes the problem: if the observer can never share an entry with the victim, there is nothing to measure.")
essay('Hiding the hit is not enough', 'SAVINGS', [
 "If a provider wants global sharing for efficiency, can it hide hits instead of preventing them, for example by padding the latency of cached requests? Sun and Xiao's " + a('Where the Savings Go', SAVINGS) + " (preprint, November 2026) argues that it cannot, at least not by padding the hit alone. Serving engines schedule in steps and never idle while work is waiting, so the time a hit saves is passed on to every request queued behind it. Other tenants' requests finish earlier, and that is observable even if the hit itself is padded.",
 "Replaying a production trace on one vLLM instance at up to half capacity, the authors report detecting cached texts of 256 tokens or more with high confidence from a single probe, and that random delays must reach about ten times the shift before the observer's advantage falls to 0.1. They also prove a general result: whenever a rate-limited tenant benefits observably from content written by other accounts, that benefit is itself a signal.",
 "The paper's conclusion is the uncomfortable one for efficiency: hiding is a losing game, and the robust options are not to share across trust boundaries, or to share only content that is not secret. Part 6 covers both."])
table('Timing and scheduling attacks on caches', ['Work', 'Venue', 'Cache attacked', 'Reported result'], [
 [a('Prompt-caching audit', AUDIT), 'ICML 2025', 'Commercial API prompt caches', 'Global sharing detected in 7 providers; model architecture inferred'],
 [a('I Know What You Asked', PROMPTPEEK), 'NDSS 2025', 'Prefix KV cache, vLLM/SGLang style', 'Other users\' prompts reconstructed; queue order as signal'],
 [a('EarlyBird', EARLYBIRD), 'Preprint 2024–25', 'KV and semantic caches', '~99% hit detection; ~89% prompt recovery in tests'],
 [a('InputSnatch', INPUTSNATCH), 'Preprint 2024', 'Prefix and semantic caches', '87% accuracy on hit length'],
 [a('Where the Savings Go', SAVINGS), 'Preprint 2026', 'Prefix cache with hit hiding', 'Hiding fails; savings propagate through the queue']],
 'Figures as stated by the authors on their own setups; they are not comparable across rows.')
essay('Semantic caches', 'SEMANTIC', [
 "A semantic cache stores whole answers and returns them for questions that are close in embedding space, not identical. Libraries such as GPTCache and gateway products offer it to save the cost of a model call entirely. Its privacy risk is larger than a prefix cache's in one respect: a hit returns another user's actual answer, possibly containing their data, to a different user whose question was merely similar.",
 "Both InputSnatch and the " + a('Cache Me, Catch You', CACHEME) + " study (NDSS 2026) treat semantic caches as a distinct attack surface. Similarity thresholds that are loose enough to produce useful hit rates are also loose enough to be probed with paraphrases, and a poisoned entry (part 5) is served to everyone who asks something similar.",
 "The defensive rule is the same as for prefix caches, only stricter: scope the cache to one trust domain, and never let a semantic cache return content generated from one principal's private data to another principal."])
