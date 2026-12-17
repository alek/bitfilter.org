# Part 12 (assessment), glossary, reading list and colophon of article 5.02, run from gen62.py via exec().
opener(12, 'Assessment', 'STATE', 'What is settled, what is argued, what is open.')
table('Settled and open', ['Question', 'State of the debate', 'Main sources'], [
 ['Did collage begin in 1912?', 'As an avant-garde claim, yes; as a practice, centuries earlier', a('Poggi', POGGI) + ', ' + a('Cut and Paste', NGS_CUT)],
 ['Is the pasted paper a sign, a surface or a political statement?', 'Open since 1981; most now combine semiotic and historical readings', a('Greenberg', GREENBERG) + ', ' + a('Krauss', KRAUSS81)],
 ['Can montage change the apparatus?', 'Rarely in the gallery; sometimes in the press and the street', a('Benjamin', BENJ_AP) + ', ' + a('Buchloh', FAKTURA)],
 ['Did the neo-avant-garde betray or complete Dada?', 'Two positions, Bürger and Foster; neither has won', a('Bürger', BURGER10) + ', ' + a('Foster', FOSTER_NEO)],
 ['Who invented photomontage?', 'Unresolvable; vernacular and military sources acknowledged', a('Drucker', DRUCKER) + ', ' + a('Tate', TATE_PHOTOMONTAGE)],
 ['Is collage-based painting a new avant-garde or a market style?', 'Argued; depends on the artist', a('Multiplicity', FRIST_MULT) + ', ' + a('Mercer', MERCER)],
 ['Is appropriation fair use?', 'Narrowed by Warhol (2023) when purposes overlap', a('Warhol', WARHOL) + ', ' + a('Cariou', CARIOU)],
 ['Are diffusion models collage machines?', 'For small or duplicated data, partly; for large models, local patch mosaics without copies', a('Carlini et al.', CARLINI) + ', ' + a('Kamb and Ganguli', KAMB)],
 ['Is a trained model an infringing copy?', 'No, in the first UK judgment; open in the US', a('Getty v. Stability', GETTY) + ', ' + a('Andersen', ANDERSEN)],
 ['Can the seam survive?', 'Open; it is the main aesthetic question for artists using AI', a('Blalock', ICALA_BLALOCK) + ', ' + a('Steyerl', MOMA_STEYERL)]])
essay('Open questions', 'OPEN', [
 "Five questions are open. The first is historical: a global history of collage, beyond Europe and the United States, is still missing. Collage in Latin American modernism, in Japanese and Chinese avant-gardes, in African photography studios and in Soviet samizdat has specialist literatures that the general histories barely absorb, and Edinburgh's four centuries of vernacular collage have not been written into the canon.",
 "The second is critical: what would count, today, as a collage that interrupts? The October standard was shock and the exposure of the media's seams; the media now expose their own seams constantly, in memes, edits and composites, and are not weakened by it. The most interesting contemporary answers, Jafa's montage, Hirschhorn's pixelation, Simpson's substitutions, work less by shock than by changing what can be looked at for how long.",
 "The third, fourth and fifth are technical and legal. Can attribution be computed, so that the sources of a generated image are known and paid, as the toy in part 11 suggests is possible for an explicit mosaic? Will the courts treat training as a collage of copies, as a memory or as learning? And will artists keep the seam visible against tools designed to erase it? The history of collage suggests that the visible seam has always been the place where meaning, and argument, enter the picture."])
essay('Assessment', 'ASSESSMENT', [
 "Collage was the technique through which the twentieth-century avant-garde tried to break the closed work: to let the real into the picture, to attack the media with their own images and to replace the author's hand with assembly. It succeeded in changing art, everywhere and permanently; the closed, homogeneous picture is now the exception. It failed in its larger ambition, as Bürger said, because the institution absorbed the fragment as easily as the masterpiece, and because the media learned to cut faster than artists.",
 "Its contemporary history is not a decline but a change of function. In painting, collage has become a technique of self-representation for artists and subjects excluded from the canon, and it has made some of the most important pictures of the century; in film and installation, montage remains the sharpest tool for working on the flood of images, as Jafa and Hirschhorn show. Its critical edge is thinner than in Heartfield's day, but it is not gone.",
 "The machines have made collage universal and invisible at once. Every composite on a screen, every generated image assembled from patches learned across billions of pictures, is a collage without a visible cut and without a cutter. That is why the oldest questions of collage theory, what the fragment brings with it, who arranged it and who is owed, have returned with new urgency, now in courtrooms and laboratories as well as studios. Collage has not been superseded; it has become the medium in which everyone lives."])
shout('Closing', 'THE VISIBLE|SEAM')
lines('Glossary', [
 ('Collage', 'A picture made by gluing materials, often printed paper, onto a surface; from French coller, to glue.'),
 ('Papier collé', 'Pasted paper: the Cubist technique of 1912 using printed and colored papers in drawings.'),
 ('Photomontage', 'A composite made from photographs or photographic reproductions, cut and joined, often rephotographed.'),
 ('Assemblage', 'Collage in three dimensions, from found objects.'),
 ('Combine', 'Rauschenberg\'s term for works between painting and sculpture made with found objects.'),
 ('Merz', 'Schwitters\'s name for his collage practice and for himself as an artist.'),
 ('Factography', 'Soviet use of photographic montage to communicate facts to a mass public (Buchloh).'),
 ('Collage-novel', 'A book made from collaged illustrations, as in Ernst\'s Une semaine de bonté.'),
 ('Détournement', 'The reuse of existing cultural elements against their original meaning (Debord and Wolman).'),
 ('Cut-up', 'Gysin and Burroughs\'s method of cutting and rearranging text.'),
 ('Décollage', 'Tearing away layers, especially of posters, to make an image by removal.'),
 ('Appropriation', 'Taking an existing image or object, often whole, into a new work.'),
 ('Supercut', 'A montage of many short clips sharing a feature, as in The Clock.'),
 ('Photographic transfer', 'Moving a printed image onto another surface with solvent or medium, as in Akunyili Crosby\'s work.'),
 ('Transformative use', 'In US copyright, a use with a further purpose or different character; narrowed in Warhol v. Goldsmith.'),
 ('Patch mosaic', 'An image assembled from small patches of other images; Kamb and Ganguli\'s model of diffusion outputs.')])
