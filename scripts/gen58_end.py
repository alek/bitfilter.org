# Part 10 (assessment), glossary, reading list and colophon of article 4.10, run from gen58.py via exec().
opener(10, 'Assessment', 'STATE', 'What is settled, what is open, and how to keep this map current.')
table('Settled and open', ['Question', 'State, December 2026', 'Where to look'], [
 ['Can New York still sustain an experimental scene?', 'Yes, but mainly through owned buildings, hosted programs and festivals', 'Parts 2–4'],
 ['Will the independent Under the Radar last?', 'It grew in 2025–2026; leadership set through 2029', a('Playbill', UTR_KW)],
 ['Has immersive theater a future in the city?', 'As entertainment, yes; as the leading edge, no', a('Alston', ALSTON)],
 ['Will the Kitchen return to Chelsea?', 'Open; still at Westbeth in 2026', a('The Kitchen', KITCHEN_26)],
 ['Is the gallery contraction over?', 'Open; consolidation continues, SoHo reviving', a('The Art Newspaper', TAN_SOHO26)],
 ['Will club culture recover?', 'Hybrid venues survive; small clubs remain at risk', a('NPR', NPR_CLUBS)],
 ['Will the city\'s record budget reach small rooms?', 'Open; depends on the new fund and grant rules', a('The Art Newspaper', DCLA_TAN)],
 ['Do the crossover institutions help or absorb the avant-garde?', 'Both; the balance depends on commissions and access', 'Part 8'],
 ['Are Ridgewood and Sunset Park durable?', 'Open; displacement already visible in Ridgewood', a('Hyperallergic', RIDGE24)],
 ['Is there an avant-garde in Bürger\'s sense?', 'Not visibly; the serious work is historical and preservational', a('Bürger', BURGER) + ', ' + a('Foster', FOSTER)]])
essay('Assessment', 'ASSESSMENT', [
 "The New York avant-garde at the end of 2026 is in better institutional health and worse economic health than at any time in the last two decades. The institutions founded in the 1960s and 1970s have mostly survived, several of them in renovated or newly owned buildings, and new organizations such as Blank Forms and the independent Under the Radar have found ways to grow. At the same time the commercial layer that once subsidized experiment, the small galleries and the clubs, has lost a large part of its rooms, and federal support has been cut.",
 "Critically, the most important development is the shift of experimental work into two kinds of container: festivals and philanthropic institutions. Festivals concentrate the work into weeks and make it legible to presenters; philanthropic institutions give it scale and polish and pick a few artists to carry it. Both are real gains for the artists involved, and both change the work, which is increasingly made to premiere, to tour and to be seen once.",
 "What the map suggests is that the avant-garde's center of gravity is no longer a neighborhood or a style but a set of relations: between the small rooms that discover, the festivals that circulate and the large institutions that consecrate. Where those relations are strong, as in downtown theater and in the Danspace–Kitchen–Live Arts axis in dance, the scene is vital. Where they have broken, as in club culture and young commercial galleries, it is thinner than it has been since the 1970s."])
essay('How to update this map', 'UPDATE', [
 "The most reliable signals of change are, in order: an organization's own calendar (programs stop before closures are announced), leadership changes reported in Artforum, The Art Newspaper, American Theatre and Playbill, real-estate news in the Commercial Observer and The Art Newspaper, and the January and spring festival lineups, which show which venues are active as partners.",
 "Several items here rest on one source and should be checked first: the opening dates of the Blank Forms loft and the Swiss Institute's building, the Kitchen's return to Chelsea, the second Public Records venue, and the status of rooms that keep only social-media calendars. The demonstration script reruns in seconds from its cached coordinates, and its venue list can be edited by hand.",
 "The most useful additions would be those this article could not make: attendance and ticket data for the festivals and crossover institutions, a census of artist-run spaces in the Bronx, Queens and Staten Island, and a study of how the 2026 city funding is distributed among organizations of different sizes."])
