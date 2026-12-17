# Part 10 (assessment), glossary, reading list and colophon of article 4.03, run from gen51.py via exec().
opener(10, 'Assessment', 'STATE', 'What is settled, what is argued, what is open.')
table('Settled and open', ['Question', 'State', 'Main sources'], [
 ['Does retrieval practice beat restudy?', 'Settled; g ≈ 0.5, also in classrooms', a('Rowland', ROWLAND) + ', ' + a('Yang 2021', YANG21)],
 ['Does spacing beat massing?', 'Settled; optimal gap grows with the retention interval', a('Cepeda 2008', CEPEDA08)],
 ['Do learning styles matter?', 'Settled: no evidence for matching', a('Pashler 2008', PASHLER08)],
 ['Does the method of loci work?', 'Yes, for ordered lists; training reshapes networks', a('Dresler 2017', DRESLER17)],
 ['Does brain training transfer?', 'Largely no; disputed edge cases', a('Simons 2016', SIMONS16) + ', ' + a('Sala and Gobet', SALA19)],
 ['Which scheduling model is best?', 'Neural and FSRS-style models predict best; gains in learning untested at scale', a('SRS benchmark', SRS_BENCH) + ', ' + a('Tabibian', TABIBIAN)],
 ['Does sleep cueing help?', 'Yes, modestly, in laboratories', a('Hu 2020', HU20)],
 ['Does acoustic stimulation improve memory?', 'Physiology yes; memory uncertain', a('meta-analysis 2023', CLAS_META)],
 ['Does tACS improve older adults\' memory?', 'Promising; replication pending', a('Grover 2022', GROVER22)],
 ['Do lifestyle programs protect memory?', 'Small benefits in trials', a('FINGER', FINGER15) + ', ' + a('US POINTER', POINTER25)],
 ['Does search make us forget?', 'Original study not replicated; offloading trade-offs real', a('Camerer 2018', CAMERER18) + ', ' + a('Gilbert 2023', GILBERT23)],
 ['Does generative AI harm learning?', 'When it replaces retrieval, yes; as a tutor, it can help', a('Bastani 2025', BASTANI25) + ', ' + a('Kestin 2025', KESTIN25)],
 ['Does AI use change the brain?', 'Not established', a('Kosmyna preprint', KOSMYNA25) + ', ' + a('comment', KOSMYNA_COMMENT)]])
essay('Assessment', 'ASSESSMENT', [
 "The best-established results in this article are old and simple. Retrieving from memory strengthens it more than restudying; spreading practice over time beats massing it; deeper, meaningful processing beats shallow; sleep consolidates what was learned. Each has been replicated in hundreds of experiments and in classrooms, and each is still underused, because each makes learning feel harder than it is. The ancient art of memory turns out to have been right about structure and rehearsal, and the method of loci is one of the few techniques that changes the brain measurably in six weeks.",
 "The frontier is in three places. Scheduling algorithms have become accurate predictors of recall, fitted to hundreds of millions of reviews, but most of the evidence is about prediction, not about how much more people learn. Sleep and stimulation research has produced real but modest effects and several cautionary declines, and the most striking interventions remain in small samples of patients or in mice. Clinical research has learned to aim at people's lives rather than their test scores, with the strongest prevention evidence coming from ordinary things: exercise, hearing, vascular health, social and cognitive activity.",
 "Generative AI does not change how memory works, but it changes what it costs to avoid using it. The first trials agree with a century of memory research: when a tool does the retrieving, people do not learn; when a tool makes them retrieve, explain and practice, they learn more. The art of memory was a response to a world without external storage, and the scholarly tools of the Renaissance a response to too much of it. The design problem now is to build tools that do what the medieval reader did by habit: store less, structure more, and rehearse what matters until it becomes part of how one thinks."])
table('An evidence-ranked protocol', ['Do', 'How', 'Strength of evidence'], [
 ['Test yourself', 'Recall before rereading; answer questions without notes; check and correct', 'Very strong'],
 ['Space it', 'Review at expanding intervals; let a scheduler predict forgetting', 'Very strong'],
 ['Sleep on it', 'Study before sleep; protect sleep before tests', 'Strong'],
 ['Explain and connect', 'Ask why; relate to what you know; build schemas', 'Moderate to strong'],
 ['Interleave', 'Mix problem types and topics', 'Moderate'],
 ['Use loci for lists', 'Ordered, concrete material; practice the method', 'Strong for its purpose'],
 ['Move', 'Regular aerobic exercise', 'Moderate, mainly older adults'],
 ['Rest after learning', 'A few quiet minutes without new input', 'Moderate'],
 ['Offload intentions', 'Reminders for what to do, not for what to know', 'Moderate'],
 ['Use AI as a tutor, not an oracle', 'Have it quiz and question you; attempt before asking', 'Early trials'],
 ['Care for hearing and health', 'Treat hearing loss; vascular risk factors', 'Moderate, for prevention']],
 'Without drugs or supplements, by design. For people with diagnosed memory impairment, the clinical evidence in part 7 applies instead.')
