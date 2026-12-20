# Rules of thumb, assessment, open problems, glossary, reading list and colophon of article 6.02, run from gen74.py via exec().
essay('Rules of thumb', 'RULES', [
 "<b>Spend on data before compute.</b> Filtering with a small classifier, deduplication and a structured rephrasing of the best sources are the largest gains per dollar in the 2024–26 literature; a 1B rephraser is enough (part 3). <b>Train small models long.</b> If the model will be used, overtrain it far past twenty tokens per parameter; if it will be sampled many times at test time, further still (part 2). <b>Copy a documented recipe</b> (OLMo, SmolLM, nanochat) and change one thing at a time, judged at the end of a decayed schedule (parts 4 and 9).",
 "<b>Use WSD schedules</b> so one run yields many finished models, and small batches without gradient accumulation on one GPU (part 4). <b>Use Muon for hidden matrices</b> and AdamW for the rest, expecting tens of percent, not multiples; FP8 where the hardware supports it; FP4 only with a published recipe on hardware built for it (part 5). <b>On consumer hardware, QLoRA first;</b> on one rented node, sharded full fine-tuning; across poorly connected machines, DiLoCo with Muon as the inner optimizer (parts 1 and 6).",
 "<b>Start from the newest open base model,</b> pruned and distilled if no size fits, rather than from scratch (part 7). <b>Use LoRA on all matrices with about ten times the full fine-tuning learning rate;</b> move to full fine-tuning if the dataset is large or procedural, and interpolate back toward the base if general ability suffers (part 8). <b>Keep RL for tasks with a checker</b> that the base model sometimes passes, and check results on a second model family (part 8). <b>Quantize with distillation from the full-precision model,</b> and measure tokens generated as well as accuracy (part 9)."])

table('Where budget training stands, December 2026', ['Technique', 'State of the evidence', 'Main sources'], [
 ['Overtraining small models for inference', 'Established; strengthened by test-time scaling', a('Sardana', SARDANA) + ', ' + a('Roberts', T2)],
 ['Model-based data filtering', 'Established; the largest single gain', a('DCLM', DCLM) + ', ' + a('FineWeb', FINEWEB)],
 ['Synthetic rephrasing', 'Works; small generators suffice; long-run effects unclear', a('Niklaus', SYNTH_STUDY) + ', ' + a('WRAP', WRAP)],
 ['Muon and matrix optimizers', 'Real but shrinking gain with scale; memory saving', a('Wen', FANTASTIC) + ', ' + a('Liu', MUON_SCALE)],
 ['FP8 training', 'Routine where supported', a('DeepSeek-V3', DSV3) + ', ' + a('Fishman', FP8TRILLION)],
 ['FP4 training', 'Demonstrated at 12B/10T; failure modes being mapped', a('NVFP4', NVFP4) + ', ' + a('Cim', MXFP4_NATIVE) + ', ' + a('Zhao', UFP4)],
 ['Low-communication training', 'Scales predictably; downstream parity less certain', a('Charles', DILOCO_SL) + ', ' + a('Acker', NANO_DILOCO)],
 ['Prune and distill', 'Beats scratch at limited token budgets', a('Minitron', MINITRON) + ', ' + a('Xu', PRUNE_VS)],
 ['LoRA', 'Matches full FT for small SFT and RL; fails on large or procedural data', a('Biderman', LLLF) + ', ' + a('Thinking Machines', LORA_REGRET) + ', ' + a('Dennis', PROCEDURAL)],
 ['Small-data SFT', 'Works on strong bases', a('LIMA', LIMA) + ', ' + a('s1', S1)],
 ['Cheap RLVR', 'Elicits more than teaches; family-specific effects', a('Shao', SPURIOUS) + ', ' + a('Yue', YUE)],
 ['Merging', 'Cheap and useful; gains fall as 1/k', a('TIES', TIES) + ', ' + a('Wang', MERGE_SL)],
 ['QAT by distillation', 'Preferred over plain QAT for post-trained models', a('QAD', QAD) + ', ' + a('OnlineQAT', ONLINEQAT)]])

essay('Open problems', 'OPEN', [
 "<b>Small-scale proxies.</b> Nearly every budget decision rests on small experiments predicting large ones: data rankings, optimizer comparisons, repetition counts, mixtures. DataDecide's 80 percent and the optimizer benchmarks' shrinking speedups show the proxies are useful but fallible; a theory of when a small-scale ranking transfers would be worth more than any single method. <b>Data after the human web.</b> With a third of fresh web text machine-written, how to weigh it, detect it and mix it with deliberate synthetic data is open, and matters most for small models trained on many tokens.",
 "<b>Low precision.</b> Why FP4 training diverges is being answered piece by piece (weight gradients, grid geometry, persistent hot channels); whether a recipe exists that is safe across architectures and run lengths without per-model tuning is not. <b>Adapters.</b> The boundary between what low-rank updates can and cannot learn, now drawn empirically for procedures, capacity in bits and forgetting directions, lacks a predictive theory that would choose rank, targets and learning rate in advance. <b>RL on small models.</b> How much of the gain is new skill and how much is elicitation, and why it depends so much on model family, is unsettled.",
 "<b>Evaluation.</b> Small models need benchmarks with high signal-to-noise at low capability, protected from contamination, and measured alongside cost: tokens generated, energy, latency on the target device. <b>Knowledge and delegation.</b> If small models should store skills and delegate facts, pretraining objectives and data should reflect that; LaCy's question is one of the more consequential open ones for local models."])

