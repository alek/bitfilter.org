# Closing, glossary, reading list and colophon of article 4.08, run from gen56.py via exec().
shout('Closing', 'MARKETS|IN LANGUAGE')
lines('Glossary', [
 ('Dominant strategy', 'A strategy that is best whatever others do; bidding one\'s value in a second-price auction.'),
 ('VCG', 'Vickrey–Clarke–Groves mechanism: allocate efficiently, charge each participant the externality imposed on others.'),
 ('GSP', 'Generalized second-price auction for ranked ad slots; not truthful, but with an equilibrium matching VCG revenue.'),
 ('Proxy bidding', 'eBay\'s system of bidding automatically up to a stated maximum; an implementation of a second-price auction.'),
 ('Two-sided market', 'A platform serving two groups that value each other, where the split of prices between sides matters.'),
 ('Lemons problem', 'Akerlof: hidden quality lowers prices to average quality and drives out good sellers.'),
 ('Exposure game', 'A model of creators choosing content to maximize the exposure a recommender gives them.'),
 ('Performative prediction', 'Prediction that changes the outcomes it predicts, such as rankings that shape supply.'),
 ('Bayesian persuasion', 'Design of a signal by a sender who commits in advance, to influence a rational receiver.'),
 ('Preference elicitation', 'Querying participants for the parts of their preferences a mechanism needs.'),
 ('Generative social choice', 'Social choice over open-ended text outcomes, with LLMs implementing generation and preference-prediction oracles.'),
 ('Peer prediction', 'Paying reports according to how well they predict peers\' reports, to make honest effort an equilibrium without ground truth.'),
 ('Differentiable economics', 'Learning mechanisms as neural networks trained for revenue or welfare subject to incentive constraints.'),
 ('Data Shapley', 'A datum\'s average marginal contribution to model performance over subsets of the data.'),
 ('Personhood credential', 'A credential proving that its holder is a real person, without identifying them.'),
 ('LMSR', 'Hanson\'s logarithmic market scoring rule, an automated market maker with bounded loss.'),
 ('Monoculture', 'Many decision-makers relying on the same model, correlating their decisions and errors.')])
lines('Reading list', [
 ('Market design', a('Roth 2002', ROTH02) + '. ' + a('Milgrom 2004', MILGROM04) + '. ' + a('Milgrom 2019', MILGROM19) + '. ' + a('Edelman, Ostrovsky and Schwarz', EOS) + '. ' + a('Einav, Farronato and Levin', EFL)),
 ('Internet markets', a('Bajari and Hortaçsu', BAJARI04) + '. ' + a('Tadelis', TADELIS) + '. ' + a('Levin', LEVIN11) + '. ' + a('Brynjolfsson, Hui and Liu', BHL19)),
 ('Abundance', a('Zhou and Lee', ZHOU_LEE) + '. ' + a('Demirci, Hannane and Zhu', DHZ) + '. ' + a('Yao et al.', YAO24) + '. ' + a('Taitler and Ben-Porat', BRAESS) + '. ' + a('Doshi and Hauser', DOSHI)),
 ('Discovery', a('Hron et al.', HRON) + '. ' + a('Jagadeesan, Garg and Steinhardt', JAGADEESAN) + '. ' + a('Mladenov et al.', MLADENOV) + '. ' + a('Kamenica and Gentzkow', KG11) + '. ' + a('Hagiu, Teh and Wright', HTW22)),
 ('Mechanisms in language', a('Generative social choice', GSC) + '. ' + a('Tessler et al.', TESSLER) + '. ' + a('Generative peer prediction', GPP) + '. ' + a('Soumalias et al.', SOUMALIAS) + '. ' + a('RegretNet', REGRETNET)),
 ('Data and attribution', a('Bergemann and Bonatti', BB19) + '. ' + a('Acemoglu et al.', AMMO) + '. ' + a('Agarwal, Dahleh and Sarkar', ADS) + '. ' + a('Fan, Rotello and Karimireddy', FAN) + '. ' + a('Wang et al.', WANG_COPY)),
 ('Trust and judgment', a('He, Hollenbeck and Proserpio', HHP) + '. ' + a('Personhood credentials', PHC) + '. ' + a('C2PA', C2PA) + '. ' + a('Wolfers and Zitzewitz', WZ04) + '. ' + a('ForecastBench', FBENCH)),
 ('In bitfilter', a('1.07 The economics of AI agents', BF_AGENTS) + '. ' + a('3.02 Epistemic analytics', BF_EPI) + '. ' + a('1.16 Generative retrieval', BF_GENRET) + '. ' + a('2.05 Causal inference', BF_CAUSAL))])
sec('Colophon', f'''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 4.08, December 15, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written from the papers linked throughout, with DOIs checked against Crossref, arXiv identifiers against arXiv and web addresses for a live page. Reported numbers are the authors' own; venues are given only where confirmed. Agents, collusion, labor, web traffic and data licensing are treated in depth in article 1.11 and ad auctions for generated text in 3.02, and are summarized here only where needed. Part 7's designs and the roadmap in part 8 are extrapolations, labeled as such. The demonstrations (scripts/demo56.py) are a model-based marketplace with free AI supply, whose numbers follow from stated assumptions and are not data; one local model ({AU['model']}, reasoning off) bidding in auctions described five ways, ten values each at temperature 0 plus 30 sampled replies, a small sample from one small model, one of whose sampled replies was not a usable number; and OpenAlex phrase counts normalized by all works per year, because the index's coverage roughly doubled in 2025–26. The model ran in under a second and the bidding in about three minutes.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('4.08', 'December 15, 2026', TITLE, SUBTITLE, DESC, 'AI|MARKETS', 'A ladder of bids on the left; on the right a dense field of identical small marks presses against a narrow gate through which a few items pass.', body)
os.makedirs(f'{ROOT}/issues/4/articles/08', exist_ok=True)
open(f'{ROOT}/issues/4/articles/08/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
