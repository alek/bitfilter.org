# Assessment, glossary, reading list and colophon of article 3.02, run from gen38.py via exec().
h.part = None
essay('Assessment', 'ASSESSMENT', [
 "The KV cache followed the path of every shared cache before it. It was built for speed, shared for economy, and then found to leak through timing, queue order, prices and memory residue. Within two years, published work showed other users' prompts reconstructed from shared prefix caches, stored caches inverted back into text, encrypted streams classified by topic, and shared or reused caches poisoned so that clean-looking text carried someone else's influence.",
 "The defenses are mostly known and mostly cheap. Key caches by trust domain with strong hashes, and share across domains only what is public. Encrypt KV at rest and in transit, zero memory on free, checksum shared blocks, and bind the producing context into every reuse key. The leading providers document organization or workspace scoping, and open-source engines now ship salts and SHA-256 by default. What is not cheap is giving up cross-tenant reuse, and the attempts to keep it, by hiding hits or sharing selectively, have so far come with caveats rather than guarantees.",
 "The larger story is that caches are becoming storage: knowledge bases loaded once, facts stored as key-value pairs, caches shared between models and reused across tasks. That turns questions of side channels into questions of access control, provenance and retention, the same questions databases answered decades ago. The difference is that this data is written in the model's own representation, can be read back as text by anyone with the weights, and carries influence that text filters cannot see."])
shout('Closing', 'CACHE|IS|TEXT')
lines('Glossary', [
 ('KV cache', 'Keys and values of earlier tokens kept so each new token need not recompute them; see 2.02.'),
 ('Prefix cache', 'Reuse of KV blocks for requests that begin with the same tokens, keyed by a hash chain.'),
 ('Semantic cache', 'A cache that returns a stored answer for a similar question, judged by embedding distance.'),
 ('Position-independent reuse', 'Reusing a text chunk\'s KV wherever the chunk appears, not only as a prefix.'),
 ('Cache salt', 'A per-tenant value mixed into the first block\'s hash so tenants never share entries.'),
 ('Side channel', 'Information leaked through a system\'s behavior, such as timing or sizes, rather than its outputs.'),
 ('Inversion', 'Recovering a model\'s input from its internal states or cache.'),
 ('Poisoning', 'Writing cache entries that change what other users are served.'),
 ('TTFT', 'Time to first token; it is shorter on a cache hit.'),
 ('Enclave', 'A hardware-isolated, attested environment whose memory the host operator cannot read.')])
lines('Reading list', [
 ('Timing', a('Auditing prompt caching', AUDIT) + '. ' + a('I Know What You Asked', PROMPTPEEK) + '. ' + a('EarlyBird', EARLYBIRD) + '. ' + a('InputSnatch', INPUTSNATCH) + '. ' + a('Where the Savings Go', SAVINGS)),
 ('Traffic', a('What Was Your Prompt?', KEYLOG) + '. ' + a('Whisper Leak', WHISPER) + '. ' + a('When Speculation Spills Secrets', SPEC)),
 ('Reading caches', a('Shadow in the Cache', SHADOW) + '. ' + a('Depth Gives a False Sense of Privacy', DEPTH) + '. ' + a('LeftoverLocals', LEFTOVER_BLOG)),
 ('Integrity', a('Cache Me, Catch You', CACHEME) + '. ' + a('Bit flips in shared blocks', BITFLIP) + '. ' + a('HijackKV', HIJACK) + '. ' + a('Reasoning-cache poisoning', R2ECAP)),
 ('Defenses', a('vLLM cache salts', VLLM_SALT) + '. ' + a('SafeKV', SAFEKV) + '. ' + a('CachePrune', CACHEPRUNE) + '. ' + a('Secure prompt caching (Tinfoil)', TINFOIL) + '. ' + a('MaaS security systematization', SOK)),
 ('Large caches', a('Cache-augmented generation', CAG) + '. ' + a('KBLaM', KBLAM) + '. ' + a('Memory³', MEMORY3) + '. ' + a('DroidSpeak', DROIDSPEAK))])
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 3.02, December 12, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written from the papers, advisories and provider documentation linked throughout; results are the authors' own. Several 2026 works are unreviewed preprints. Attack papers were summarized from their abstracts, threat models and defense sections; no attack was reproduced or tested, and no proof-of-concept code is linked. The demonstrations (scripts/demo38.py) are simulations and a tiny random model, run in seconds on a laptop, and contact no service.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('3.02', 'December 12, 2026', 'KV-cache security: prompt leakage, cache side channels, inversion, poisoning and isolation in shared LLM serving',
 'A survey of published work on the security and privacy of LLM key-value caches: timing and scheduling side channels in shared prefix and semantic caches, traffic analysis of streamed responses, inversion of stored caches and hidden states, GPU memory residue, poisoning and hijacking of shared and position-independent caches, defenses from salting to enclaves, and what very large caches make possible, with small demonstrations',
 'Article 3.02 of bitfilter: KV-cache security and privacy in LLM serving. Prompt-caching audits, PromptPeek, EarlyBird, InputSnatch, Whisper Leak, speculative-decoding side channels, KV-cache inversion and KV-Cloak, LeftoverLocals, Cache Me Catch You, bit flips in shared blocks, HijackKV, reasoning-cache poisoning, cache salts, SafeKV, CachePrune, confidential inference, cache-augmented generation, KBLaM, Memory3 and DroidSpeak.',
 'CACHE|LEAKS', 'A grid of cache blocks; a few bright blocks trail dotted lines toward the edge.', body)
os.makedirs(f'{ROOT}/issues/3/articles/02', exist_ok=True)
open(f'{ROOT}/issues/3/articles/02/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
