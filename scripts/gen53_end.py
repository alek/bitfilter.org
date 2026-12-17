# Assessment, updating notes, glossary, reading list and colophon of article 4.05, run from gen53.py via exec().
opener(9, 'Assessment', 'STATE', 'What is settled, what is open, and how to keep the map current.')
table('Settled and open', ['Question', 'State, December 2026', 'Evidence'], [
 ['Is New York the second US AI hub?', 'Settled by company counts and funding; far behind the Bay Area in frontier training', a('CB Insights', CBI)],
 ['Do frontier labs do research in New York?', 'Yes, in post-training, evaluation, audio, world models and theory; pretraining mostly elsewhere', a('DeepMind', DM_CAREERS) + ', ' + a('Anthropic', ANTH_CAREERS)],
 ['Can a New York company train frontier models?', 'Open: Reflection\'s Beam (October 2026) is the first serious test', a('TechCrunch', REFL_BEAM)],
 ['Will world models be New York\'s specialization?', 'Open; three well-funded companies are betting on it', a('AMI', AMI) + ', ' + a('General Intuition', GI_A) + ', ' + a('Runway', RUNWAY_E)],
 ['Is NYU catching up with the leading AI universities?', 'In output growth, yes; in absolute output, not yet', 'Part 8'],
 ['Is FAIR still NYU\'s main industrial partner?', 'Shared: since 2020 Google and DeepMind together co-author more NYU AI papers than Meta', 'Part 8'],
 ['Is academic compute sufficient?', 'Improving with Empire AI Beta; Gamma due 2027', a('Empire AI', EMPIRE)],
 ['How will the RAISE Act be enforced?', 'Open until it takes effect on January 1, 2027', a('Wiley', RAISE_WILEY)],
 ['Do the quant firms contribute to open research?', 'Rarely; D. E. Shaw Research\'s Anton is the main exception', a('Anton 3', ANTON3)],
 ['Will universities keep their AI faculty?', 'Open; regional and industrial competition both intensified in 2025–26', a('Lake', LAKE_PRINCETON)]])
essay('Assessment', 'ASSESSMENT', [
 "New York became a frontier AI city in a specific way. Its machine-learning lineage runs from Bell Labs through AT&T to NYU and FAIR, and from Yahoo to Microsoft Research; for a decade after 2013 it was one of the few places where the deep-learning revolution was being made, in public, by researchers who published their code. That decade produced PyTorch, ZFNet, GLUE, contextual bandits at scale and a generation of researchers now spread across every major lab.",
 "Since 2022 the frontier has moved toward compute-intensive model training concentrated in a handful of companies, and New York has hosted their offices rather than their headquarters. The city's response has been typical of it: an applied AI economy larger than any but San Francisco's, a set of research companies betting on a different paradigm (world models), strong scientific and medical AI, a state-funded academic computing consortium, and a regulator's role through the RAISE Act.",
 "The map's most reliable feature is density. Within a few miles are two of the strongest machine-learning universities in the country, the research offices of every major lab, a private computational-science institute, the largest health systems and trading firms in the world, and a startup economy that sells to all of them. Whether that density yields frontier models of its own is the question the next five years will answer."])
essay('How to update this map', 'UPDATING', [
 "Everything here is as of December 15, 2026, and much of it will change within a year. To update it, start from primary sources: institutional faculty pages (NYU, Columbia, Cornell Tech, Microsoft Research), company announcements and careers pages, the CB Insights and Tech:NYC reports, AlleyWatch's monthly lists of New York funding rounds, and Empire AI's news page. Funding numbers should be traced to the company's own announcement or to reporting that cites it.",
 "The OpenAlex counts can be refreshed by rerunning scripts/demo53.py after deleting its cache file; the institution identifiers are listed in the script. Corporate labs' counts are lower bounds, and recent years grow as indexing catches up, so compare like periods.",
 "What this map leaves out deliberately: individual compensation, private information about people, unverified rumors of company formation and funding, and companies whose New York presence could not be confirmed from a public source. Some companies often described as New York AI companies were left out because their research or their location could not be verified."])
