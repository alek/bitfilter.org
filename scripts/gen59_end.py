# Closing, glossary, reading list and colophon of article 4.11, run from gen59.py via exec().
shout('Closing', 'FOLLOW|THE MONEY')
lines('Glossary', [
 ('ARR, run rate', 'Annual recurring revenue; run-rate revenue annualizes a recent period, usually a month. Neither is GAAP revenue.'),
 ('Post-money valuation', 'The price per share of a round times all shares outstanding after it; overstates fair value when the new shares carry preferences.'),
 ('SAFE', 'Simple agreement for future equity: a seed instrument that converts into shares at a later priced round.'),
 ('Pro rata', 'An investor\'s right to keep its ownership percentage by investing in later rounds.'),
 ('Liquidation preference', 'The right of preferred holders to be paid back, often 1x their investment, before common shareholders in a sale.'),
 ('Participating preferred', 'Preferred stock that takes its preference and then shares in the remaining proceeds as well.'),
 ('Down round', 'A round priced below the previous one.'),
 ('Bridge', 'A smaller financing, often convertible, between priced rounds.'),
 ('Tender offer', 'A company-organized purchase of existing shares from employees and early investors.'),
 ('Unicorn round', 'In PitchBook\'s usage, a round at a post-money valuation of $1 billion or more.'),
 ('Venture growth', 'PitchBook\'s stage for late financings of mature private companies.'),
 ('License-and-hire', 'A deal in which a company licenses a startup\'s technology and hires its leaders without acquiring it; also called a reverse acquihire.'),
 ('Form D', 'The notice a company files with the SEC when it sells securities in a private offering.'),
 ('Neocloud', 'A cloud provider specialized in GPU capacity for AI, such as CoreWeave, Crusoe or Nscale.'),
 ('sup F', 'The largest Chow statistic over candidate break dates; Andrews\'s test for a break at an unknown date.'),
 ('Two-way fixed effects', 'A decomposition of panel data into unit effects, time effects and residuals.')])
lines('Reading list', [
 ('Data', a('PitchBook-NVCA Venture Monitor', NVCA_Q3) + '. ' + a('KPMG Venture Pulse', KPMG_Q3) + '. ' + a('Crunchbase Q3 2026', CB_Q3) + '. ' + a('Carta, via SaaStr', SAASTR_CARTA) + '. ' + a('Stanford AI Index', AIINDEX) + '. ' + a('Ritter IPO data', RITTER)),
 ('Validation', a('Census BTOS', CENSUS_AI) + '. ' + a('Census working paper', CES_AI) + '. ' + a('Ramp AI Index', RAMP_AI) + '. ' + a('Stripe 2025 letter', STRIPE_LETTER) + '. ' + a('Bessemer', BVP) + '. ' + a('Sequoia, $600B', SEQ600) + '. ' + a('Epoch AI', EPOCH_REV)),
 ('Venture economics', a('Gompers and Lerner', GOMPERS_LERNER) + '. ' + a('Lerner and Nanda', LERNER_NANDA) + '. ' + a('Kerr, Nanda and Rhodes-Kropf', KNRK) + '. ' + a('Kaplan and Schoar', KAPLAN_SCHOAR) + '. ' + a('Harris, Jenkinson and Kaplan', HJK) + '. ' + a('Gornall and Strebulaev', GORNALL)),
 ('Cycles', a('Nanda and Rhodes-Kropf', NRK13) + '. ' + a('Ewens, Nanda and Rhodes-Kropf', ENRK18) + '. ' + a('Pástor and Veronesi', PASTOR) + '. ' + a('Perez', PEREZ) + '. ' + a('Janeway', JANEWAY)),
 ('Methods', a('Chow', CHOW) + '. ' + a('Andrews', ANDREWS) + '. ' + a('Newey and West', NEWEY_WEST) + '. ' + a('Gabaix', GABAIX09) + '. ' + a('Gabaix and Ibragimov', GABAIX_IBR)),
 ('AI and productivity', a('Eloundou et al.', ELOUNDOU) + '. ' + a('Brynjolfsson, Li and Raymond', BLR) + '. ' + a('Acemoglu', ACEMOGLU)),
 ('In bitfilter', a('3.05 New York', BF_NYC) + '. ' + a('3.08 Marketplaces', BF_MARKETS) + '. ' + a('1.07 Economics of AI agents', BF_AGENTS) + '. ' + a('1.08 AI infrastructure', BF_INFRA) + '. ' + a('2.05 Causal inference', BF_CAUSAL))])
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 4.11, December 15, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written from data providers' reports, company announcements, press coverage, statistical releases and the economics literature, all linked; DOIs were checked against Crossref and web addresses for a live page that states the figure cited. Funding amounts, valuations and revenue figures are as reported by the companies or by the linked press, which often cites unnamed sources; run-rate revenue is not audited revenue. Where providers disagree, the article says which one it uses. Pages that refuse automated requests (Carta, Axios, some publishers) are cited through other sources that report the same figures. The figures as of mid-December 2026 will be revised; treat them as a snapshot.</dd>
    <dt>Data and code</dt><dd>scripts/demo59.py runs in a few seconds on scripts/demo59_data/: quarterly deal values for 2020Q1–2026Q3 transcribed from the chart labels of KPMG's Venture Pulse Q3'26 (PitchBook data as of October 14, 2026), FRED series for the Fed funds rate, the Nasdaq Composite and Census business applications, and PitchBook-NVCA's annual US series. The SEC's Form D data sets were the first choice but the SEC refused requests without a contact email address, which this project does not send. All results are descriptive; samples are small; the regressions identify associations, not causes. Figures: scripts/art59.py.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('4.11', 'December 15, 2026', TITLE, SUBTITLE, DESC, 'STARTUPS|2026', 'Many short bars on a dim grid of small squares, with three bars rising far above the rest.', body)
os.makedirs(f'{ROOT}/issues/4/articles/11', exist_ok=True)
open(f'{ROOT}/issues/4/articles/11/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
