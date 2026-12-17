# Part 14 and colophon of article 2.04, run from gen28.py via exec().
opener(14, 'Open questions', 'OPEN|QUESTIONS', 'Twelve questions for art on the network.')
lines('Art and markets', [
 ('1. Spectacle or practice?', 'Does the museum-scale AI spectacle find a lasting public, or a critical one?'),
 ('2. After the crash', 'Is digital collecting moving from tokens to institutions, and will acquired works be shown?'),
 ('3. Orphaned works', 'What happens to code and tokens when platforms such as fxhash close?'),
 ('4. Consent as medium', 'Can artist-built datasets and governance, as in The Call, scale beyond single works?'),
 ('5. Homogenization', 'Does generative abundance narrow what gets made, as early evidence suggests?'),
 ('6. Livelihoods', 'Who pays the illustrators and designers whose markets AI images enter?')])
lines('Network and law', [
 ('7. Archivability', 'If the sites worth keeping block machines, who preserves them?'),
 ('8. Preservers\' preservation', 'When archiving tools retire, are open file formats enough?'),
 ('9. Authorship', 'How much selection and editing makes AI-assisted work protectable?'),
 ('10. Training', 'Will a US court rule on fair use for image models, and when?'),
 ('11. Labels', 'Who decides what is “evidently artistic” under the EU\'s labeling rules?'),
 ('12. Agents', 'What is the net-art form of the agent, if not the bot?')])
essay('Assessment', 'ASSESSMENT', [
 "Internet and new media art in 2024–26 lived through the platform internet's degradation, the crypto market's contraction and generative AI's arrival at once. The visible art-world response, auctions of AI works, museum commissions, a museum of AI art, attracted the attention and the criticism. The more consequential responses were quieter: artists making datasets and governance their medium, critics shifting attention from outputs to training data, and communities rebuilding the small web.",
 "The evidence on AI's effects is consistent and uncomfortable: more output, less variety, lower income for the human makers whose markets it enters. Our simulation shows why a supply of new human work matters for models too: without it, the unusual disappears first. The law is moving slowly toward the view that authorship needs a human and training needs justification, but has settled little.",
 "The deepest risk for the field is memory. Net art always depended on a web that could be kept; in 2026 the tools that kept it are retiring, the main archive is under strain, and the sites most worth keeping are building walls against machines. The art of this period may be harder to see in ten years than the net art of the 1990s is today."])
shout('Closing', 'NET|ART')
lines('Glossary', [
 ('Net art', 'Art made with and for the internet, often in the browser.'), ('Generative art', 'Art produced by a system the artist designs, often code.'),
 ('NFT', 'A blockchain token recording ownership of a digital work.'), ('Slop', 'Low-quality content produced in quantity by AI.'),
 ('Mean image', 'Steyerl\'s term for a generated image as a statistical average.'), ('Model collapse', 'Loss of diversity when models train on generated data.'),
 ('Small web', 'Personal, independent websites outside the large platforms.'), ('robots.txt', 'A site\'s file telling crawlers what they may read.'),
 ('WACZ', 'An open file format for packaged web archives.'), ('Live coding', 'Writing code as performance, usually music or visuals.')])
lines('Reading list: works and markets', [
 ('Exhibitions', a('Harold Cohen: AARON', AARON) + '. ' + a('The World Through AI', JDP) + '. ' + a('The Call', THECALL) + '. ' + a('xhairymutantx', XHAIRY)),
 ('Markets', a('Augmented Intelligence', AUG_INT) + '. ' + a('The open letter', OPEN_LETTER) + '. ' + a('Art Market Report 2026', AB26_PDF) + '. ' + a('Farewell to fxhash', FXHASH)),
 ('Criticism', a('Droitcour', DROITCOUR) + '. ' + a('Nguyen', NGUYEN) + '. ' + a('Calculating Empires', EMPIRES) + '. ' + a('Slop infrastructures', SLOP_INFRA))])
lines('Reading list: network and law', [
 ('Theory and evidence', a('Mean images', MEAN) + '. ' + a('Creativity and art', '10.1093/pnasnexus/pgae052') + '. ' + a('Collective diversity', '10.1126/sciadv.adn5290') + '. ' + a('Model collapse', '10.1038/s41586-024-07566-y')),
 ('The web', a('Consent in Crisis', '2407.14933') + '. ' + a('Crawl-to-click gap', CRAWLGAP) + '. ' + a('Conifer twilight', CONIFER) + '. ' + a('Anubis', ANUBIS)),
 ('Law', a('Copyrightability', USCO2) + '. ' + a('Thaler', THALER) + '. ' + a('Getty v Stability', GETTY) + '. ' + a('AI Act Article 50', ART50))])
h.part = None
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 2.04, November 12, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written for this article from the institution pages, artists' sites, auction results, art press, papers and court documents linked throughout. Papers were checked against arXiv and Crossref; other pages were fetched directly. Prices and figures from sellers, organizers and companies are reported as their claims.</dd>
    <dt>Data</dt><dd>Model-collapse simulation and a one-day survey of 53 art-world websites (ar28.py, in the article's source).</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('2.04', 'November 12, 2026', 'Internet and new media art', 'Internet and new media art from 2024 to 2026: AI at auction and in the museum, data as medium, the market after the NFT, prizes and festivals, immersion, mean images and slop, evidence on creativity and livelihoods, the changing internet, memory and preservation, law and tools, with our own experiments',
 'Article 2.04 of bitfilter: internet and new media art since 2024, from AI auctions, DATALAND and Holly Herndon to the NFT contraction, slop, the small web, bot walls, the retirement of Conifer, copyright rulings and WebGPU.',
 'NET|ART', 'A grid of small hand-made web pages, a few of them behind bright walls.', body)
os.makedirs(f'{ROOT}/issues/2/articles/04', exist_ok=True)
open(f'{ROOT}/issues/2/articles/04/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