shout('Closing', 'NEW|YORK')
lines('Glossary', [
 ('FAIR', 'Meta\'s Fundamental AI Research lab, founded in 2013 as Facebook AI Research.'),
 ('CILVR', 'NYU\'s Computational Intelligence, Learning, Vision and Robotics lab.'),
 ('CDS', 'NYU\'s Center for Data Science, founded 2013, now a department of the Courant Institute School.'),
 ('ARNI', 'The NSF AI Institute for Artificial and Natural Intelligence, led by Columbia.'),
 ('Polymathic AI', 'The Flatiron Institute\'s project on foundation models for scientific data.'),
 ('Empire AI', 'New York State\'s academic AI computing consortium, with machines in Buffalo.'),
 ('RAISE Act', 'New York\'s 2025 Responsible AI Safety and Education Act for frontier model developers, effective 2027.'),
 ('Local Law 144', 'New York City\'s 2021 law requiring bias audits of automated hiring tools.'),
 ('World model', 'A model that predicts how an environment changes, often conditioned on actions.'),
 ('JEPA', 'Joint-embedding predictive architecture: predicting in representation space rather than input space.'),
 ('Contextual bandit', 'A learning problem in which an agent chooses actions using context and observes only the chosen action\'s reward.'),
 ('Open weights', 'A model whose trained parameters are published for others to run and modify.'),
 ('Unicorn', 'A private company valued at $1 billion or more.'),
 ('OpenAlex', 'An open index of scholarly works, authors and institutions.')])
lines('Reading list', [
 ('History', a('Shannon 1948', SHANNON) + '. ' + a('LeCun 1989', LECUN89) + '. ' + a('LeCun 1998', LECUN98) + '. ' + a('Cortes and Vapnik', CORTES95) + '. ' + a('Freund and Schapire', FREUND97) + '. ' + a('Deep Blue', DEEPBLUE)),
 ('The deep-learning decade', a('Deep learning (Nature)', NATURE_DL) + '. ' + a('ZFNet', ZFNET) + '. ' + a('PyTorch', PYTORCH) + '. ' + a('GLUE', GLUE) + '. ' + a('Taming the Monster', TAMING) + '. ' + a('NYUTron', NYUTRON)),
 ('Current research', a('V-JEPA 2', VJEPA2) + '. ' + a('Cambrian-1', CAMBRIAN) + '. ' + a('MDLM', MDLM) + '. ' + a('The Well', THEWELL) + '. ' + a('ESM3', ESM3) + '. ' + a('Robot Utility Models', RUM)),
 ('Institutions', a('Courant Institute School', COURANT_SCHOOL) + '. ' + a('ARNI', ARNI) + '. ' + a('Cornell Tech', CT_ABOUT) + '. ' + a('Flatiron Institute', FLATIRON) + '. ' + a('Microsoft Research NYC', MSR_NYC)),
 ('Ecosystem', a('NYC Emerging AI 50', CBI) + '. ' + a('AlleyWatch', ALLEYWATCH) + '. ' + a('Empire AI', EMPIRE) + '. ' + a('RAISE Act (Cooley)', RAISE_COOLEY)),
 ('Community', a('NYC Lean', LEAN_NYC) + '. ' + a('Papers We Love', PWL) + '. ' + a('Recurse Center', RECURSE) + '. ' + a('NYAS Machine Learning Symposium', NYAS_ML))])
sec('Colophon', f'''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 4.05, December 15, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written from the institutional pages, papers, company announcements and reporting linked throughout, as of December 15, 2026, with DOIs checked against Crossref, arXiv identifiers against arXiv and web addresses for a live page. Funding amounts and valuations are as reported by the companies or the press and were not independently verified; people appear only in their public professional roles. The demonstration (scripts/demo53.py) counts AI and computer-vision papers by institution and co-authorship in OpenAlex, retrieved {D['retrieved']} without any contact address; corporate labs' counts are lower bounds. The map figure is schematic: positions are approximate public addresses on a hand-drawn shoreline, not survey data.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('4.05', 'December 15, 2026', TITLE, SUBTITLE, DESC, 'NYC|AI MAP', 'A schematic street grid with bright points clustered in one corridor and a few scattered across the river.', body)
os.makedirs(f'{ROOT}/issues/4/articles/05', exist_ok=True)
open(f'{ROOT}/issues/4/articles/05/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
