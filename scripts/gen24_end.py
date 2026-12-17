# Part 16 and colophon of article 1.12, run from gen24.py via exec().
opener(16, 'Open problems', 'OPEN|PROBLEMS', 'Twelve problems for the next machine room.')
lines('Training', [
 ('1. Recovery at a million GPUs', 'Failure intervals fall with scale toward minutes; recovery must fall to seconds, without stopping the job.'),
 ('2. Silent corruption', 'Detection is costly and incomplete; its effects on what a model learns are barely understood.'),
 ('3. Fail-slow', 'Stragglers have many causes, most not hardware; finding the one slow rank among thousands is still manual.'),
 ('4. Diagnostics for new chips', 'Each generation brings new faults before it brings the tools to find them.'),
 ('5. Congestion control', 'Ethernet for synchronized AI flows works with custom fixes; standard transports are unproven at scale.'),
 ('6. Power quality', 'Synchronous swings of tens of megawatts at grid-resonant frequencies need shared specifications and telemetry.')])
lines('Training and serving', [
 ('7. Multi-site training', 'Low-communication methods work at billions of parameters; frontier-scale evidence is unpublished.'),
 ('8. Low precision at length', 'FP8 fails late and FP4 is new; short runs cannot certify long ones.'),
 ('9. RL systems', 'Colocate or disaggregate, synchronous or stale: no consensus, and staleness changes what is learned.'),
 ('10. The KV cache lifecycle', 'Eviction, tiering, compression and reuse conflict, and agents make the cache a session store.'),
 ('11. Wide-EP synchronization', 'Serving a mixture of experts across a rack revives the straggler problem of training.'),
 ('12. Measurement', 'Energy boundaries differ by 2.4 times, real traces are scarce, and most speedups are measured on synthetic load.')])
essay('Assessment', 'ASSESSMENT', [
 "The most important development since 2024 is candor. Meta, ByteDance, Google, Alibaba, DeepSeek and Microsoft have published failure rates, network designs, power traces and even serving costs that were trade secrets a few years earlier. The field now has numbers: 466 interruptions in 54 days, a projected failure every fourteen minutes at 131,072 GPUs, 0.24 Wh per prompt, $87,072 a day.",
 "The second is that the problems have moved from the model to the system, and from the chip to the boundaries between chips, racks, buildings and the grid. Training at scale is now a reliability problem first; serving is a memory and scheduling problem first. The decisive engineering is in software: detection, elastic recovery, schedulers and caches.",
 "The third is convergence. Reinforcement learning brings serving into training; wide expert parallelism brings training's straggler problem into serving; agents turn a stateless request service into a stateful one. The next generation of infrastructure will likely be designed for both at once, and the hardest open problems, silent corruption, power quality and measurement, belong to neither alone."])
shout('Closing', 'AI|INFRA')
lines('Glossary', [
 ('MFU', 'Model FLOPs utilization: the share of peak arithmetic spent on the model.'), ('ETTR / goodput', 'Share of wall-clock time, or of requests, that counts as useful.'),
 ('SDC', 'Silent data corruption: wrong results without an error.'), ('Straggler', 'A slow participant that holds back a synchronous job.'),
 ('Checkpoint', 'A saved copy of training state to restart from.'), ('RoCE', 'RDMA over Converged Ethernet: direct memory access across an Ethernet network.'),
 ('Prefill / decode', 'Processing the prompt / generating tokens one by one.'), ('KV cache', 'Stored attention keys and values for earlier tokens.'),
 ('TTFT / TPOT', 'Time to first token / time per output token.'), ('Expert parallelism', 'Spreading a mixture-of-experts model\'s experts across GPUs.')])
lines('Reading list: training', [
 ('Failures', a('Llama 3', LLAMA3) + '. ' + a('Meta RSC reliability', RSC) + '. ' + a('ByteRobust', BYTEROBUST) + '. ' + a('MegaScale', MEGASCALE)),
 ('Corruption and stragglers', a('Gemini 2.5', GEMINI25) + '. ' + a('SDC in LLM training', '2502.12340') + '. ' + a('FALCON', '2410.12588') + '. ' + a('Delta GPUs', '2503.11901')),
 ('Networks and power', a('Meta RoCE', META_ROCE) + '. ' + a('Alibaba HPN', HPN) + '. ' + a('Power stabilization', POWER) + '. ' + a('DiLoCo', '2311.08105'))])
lines('Reading list: serving', [
 ('Engines', a('PagedAttention', '2309.06180') + '. ' + a('Sarathi-Serve', '2403.02310') + '. ' + a('DistServe', '2401.09670') + '. ' + a('Mooncake', '2407.00079')),
 ('Models and load', a('DeepSeek-V3', '2412.19437') + '. ' + a('DeepSeek inference day', DEEPSEEK_DAY6) + '. ' + a('TraceLab', '2606.30560') + '. ' + a('SCBench', '2412.10319')),
 ('Energy', a('Google per-prompt energy', '2508.15734') + '. ' + a('ML.ENERGY', '2505.06371') + '. ' + a('Where do the joules go?', '2601.22076'))])
h.part = None
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 1.12, November 11, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written for this article from the papers, engineering reports and primary documents linked throughout. arXiv identifiers were checked against arXiv and DOIs against Crossref; company pages were fetched directly. Company figures are reported as claims.</dd>
    <dt>Data</dt><dd>Training-goodput and serving simulations run locally in Python (inf24.py, in the article's source).</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('1.12', 'November 11, 2026', 'Large-scale AI training and inference infrastructure', 'The hard problems of large-scale AI training and inference infrastructure since 2024: failures, silent corruption, stragglers, checkpoints, networks, parallelism and precision, power and the grid, training across sites, reinforcement learning, serving engines, the KV cache, mixture-of-experts serving, reasoning and agents, energy and cost, with our own simulations',
 'Article 1.12 of bitfilter: research since 2024 on running AI training and inference at scale, from failures, silent data corruption, networks and power to serving engines, the KV cache, expert parallelism, agents and energy per prompt.',
 'AI|INFRA', 'A grid of server racks seen from above, with a few bright racks where failures and hot spots are.', body)
os.makedirs(f'{ROOT}/issues/1/articles/12', exist_ok=True)
open(f'{ROOT}/issues/1/articles/12/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
