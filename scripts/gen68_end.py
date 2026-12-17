# Closing, glossary, sources of the map, reading list and colophon of article 5.08, run from gen68.py via exec().
shout('Closing', 'THE LONG|TAIL')
lines('Glossary', [
 ('Long tail', 'The many small items of a skewed distribution, here the early and mid-stage companies below the headline few.'),
 ('Power law', 'A distribution whose tail falls off as a power of size, so that a few outcomes dominate the total.'),
 ('Pre-seed, seed, Series A and B', 'Conventional names for successive priced or unpriced financing rounds, from the first outside money to the first growth rounds.'),
 ('Accelerator', 'A fixed-term program that admits cohorts of startups, gives mentoring and sometimes money, and ends with a demo day.'),
 ('Equity-free', 'An accelerator or program that takes no shares in the companies it supports.'),
 ('AI-native service firm', 'A company that sells a completed service (books kept, contracts drafted) delivered mostly by software.'),
 ('Vertical software', 'Software built for one industry\'s workflows rather than for a horizontal function.'),
 ('Earned-wage access', 'Letting workers draw wages they have earned before payday.'),
 ('MRV', 'Measurement, reporting and verification, the evidence that a climate claim such as carbon removal is real.'),
 ('Flexibility', 'The ability of loads, batteries and generators to shift when they consume or produce power, sold to grid operators.'),
 ('Dual use', 'Technology with both civilian and defense applications.'),
 ('SBIR', 'The US Small Business Innovation Research program of federal R&D grants to small firms.'),
 ('Up or out', 'The pattern in which young firms either grow quickly or exit.')])
table('Where the companies came from', ['List', 'What it is', 'Date', 'Companies in the map'], [
 [a(lab, SRC[k]), {'afr9': 'Equity-free accelerator, Africa', 'afr10': 'Equity-free accelerator, Africa', 'za26': 'Equity-free accelerator, South Africa', 'latcy': 'Equity-free accelerator, Latin America', 'latai': 'Equity-free accelerator, Spanish-speaking Latin America', 'br': 'Equity-free accelerator, Brazil', 'brnat': 'Equity-free accelerator, nature and climate', 'mena': 'Equity-free accelerator, MENA and Türkiye', 'energy': 'Equity-free accelerator, Europe and North America', 'in25': 'Equity-free accelerator, India', 'in26': 'Equity-free accelerator, India', 'ukr': 'Fund and program for Ukrainian startups', 'eur': 'Equity-free accelerator, Europe and Israel', 'kor': 'Equity-free accelerator, Korea (program page)', 'sea': 'Equity-free accelerator, Southeast Asia (program page)', 'gov': 'Growth program for govtech, EMEA', 'diana': 'NATO defense innovation accelerator', 'dianamt': 'NATO defense innovation accelerator', 'act': 'Fellowship for scientist-founders (US)', 'xp': 'Prize competition', 'xpw': 'Prize competition', 'jst': 'Japanese government selection', 'soon': 'Regional scaling program (Serbia)'}[k], yr, str(sum(1 for r in ROWS if r['src'] == k))]
 for k, (lab, u, yr) in DB.S.items() if any(r['src'] == k for r in ROWS)] + [[a('YC directory', YC_DIR) + ' (via ' + a('yc-oss', YC_OSS) + ')', 'Accelerator directory', 'live, December 17, 2026', str(sum(1 for r in ROWS if r['src'] == 'yc'))]],
 'Program pages list companies the program selected; inclusion here says nothing about a company\'s current funding beyond what is stated. Program-page lists (Korea, Southeast Asia) include alumni of several years.')
lines('Reading list', [
 ('Small firms and young firms', a('Hurst and Pugsley, What do small businesses do?', HURST) + '. ' + a('Haltiwanger, Jarmin and Miranda, Who creates jobs?', HJM) + '. ' + a('Azoulay et al., Age and high-growth entrepreneurship', AZOULAY) + '. ' + a('Guzman and Stern, The state of American entrepreneurship', GUZMAN) + '.'),
 ('Returns to founders', a('Hamilton, Does entrepreneurship pay?', HAMILTON) + '. ' + a('Moskowitz and Vissing-Jørgensen', MVJ) + '. ' + a('Hall and Woodward', HALL_W) + '.'),
 ('Venture capital', a('Kerr, Nanda and Rhodes-Kropf', KERR_EXP) + '. ' + a('Ewens, Nanda and Rhodes-Kropf', EWENS) + '. ' + a('Gompers et al., How do VCs make decisions?', GOMPERS_VC) + '. ' + a('Lerner and Nanda', LERNER_NANDA) + '. ' + a('Chen et al., Buy local?', CHEN_GEO) + '.'),
 ('Accelerators, angels and grants', a('Cohen et al., The design of startup accelerators', COHEN_DESIGN) + '. ' + a('Hallen, Cohen and Bingham', HALLEN) + '. ' + a('Gonzalez-Uribe and Leatherbee', GUL) + '. ' + a('Yu', YU) + '. ' + a('Kerr, Lerner and Schoar', KLS_ANGEL) + '. ' + a('Howell', HOWELL) + '.'),
 ('Data', a('yc-oss API', YC_OSS) + '. ' + a('YC company directory', YC_DIR) + '.'),
 ('In bitfilter', a('4.11 The startup landscape in 2026', BF_STARTUP) + '. ' + a('4.05 Frontier AI research in New York', BF_NYC) + '. ' + a('4.08 Marketplaces in the age of AI', BF_MARKET) + '. ' + a('5.06 AI accelerators', BF_ACCEL) + '. ' + a('5.05 Site reliability engineering', BF_SRE) + '.')])
sec('Colophon', f'''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 5.08, December 17, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Companies were taken only from public lists that selected them: accelerator cohort announcements and program pages, a government selection, NATO DIANA announcements, an XPRIZE finalist list and awards, the Activate fellows announcement, a regional scaling program and the public YC directory (via the yc-oss JSON mirror). None was added from memory. On December 17, 2026, every company website was requested (scripts/demo68_verify.py); a company stayed in the map only if its site answered with HTTP 200, carried the company's name, and was neither parked nor redirected to an unrelated business. Titles and descriptions of the sites were then reviewed, and descriptions corrected where the company now does something different from what the program described. {M['dropped']} candidates were dropped. Stages are YC's batch and stage label or the program and date that selected the company; funding figures appear only where a cited source states them, with dates. DOIs were checked against Crossref. The YC analysis (scripts/demo68.py) uses self-reported status and team size and is a description of one selector's choices, not of the startup population.</dd>
    <dt>Left out</dt><dd>Frontier labs, hyperscalers, companies reported to be valued above about $1B, the companies featured in 4.11 and 4.05, and companies whose websites could not be confirmed (ten that did not answer, returned errors or sat behind bot walls, three on parked domains, three that redirected to an unrelated or differently named business, and three whose current business could not be confirmed). Commercial databases (Crunchbase, PitchBook, Dealroom) were not used. Program and company figures are the programs' and companies' own claims. Defense-adjacent companies are described only as their public announcements describe them.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('5.08', 'December 17, 2026', TITLE, SUBTITLE, DESC, 'THE LONG|TAIL', 'A rank-size plot drawn as columns of small squares: a few tall bright columns at the left and a long, low, ragged tail across the page.', body)
os.makedirs(f'{ROOT}/issues/5/articles/08', exist_ok=True)
open(f'{ROOT}/issues/5/articles/08/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
