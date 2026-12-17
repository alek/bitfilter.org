# Assessment, glossary, reading list and colophon of article 2.11, run from gen35.py via exec().
h.part = None
essay('Is he still relevant?', 'ASSESSMENT', [
 "By every measure used here, yes, though not as the founder of a school. Since 2000 the field has split into reading wars (resolute against traditional, continuity against rupture), problem-led research that uses his ideas without much exegesis (rule-following, hinge epistemology, ordinary language, aspect perception), and receptions in other disciplines and traditions that make him a political, ethical, literary or anti-philosophical thinker. The counts show steady output across all of them, and growth in hinges and in AI.",
 "His poignant questions are the ones about the limits of explanation: what it is to follow a rule, what makes a claim meaningful, where justification ends, and what makes two people's words mean the same. Each has become sharper since 2020, for social reasons (deep disagreement, polarization) and technical ones (systems trained on human language). Language models are almost an experiment designed to test 'meaning is use'. The experiment has not settled anything, but it has made his distinctions practical: conformity and following, use and its textual residue, mechanism and criteria, training and participation.",
 "On realism he remains the philosopher who declined the question, and the most interesting recent positions (contextual realism, quietism, global expressivism) are ways of declining it carefully. The early and late question has turned out less like 'which Wittgenstein was right' and more like 'which method was he using'. On that, the resolute and methodological readings have changed the field for good. What survives most clearly is the method: look at how words are used, notice when a picture holds us captive, and resist the urge to explain where description is what is needed."])
shout('Closing', 'NOTHING|IS HIDDEN')
lines('Glossary', [
 ('Resolute reading', 'Reading the Tractatus\'s nonsense as plain nonsense, with no ineffable truths behind it (Diamond, Conant).'),
 ('Ineffabilism', 'The view that the Tractatus shows truths about logic and the world that cannot be said.'),
 ('Language game', 'A simplified or actual activity in which words are used; for Kuusela, an object of comparison.'),
 ('Form of life', 'The shared practices and natural reactions within which language games make sense.'),
 ('Kripkenstein', 'Kripke\'s skeptical reading of the rule-following remarks and its "skeptical solution".'),
 ('Quus', 'A function that agrees with addition on all past cases and diverges afterward.'),
 ('Hinge', 'A proposition or certainty exempt from doubt that makes doubt and inquiry possible (On Certainty §341).'),
 ('Grammar', 'The rules for the use of words, which for the later Wittgenstein philosophy describes.'),
 ('Family resemblance', 'Overlapping similarities among things that share no single common feature.'),
 ('Aspect seeing', 'Seeing something as something, as with the duck-rabbit.'),
 ('Quietism', 'The view that philosophy should dissolve, not answer, metaphysical questions.'),
 ('Antiphilosophy', 'Badiou\'s term for thinkers who deny philosophy\'s claim to truth in favor of an act.')])
lines('Reading list', [
 ('Overviews', a('Stanford Encyclopedia: Wittgenstein', SEP_W) + '. ' + a('Rule-following', SEP_RULE) + '. ' + a('Private language', SEP_PRIV) + '. ' + a('Mathematics', SEP_MATH)),
 ('Texts', a('Wittgenstein Source', WSOURCE) + '. ' + a('Bergen open access', WAB_OA) + '. ' + a('Moore\'s lecture notes', MOORE_NOTES) + '. ' + a('Tractatus, side by side', KLEMENT)),
 ('Early and late', a('The New Wittgenstein', NEWW) + '. ' + a('Was He Trying to Whistle It?', WHISTLE) + '. ' + a('Bronzo\'s survey', BRONZO) + '. ' + a('The Logical Alien', ALIEN) + '. ' + a('Kuusela 2019', KUUSELA19)),
 ('Rules and certainty', a('McDowell 1984', MCDOWELL84) + '. ' + a('Kusch 2006', KUSCH) + '. ' + a('Ginsborg 2011', GINSBORG) + '. ' + a('Moyal-Sharrock 2021', MS21) + '. ' + a('Ranalli 2018', RANALLI)),
 ('Realism', a('Forster 2004', FORSTER) + '. ' + a('Price 2013', PRICE13) + '. ' + a('Benoist 2021', BENOIST) + '. ' + a('Williamson 2007', WILLIAMSON07) + '. ' + a('Hacker\'s reply', HACKER09)),
 ('Beyond', a('Floyd and Putnam on Gödel', FLOYD_PUTNAM) + '. ' + a('Crary 2016', CRARY16) + '. ' + a('Zerilli 2016', ZERILLI) + '. ' + a('Moi 2017', MOI) + '. ' + a('Braver 2012', BRAVER)),
 ('Machines', a('Shanahan 2024', SHANAHAN_TALK) + '. ' + a('Simulacra as conscious exotica', SHANAHAN_EXOTICA) + '. ' + a('The bewitching AI', BEWITCH) + '. ' + a('LLMs and the space of reasons', SPACE_REASONS))])
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 2.11, December 12, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written from the works linked throughout, with references checked against Crossref and arXiv. Quotations from the Tractatus use C. K. Ogden's 1922 translation. Other quotations are from the standard English translations and are given section numbers so they can be checked against any edition. Summaries of recent papers on language models are based on their abstracts and published descriptions. Publication counts come from the OpenAlex index. The demonstrations (scripts/demo35.py) are small and run in seconds.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('2.11', 'December 12, 2026', 'Wittgenstein since 2000: resolute readings, rule-following, hinge epistemology, realism and language models',
 'How Wittgenstein has been read in analytic and continental philosophy since 2000: the Nachlass opened, the resolute reading and its critics, early and late, Kripkenstein and the normativity of meaning, hinge epistemology, realism and quietism, aspects, mathematics, ethics and politics, French and German receptions, and his questions put to language models, with small demonstrations',
 'Article 2.11 of bitfilter: the reception of Ludwig Wittgenstein since 2000. The Bergen Nachlass, the New Wittgenstein and resolute readings, Hacker, Kuusela, The Logical Alien, Kripke and rule-following, McDowell, Kusch, Ginsborg, Brandom, hinge epistemology (Moyal-Sharrock, Wright, Pritchard, Coliva), realism (Forster, Putnam, Price, Sider, Williamson, Benoist, Gabriel), Cavell, Badiou, Bouveresse, Heidegger, and Wittgenstein and large language models.',
 'WITTGENSTEIN|SINCE 2000', 'A thread spun from short, overlapping fibers; no single fiber runs its whole length.', body)
os.makedirs(f'{ROOT}/issues/2/articles/11', exist_ok=True)
open(f'{ROOT}/issues/2/articles/11/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