shout('Closing', 'THE ROOM|IS THE|WORK')
lines('Glossary', [
 ('Downtown', 'The Lower Manhattan avant-garde of the 1960s–1990s, and the networks descended from it.'),
 ('Off-off-Broadway', 'Theater made outside commercial and union structures, in cafés, churches and lofts, from about 1960.'),
 ('Works in progress', 'Unfinished pieces shown to an audience for feedback, as at Movement Research at Judson.'),
 ('Platform', 'Danspace Project\'s multi-week curated series on a theme.'),
 ('Co-presentation', 'A production presented jointly by a festival or company and a venue, sharing cost and audience.'),
 ('Transfer', 'The move of a nonprofit production to a commercial run.'),
 ('Immersive theater', 'Performance in which the audience moves through a designed environment, as in Sleep No More.'),
 ('Residency (music)', 'A run of nights curated and played by one musician, as at the Stone.'),
 ('Hybrid venue', 'A club combined with a café, garden, gallery or other business to spread costs.'),
 ('Neo-avant-garde', 'The postwar repetition of avant-garde techniques inside the art institution (Bürger, Buchloh, Foster).'),
 ('Artwashing', 'The use of art to improve the image of a real-estate development or company.'),
 ('Crossover institution', 'Here, a large philanthropically or commercially funded venue that presents experimental work among other programs.')])
lines('Reading list', [
 ('Downtown history', a('Banes, Greenwich Village 1963', BANES) + '. ' + a('Bottoms, Playing Underground', BOTTOMS) + '. ' + a('Rosenthal on Ellen Stewart', ROSENTHAL) + '. ' + a('Fischer, Mabou Mines', MABOU) + '. ' + a('Edgecomb on Ludlam', LUDLAM)),
 ('Music and nightlife', a('Lewis, A Power Stronger Than Itself', LEWIS) + '. ' + a('Heller, Loft Jazz', HELLER) + '. ' + a('Piekut, Experimentalism Otherwise', PIEKUT) + '. ' + a('Barzel, New York Noise', BARZEL) + '. ' + a('Lawrence, Life and Death on the New York Dance Floor', LAWRENCE_DF)),
 ('Theory', a('Bürger', BURGER) + '. ' + a('Buchloh 1986', BUCHLOH86) + '. ' + a('Foster', FOSTER) + '. ' + a('Jackson, Social Works', JACKSON) + '. ' + a('Bishop 2014', BISHOP14) + '. ' + a('Bishop 2018', BISHOP18) + '. ' + a('Muñoz, Cruising Utopia', MUNOZ)),
 ('Cities and rent', a('Zukin, Loft Living', ZUKIN) + '. ' + a('Schulman, The Gentrification of the Mind', SCHULMAN) + '. ' + a('Rosler, Culture Class', ROSLER) + '. ' + a('Pratt 2018', PRATT_GENT)),
 ('Immersive theater', a('Worthen 2012', WORTHEN) + '. ' + a('Alston, Beyond Immersive Theatre', ALSTON)),
 ('Neighbors in bitfilter', a('Post-internet art', BF_POSTNET) + '. ' + a('NYC creative computing', BF_NYCCODE) + '. ' + a('Experimental electronic music', BF_MUSIC) + '. ' + a('Event and being', BF_EVENT))])
sec('Colophon', f'''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 4.10, December 15, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written from the organizations' own pages, dated reporting and criticism, and the scholarship linked throughout, as of December 15, 2026. DOIs were checked against Crossref and web addresses for a live page; a few sites (the Brooklyn Rail, Artnet, the Park Avenue Armory) refuse automated requests, and those pages were confirmed through recent Internet Archive snapshots. Statuses come from each organization's calendar or the latest dated report found; anything that could not be confirmed was left out, including several venues whose 2026 status rests only on ticketing sites. People appear only through public roles and published work; works are described and linked, not reproduced. The demonstration (scripts/demo58.py) geocodes {NV} venues with OpenStreetMap's Nominatim, three corrected by hand, assigns boroughs with NYC Open Data's public-domain Borough Boundaries, and lists the opening and closing years used in the lifespans chart. The figures are drawn by scripts/art58.py.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('4.10', 'December 15, 2026', TITLE, SUBTITLE, DESC, 'NYC|AVANT-|GARDE', 'An abstract night map of lower Manhattan and Brooklyn: clusters of small bright rooms, some of them hollow where a room has closed.', body)
os.makedirs(f'{ROOT}/issues/4/articles/10', exist_ok=True)
open(f'{ROOT}/issues/4/articles/10/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