shout('Closing', 'REMEMBER|THIS')
lines('Glossary', [
 ('Method of loci', 'Placing images of items along a familiar route and recalling them by walking it mentally.'),
 ('Savings', 'Ebbinghaus\'s measure: the reduction in time needed to relearn material.'),
 ('Testing effect', 'Retrieval practice strengthens memory more than restudying.'),
 ('Spacing effect', 'Distributed practice produces better long-term retention than massed practice.'),
 ('Desirable difficulty', 'A condition that slows learning in the moment but improves retention (Bjork).'),
 ('Storage and retrieval strength', 'How well learned versus how accessible a memory is now (Bjork and Bjork).'),
 ('Half-life', 'In HLR, the time after which recall probability falls to one half.'),
 ('Stability', 'In FSRS-style models, the time after which recall probability falls to 90 percent.'),
 ('Knowledge tracing', 'Modeling a learner\'s mastery of skills from their sequence of answers.'),
 ('Consolidation', 'The stabilization of new memories, synaptic (hours) and systems (days to years).'),
 ('Targeted memory reactivation', 'Presenting learning-related cues during sleep to bias replay.'),
 ('Errorless learning', 'Preventing errors during learning, for people who cannot remember their mistakes.'),
 ('Cognitive offloading', 'Using external action or storage to reduce cognitive demand.'),
 ('Engram', 'The physical trace of a memory in a population of neurons.'),
 ('HSAM', 'Highly superior autobiographical memory.')])
lines('Reading list', [
 ('History', a('Yates', YATES) + '. ' + a('Carruthers', CARRUTHERS) + '. ' + a('Spence', SPENCE) + '. ' + a('Blair', BLAIR) + '. ' + a('Ad Herennium III', HERENNIUM)),
 ('Foundations', a('Ebbinghaus', EBB) + '. ' + a('Murre and Dros', MURRE_DROS) + '. ' + a('Bjork and Bjork', BJORK92) + '. ' + a('Anderson and Schooler', ANDERSON_SCHOOLER) + '. ' + a('Schacter', SCHACTER99)),
 ('Techniques', a('Dunlosky 2013', DUNLOSKY) + '. ' + a('Roediger and Karpicke', ROEDIGER06) + '. ' + a('Cepeda 2008', CEPEDA08) + '. ' + a('Carpenter, Pan and Butler', CARPENTER22) + '. ' + a('Dresler 2017', DRESLER17)),
 ('Algorithms', a('HLR', HLR) + '. ' + a('MEMORIZE', TABIBIAN) + '. ' + a('SSP-MMC', YE22) + '. ' + a('SRS benchmark', SRS_BENCH) + '. ' + a('Knowledge tracing survey', ABDEL)),
 ('Sleep and brain', a('Rasch and Born', RASCH13) + '. ' + a('Hu 2020', HU20) + '. ' + a('Ngo 2013', NGO13) + '. ' + a('Ezzyat 2018', EZZYAT18) + '. ' + a('Josselyn and Tonegawa', JOSSELYN20)),
 ('Clinic', a('Cicerone 2019', CICERONE19) + '. ' + a('Woods 2012', WOODS12) + '. ' + a('Simons 2016', SIMONS16) + '. ' + a('Lancet 2024', LANCET24) + '. ' + a('US POINTER', POINTER25)),
 ('External memory and AI', a('Clark and Chalmers', CLARK_CHALMERS) + '. ' + a('Risko and Gilbert', RISKO16) + '. ' + a('Sellen and Whittaker', SELLEN10) + '. ' + a('Bastani 2025', BASTANI25) + '. ' + a('Memoro', MEMORO) + '. ' + a('Tools for thought', TTFT))])
sec('Colophon', f'''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 4.03, December 15, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written from the studies, reviews and texts linked throughout, with DOIs checked against Crossref, arXiv identifiers against arXiv and web addresses for a live page. Reported numbers are the authors' own; where an effect has failed to replicate or rests on few small studies, the text says so. Drugs and supplements are deliberately excluded, and commercial products appear only where a published study made them research objects. The demonstrations (scripts/demo51.py) fit forgetting curves to Ebbinghaus's 1885 savings data, refit half-life regression on the first {D['duolingo']['rows']:,} rows of Duolingo's public learning traces (Settles and Meeder 2016; the full data are 12.9 million rows, and the gated Anki review datasets could not be used), and compare review schedules on a synthetic learner, which illustrates a model, not people. Publication counts come from OpenAlex and measure attention, not evidence.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('4.03', 'December 15, 2026', TITLE, SUBTITLE, DESC, 'MEMORY|TECHNIQUES', 'A memory palace seen from above: fifteen rooms with furniture, and a bright route that visits one place in each.', body)
os.makedirs(f'{ROOT}/issues/4/articles/03', exist_ok=True)
open(f'{ROOT}/issues/4/articles/03/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