lines('Reading list', [
 ('Surveys', a('Taylor, Collage (review)', TAYLOR) + '. ' + a('Cran', CRAN) + '. ' + a('Higgins', HIGGINS) + '. ' + a('Tate: collage', TATE_COLLAGE) + '. ' + a('Tate: photomontage', TATE_PHOTOMONTAGE)),
 ('Cubism and theory', a('Poggi (review)', POGGI) + '. ' + a('Greenberg', GREENBERG) + '. ' + a('Krauss 1981', KRAUSS81) + '. ' + a('Owens', OWENS1) + '. ' + a('Crimp', CRIMP) + '. ' + a('Foster 1994', FOSTER_NEO) + '. ' + a('Foster 2004', FOSTER_ARCH)),
 ('Dada and Constructivism', a('Drucker', DRUCKER) + '. ' + a('Lavin (review)', LAVIN_R1) + '. ' + a('Kriebel', KRIEBEL) + '. ' + a('Heartfield archive', HEARTFIELD_ADK) + '. ' + a('McBride', MCBRIDE) + '. ' + a('Buchloh 1984', FAKTURA)),
 ('Surrealism to Pop', a('Adamowicz (review)', ADAMOWICZ) + '. ' + a('Foster, Compulsive Beauty (review)', FOSTER_CB) + '. ' + a('Joseph (review)', JOSEPH_REV) + '. ' + a('Massey', MASSEY) + '. ' + a('Buchloh 1991', DECOLLAGE_BB) + '. ' + a('Mercer', MERCER)),
 ('Feminist montage', a('Lamm on Spero', SPERO_CA) + '. ' + a('Rosler', ROSLER) + '. ' + a('Kaplan', KAPLAN) + '. ' + a('Binns on Linder', BINNS) + '. ' + a('Flömer on Stezaker', FLOMER)),
 ('Contemporary', a('Zelt', ZELT) + '. ' + a('Cooks', COOKS) + '. ' + a('What Deana Lawson Wants', LAWSON_WANTS) + '. ' + a('Machado on Jafa', MACHADO) + '. ' + a('Martin on The Clock', MARTIN_CLOCK) + '. ' + a('Krieger', KRIEGER)),
 ('Law', a('Warhol v. Goldsmith', WARHOL) + '. ' + a('Cariou v. Prince', CARIOU) + '. ' + a('Murray', MURRAY) + '. ' + a('Getty v. Stability', GETTY) + '. ' + a('Copyright Office on AI', USCO_AI)),
 ('Computation', a('Image quilting', QUILT) + '. ' + a('Poisson editing', POISSON) + '. ' + a('Digital photomontage', PHOTOMONT) + '. ' + a('Somepalli et al.', SOMEPALLI) + '. ' + a('Kadkhodaie et al.', KADKHODAIE) + '. ' + a('Kamb and Ganguli', KAMB)),
 ('Remix', a('Manovich', MANOVICH) + '. ' + a('Navas', NAVAS) + '. ' + a('Lessig', LESSIG) + '. ' + a('Shifman', SHIFMAN)),
 ('In bitfilter', a('4.04 Post-internet art', BF_POSTNET) + '. ' + a('4.09 Gibson', BF_GIBSON) + '. ' + a('3.04 Graphic design', BF_DESIGN) + '. ' + a('2.04 New media art', BF_NETART) + '. ' + a('1.03 Digital art', BF_DIGART) + '. ' + a('5.01 Resistance to AI', BF_ANTI))])
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 5.02, December 15, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written from the works, collection records, exhibition pages, court documents and papers linked throughout. DOIs were checked against Crossref and arXiv identifiers against the arXiv API; museum pages that refuse automated requests (MoMA, the Metropolitan Museum, the Southbank Centre, the Hirshhorn) were checked through their Internet Archive snapshots, and collection numbers through Wikidata. Where a book has no stable link, a scholarly review of it is linked and marked as such. Positions are paraphrased, and readers should check them against the texts; auction figures are as reported by the linked sources and include fees. Legal summaries are simplified and are not legal advice. No artworks are reproduced: the figures are original compositions or computations on public-domain images (Vermeer, Hokusai and NASA's Apollo 17 photograph, from Wikimedia Commons). The demonstration (scripts/demo62.py) runs in seconds. A planned chart of OpenAlex publication counts was dropped because the API returned HTTP 429 to every request.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('5.02', 'December 15, 2026', TITLE, SUBTITLE, DESC, 'CUT|AND PASTE', 'Torn layers of printed paper, halftone dots, ruled lines and blocks of type overlap on a dark ground, with small tears exposing what lies beneath.', body)
os.makedirs(f'{ROOT}/issues/5/articles/02', exist_ok=True)
open(f'{ROOT}/issues/5/articles/02/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