essay('Assessment', 'ASSESSMENT', [
 "The cost of a capable small model fell by orders of magnitude between 2019 and 2026. A GPT-2-grade model that cost tens of thousands of dollars to train in 2019 now trains for under fifty dollars in under two hours, a GPT-2-small loss target is reached in well under a minute on one node, and a single consumer card fine-tunes a 14B model. Much of the fall came from hardware and kernels; most of the rest came from data, from schedules and optimizers that waste fewer steps, from low precision, and from the habit of reusing open models instead of starting over.",
 "The research of 2025–26 is, on the whole, a research of corrections. Optimizer speedups were cut down by careful baselines; LoRA's equivalence to full fine-tuning was bounded; cheap RL was shown to elicit more than it teaches; FP4's instabilities were traced; small-model evaluations were shown to be noisy and contaminated. That is good news for a budget builder, because it turns folklore into rules with known limits, and the rules in this article are mostly of that kind.",
 "The open-model ecosystem is the decisive budget factor. The cheapest way to a good small model in 2026 is almost always to start from the newest open base of the right size, adapt it with the lightest method that works, and spend the saved money on data and evaluation. Training from scratch remains the right choice for research on training itself, for new architectures and tokenizers, and for anyone who needs to know exactly what is in the weights; for them, the speedruns and open recipes have made it more affordable than ever."])

shout('Closing', 'SMALL|IS|CHEAP|NOW')

lines('Glossary', [
 ('6ND', 'Approximate training FLOPs for a dense transformer with N parameters on D tokens.'),
 ('MFU', 'Model FLOPs utilization: achieved 6ND FLOPs per second divided by the hardware\'s peak.'),
 ('Chinchilla-optimal', 'The compute-minimizing split of parameters and tokens, roughly 20 tokens per parameter.'),
 ('Overtraining', 'Training on many more tokens than Chinchilla-optimal to get a smaller model for the same loss.'),
 ('WSD', 'Warmup-stable-decay learning-rate schedule: warm up, hold constant, decay at the end.'),
 ('Muon', 'An optimizer that orthogonalizes the momentum of each weight matrix with Newton–Schulz iterations.'),
 ('FP8, FP4, MX, NVFP4', 'Eight- and four-bit floating-point formats; MX and NVFP4 share scales across small blocks.'),
 ('ZeRO, FSDP', 'Sharding optimizer state, gradients and weights across devices.'),
 ('DiLoCo', 'Training with many local steps between synchronizations of weight deltas.'),
 ('Continued pretraining', 'Further next-token training of a base model on new-domain text.'),
 ('LoRA, QLoRA', 'Training low-rank adapters beside frozen weights; QLoRA keeps the base in 4 bits.'),
 ('DPO and successors', 'Preference optimization as a classification loss, without a reward model or RL loop.'),
 ('GRPO, RLVR', 'Reinforcement learning with group-relative advantages and verifiable rewards.'),
 ('Merging', 'Combining fine-tuned models by arithmetic on their weights.'),
 ('PTQ, QAT', 'Quantization after training, or simulated during training so weights adapt.'),
 ('Contamination', 'Evaluation data present in training data.')])

