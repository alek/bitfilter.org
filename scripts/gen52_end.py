# Closing, glossary, reading list and colophon of article 4.04, run from gen52.py via exec().
shout('Closing', 'AFTER|THE IMAGE')
lines('Glossary', [
 ('net.art', 'Mid-1990s art made of and for the web, mainly in Europe and Russia.'),
 ('Post-internet', 'Art made after the internet became ordinary, in any medium; roughly 2008 to 2016.'),
 ('Post-digital', 'After the novelty of the digital; from Cascone\'s computer music to Cramer.'),
 ('Image object', 'Vierkant: a work existing equally as object and as circulating documentation.'),
 ('Poor image', 'Steyerl: a low-resolution copy that gains circulation by losing quality.'),
 ('Circulationism', 'Steyerl: art working on the distribution of images.'),
 ('Operational image', 'Farocki: an image made by and for machines, part of an operation.'),
 ('New aesthetic', 'Bridle: the digital showing through into the physical world.'),
 ('Historical avant-garde', 'Bürger: Dada, Surrealism, Constructivism; an attack on the institution of art.'),
 ('Neo-avant-garde', 'Postwar repetition of avant-garde devices; for Foster, their deferred realization.'),
 ('Détournement', 'Situationist reuse of cultural elements against their original meaning.'),
 ('Readymade', 'An existing object selected and presented as art (Duchamp).'),
 ('GAN', 'Generative adversarial network, the basis of the first wave of AI art.'),
 ('Mean image', 'Steyerl: a generated image as statistical average of its training data.'),
 ('Model collapse', 'Loss of a distribution\'s tails when models train on model outputs.'),
 ('NFT', 'Non-fungible token: a blockchain record of ownership of a digital file.')])
lines('Reading list', [
 ('History', a('Greene 2000', GREENE00) + '. ' + a('Galloway', GALLOWAY) + '. ' + a('Dekker', DEKKER) + '. ' + a('Moss', MOSS) + '. ' + a('Rothwell', ROTHWELL) + '. ' + a('Paul, Companion', PAUL_COMP)),
 ('Texts of the period', a('Vierkant', VIERKANT) + '. ' + a('Steyerl 2009', STEYERL_POOR) + '. ' + a('Steyerl 2013', STEYERL_TMW) + '. ' + a('Troemel', TROEMEL) + '. ' + a('Bishop', BISHOP12) + '. ' + a('Groys', GROYS_WORKERS) + '. ' + a('Cramer', CRAMER)),
 ('Theory', a('Joselit', JOSELIT_AA) + '. ' + a('Krauss', KRAUSS99) + '. ' + a('Chun', CHUN16) + '. ' + a('Paglen', PAGLEN_INV) + '. ' + a('Somaini', SOMAINI)),
 ('Avant-garde', a('Bürger', BURGER) + '. ' + a('Foster', FOSTER94) + '. ' + a('Danto', DANTO64) + '. ' + a('Benjamin', BENJAMIN) + '. ' + a('Ascott', ASCOTT90) + '. ' + a('Taylor', TAYLOR14)),
 ('AI and art', a('Mean Images', STEYERL_MEAN) + '. ' + a('Excavating AI', EXCAVATING21) + '. ' + a('Zylinska', ZYL_AFTER) + '. ' + a('Wasielewski', WASIELEWSKI) + '. ' + a('Salvaggio', SALVAGGIO23)),
 ('Research', a('Epstein 2023', EPSTEIN23) + '. ' + a('Bellaiche', BELLAICHE) + '. ' + a('Zhou and Lee', ZHOU_LEE) + '. ' + a('Doshi and Hauser', DOSHI) + '. ' + a('Hertzmann', HERTZ18) + '. ' + a('Shumailov', SHUMAILOV))])
sec('Colophon', f'''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 4.04, December 15, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written from the texts, studies and institutional pages linked throughout, with DOIs checked against Crossref, arXiv identifiers against arXiv and web addresses for a live page. No artwork is reproduced; works are described and linked. Sales figures, dates and controversies are as reported by the linked sources, and the allegations concerning Jon Rafman are reported as allegations, which he denied. Some well-known pages (Rhizome's ArtBase and Net Art Anthology, MoMA and Serpentine pages) refused automated checks and are not linked. The figures are original compositions and charts. The demonstrations (scripts/demo52.py, about a minute) count works in OpenAlex by phrase, retrieved {D['counts']['retrieved']}, and re-share an original image a hundred times under one fixed rule; counts measure attention, not quality, and phrase searches include some unrelated uses.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('4.04', 'December 15, 2026', TITLE, SUBTITLE, DESC, 'POST-|INTERNET', 'Browser windows nested inside one another, each copy darker and coarser than the last.', body)
os.makedirs(f'{ROOT}/issues/4/articles/04', exist_ok=True)
open(f'{ROOT}/issues/4/articles/04/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