lines('Reading list', [
 ('Scaling', a('Chinchilla', CHINCHILLA) + '. ' + a('Resolving discrepancies', PORIAN) + '. ' + a('Beyond Chinchilla-optimal', SARDANA) + '. ' + a('Over-training', GADRE) + '. ' + a('Train-to-test scaling', T2) + '. ' + a('Data-constrained', MUENNIGHOFF) + '. ' + a('Precision', PRECISION_SL)),
 ('Data', a('FineWeb', FINEWEB) + '. ' + a('DCLM', DCLM) + '. ' + a('DataDecide', DATADECIDE) + '. ' + a('Deduplication', DEDUP) + '. ' + a('Synthesizing pretraining data', SYNTH_STUDY) + '. ' + a('Wild AI text', WILD_AI)),
 ('Recipes', a('Pythia', PYTHIA) + '. ' + a('OLMo 2', OLMO2) + '. ' + a('SmolLM2', SMOLLM2) + '. ' + a('SmolLM3', SMOLLM3) + '. ' + a('MobileLLM', MOBILELLM) + '. ' + a('MiniCPM', MINICPM) + '. ' + a('Cramming', CRAMMING) + '. ' + a('modded-nanoGPT', SPEEDRUN) + '. ' + a('nanochat', NANOCHAT)),
 ('Optimization', a('Muon', MUON_BLOG) + '. ' + a('Muon is scalable', MUON_SCALE) + '. ' + a('SOAP', SOAP) + '. ' + a('Fantastic optimizers', FANTASTIC) + '. ' + a('WSD and scaling', HAGELE) + '. ' + a('Small batches', SMALLBATCH)),
 ('Precision and memory', a('FP8 formats', FP8FMT) + '. ' + a('NVFP4 pretraining', NVFP4) + '. ' + a('MXFP4 on native hardware', MXFP4_NATIVE) + '. ' + a('ZeRO', ZERO) + '. ' + a('GaLore', GALORE)),
 ('Slow links', a('DiLoCo', DILOCO) + '. ' + a('DiLoCo scaling laws', DILOCO_SL) + '. ' + a('MuLoCo', MULOCO) + '. ' + a('INTELLECT-1', INTELLECT1) + '. ' + a('DeMo', DEMO)),
 ('Reuse', a('Continual pretraining strategies', CPT_SIMPLE) + '. ' + a('Minitron', MINITRON) + '. ' + a('Pruning vs. scratch', PRUNE_VS) + '. ' + a('Distillation scaling laws', DISTILL_SL)),
 ('Adaptation', a('LoRA', LORA) + '. ' + a('QLoRA', QLORA) + '. ' + a('LoRA learns less', LLLF) + '. ' + a('LoRA without regret', LORA_REGRET) + '. ' + a('LIMA', LIMA) + '. ' + a('s1', S1) + '. ' + a('DPO', DPO) + '. ' + a('SimPO', SIMPO) + '. ' + a('Spurious rewards', SPURIOUS) + '. ' + a('TIES', TIES)),
 ('Deployment and evaluation', a('GPTQ', GPTQ) + '. ' + a('QuaRot', QUAROT) + '. ' + a('QAD for NVFP4', QAD) + '. ' + a('BitNet 2B4T', BITNET2B) + '. ' + a('Signal and noise', SIGNAL_NOISE) + '. ' + a('GSM1k', GSM1K) + '. ' + a('Environmental impact of OLMo', OLMO_ENV)),
 ('In bitfilter', a('6.01 Self-distillation', BF_SELFD) + '. ' + a('5.06 AI accelerators', BF_ACCEL) + '. ' + a('3.03 GPU programming pearls', BF_PEARLS) + '. ' + a('1.12 Training and inference infrastructure', BF_INFRA) + '. ' + a('2.10 RDMA and KV-cache stores', BF_RDMA) + '. ' + a('0.09 How much weights can store', BF_STORE) + '. ' + a('5.11 Petabyte search on a budget', BF_SEARCH))])

sec('Colophon', f'''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 6.02, December 20, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Papers were found through arXiv API searches on small-model pretraining, scaling, data, optimizers, low precision, distributed training, adaptation, quantization and evaluation for 2025 and 2026, and from the reference lists of the papers found. Every arXiv identifier was checked against the arXiv API; GitHub repositories and web pages were fetched and read on December 20, 2026, and the speedrun and nanochat figures come from their READMEs on that date. Results are reported as their authors state them, mostly from abstracts and, for project pages, from their own text; we reran none of them, and setups differ between papers. Statements that the Llama 3 and Qwen3 reports describe particular token counts, and that s1's fine-tune took under an hour, summarize those documents from memory of their full text rather than their abstracts. Most 2026 sources are preprints.</dd>
    <dt>Demonstrations</dt><dd>scripts/demo74.py: memory and cost calculators with every price, utilization and power figure an explicit assumption (H100 rental ${AS['gpus']['H100 (rented)']['usd_h']}/hour, {int(AS['mfu'] * 100)} percent MFU, electricity ${AS['usd_kwh']}/kWh, overhead {AS['pue']}; activation estimates follow Korthikanti et al. and are rough); parsing of the two speedrun leaderboards; and a {EXP_MIN}-minute experiment on an Apple M4 laptop ({D['exp_device'].upper()} backend) with a {D['exp_params'] / 1e6:.1f}M-parameter byte-level transformer, which is a toy: one model size, one dataset, three learning rates per method and two seeds for pretraining, one seed for adaptation. The corpora are the Python standard library of the laptop's Python 3.9 and the text of bitfilter's own issues 0 to 4. Figures: scripts/art74.py.</dd>
    <dt>Left out</dt><dd>Mixture-of-experts models at small scale, long-context extension, tokenizer design, multimodal small models, speculative decoding and inference engines, and federated fine-tuning are mentioned briefly or not at all. Hardware is covered in 5.06 and not repeated. Vendor products are named only where a paper or open-source project is the source.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('6.02', 'December 20, 2026', TITLE, SUBTITLE, DESC, 'SMALL|MODELS|BUDGET', 'Many small stepped blocks rising in a staircase toward one tall block, drawn in light lines on black.', body)
os.makedirs(f'{ROOT}/issues/6/articles/02', exist_ok=True)
open(f'{ROOT}/issues/6/articles/02/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
