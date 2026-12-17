# Part 10 (assessment), glossary, reading list and colophon of article 4.06, run from gen54.py via exec().
opener(10, 'Assessment', 'STATE', 'What is settled, what is open, and how to keep this map current.')
table('Settled and open', ['Question', 'State, December 2026', 'Where to look'], [
 ['Is New York still a center of creative computing?', 'Yes for schools, tools and institutions; weaker for independent rooms', a('ITP', ITP) + ', ' + a('p5.js', P5)],
 ['Will the institutional consolidation help the scene?', 'Open; the New Museum now concentrates incubation, archive and display', a('New Museum', ARTFORUM_NM)],
 ['Can collectives survive without legal form or space?', 'Socially yes, administratively with difficulty', a('Srinivasan 2023', SRINIVASAN)],
 ['Can placeless schools keep a local identity?', 'Open; SFPC is the test case', a('SFPC', SFPC_ABOUT)],
 ['Who maintains the tools?', 'Small cores and wide edges; activity follows rewrites and grants', 'Commit logs, part 4'],
 ['Will museums buy, not only accept, digital work?', 'Mostly gifts and commissions so far', a('MoMA', BLOCK_MOMA) + ', ' + a('artport', ARTPORT_25)],
 ['Is generative AI changing the communities?', 'As subject and business more than as practice in the DIY scenes', a('Runway', RUNWAY_ITP) + ', ' + a('MoMA', MOMA_STILES_PR)],
 ['Can preservation keep up with platform closures?', 'Tools exist; hosted services keep closing', a('Glitch', GLITCH_BYE) + ', ' + a('Conifer', CONIFER_TWILIGHT)],
 ['Will rents push the scene out of the city?', 'Partly already; outer-borough and online alternatives growing', a('CUF', CUF25)]])
essay('Assessment', 'ASSESSMENT', [
 "New York's creative-computing communities have a sixty-year history with a recognizable structure. Expertise and machines come from research institutions and universities, from Bell Labs and Columbia to ITP; a commercial gallery or a collective takes the first risk; nonprofits build infrastructure for access; and museums arrive late and collect selectively. Each generation has rebuilt the middle layer, the rooms and organizations between schools and museums, and each has lost much of it to rent.",
 "The present is unusual in two ways. The institutional layer is stronger than it has ever been: a doubled New Museum with its incubator and Rhizome, a Whitney program led by one curator for twenty-five years, MoMA and the Guggenheim collecting and awarding. And the tool layer, p5.js above all, is one of the city's most consequential cultural exports, maintained by a global community but organized, funded and taught from New York. The middle layer, by contrast, is thinner and more informal than at any time since the 1990s: Discord servers, library rooms, a few studios that double as venues.",
 "What is likely to matter next is whether the institutions use their strength to sustain that middle layer, through space, fiscal sponsorship and paid commissions for collectives, or simply absorb its most visible members. The history in this article suggests that the scene's most durable contributions came from the middle: The Thing, EAI's distribution service, Rhizome's preservation tools, ITP's shows and the open-source libraries. None of them came from the museums, and all of them needed a room."])
essay('How to update this map', 'UPDATE', [
 "Maps like this one go out of date within months. The most reliable signals of change are, in order: an organization's own calendar and residency announcements (which stop before closures are announced), leadership changes, which are reported in Artforum and The Art Newspaper, moves of address, and the activity of its code repositories or mailing lists. The demonstration script reruns in about two minutes on fresh clones and refreshes the venue coordinates from a list that can be edited by hand.",
 "Several items here rest on a single source and should be checked first: the founding years of DIY spaces, the status of venues that do not keep websites, and figures from reports known only through press summaries, such as the Center for an Urban Future's. Where this article could not confirm a founding year it left the organization out of the lifespans chart rather than guess.",
 "The most useful additions would be the ones this article could not make: a census of active creative-coding courses across the city's schools, ticket and attendance data for live-code and immersive events, and an oral history of the 2014–2020 Brooklyn DIY rooms before their organizers disperse."])
shout('Closing', 'CODE|NEEDS|A ROOM')
lines('Glossary', [
 ('Creative coding', 'Programming as an expressive medium for visuals, sound, interaction or text.'),
 ('Live coding', 'Writing and changing code in performance, with the code usually projected.'),
 ('Algorave', 'A party where the music and visuals are made by live coding.'),
 ('Hackerspace', 'A member-run, member-funded workshop for technology projects.'),
 ('Makerspace', 'A shared fabrication workshop, often run by a school, library or company.'),
 ('Community biology lab', 'A hackerspace for life sciences, open by membership.'),
 ('Net art', 'Art made for and on the internet, especially in the 1990s and 2000s.'),
 ('Physical computing', 'Building interactive objects with sensors and microcontrollers; an ITP core subject.'),
 ('Incubator', 'A program giving members space, mentorship and a cohort for a fixed period.'),
 ('Fiscal sponsorship', 'A nonprofit receiving funds on behalf of an unincorporated project.'),
 ('Emulation', 'Running old software on new hardware by imitating the original system; Rhizome\'s preservation method.'),
 ('Web archiving', 'Capturing websites, including interactive ones, for later replay; Webrecorder\'s task.'),
 ('Play for the door', 'A venue arrangement in which performers are paid from ticket sales.')])
lines('Reading list', [
 ('History', a('Noll 1994', NOLL94) + '. ' + a('Noll 2016', NOLL16) + '. ' + a('Sensing the Future (E.A.T.)', SENSING) + '. ' + a('McCray on Software', MCCRAY22) + '. ' + a('EAI history', EAI_HIST) + '. ' + a('The Kitchen', KITCHEN_ABOUT)),
 ('Networks and preservation', a('The Thing (Emerson)', THING_EMERSON) + '. ' + a('Net Art Anthology', ANTHOLOGY) + '. ' + a('Quaranta 2020', QUARANTA20) + '. ' + a('Companion to Digital Art', PAUL_COMP) + '. ' + a('artport', ARTPORT)),
 ('Schools and tools', a('ITP history', RHIZ_ITP) + '. ' + a('Processing oral history', AIGA_ORAL) + '. ' + a('openFrameworks foreword', OF_FOREWORD) + '. ' + a('ml5 launch', ML5_LAUNCH) + '. ' + a('SFPC', SFPC_ABOUT)),
 ('Spaces and scenes', a('Davies, Hackerspaces', DAVIES_REV) + '. ' + a('LivecodeNYC report', SRINIVASAN) + '. ' + a('Live Coding: A User\'s Manual', LCBOOK) + '. ' + a('TOPLAP on New York', TOPLAP_NYC)),
 ('Institutions now', a('New Museum reopening', ARTFORUM_NM) + '. ' + a('Harold Cohen: AARON', WHITNEY_AARON) + '. ' + a('artport retrospective', ARTPORT_25) + '. ' + a('Cooper Hewitt on Planetary', COOPER_PLANETARY) + '. ' + a('Creative New York 2025', CUF25)),
 ('Neighbors in bitfilter', a('Internet and new media art', BF_NET) + '. ' + a('Theory of digital art', BF_THEORY) + '. ' + a('Post-internet art', BF_POSTNET) + '. ' + a('The NYC frontier-AI map', BF_NYCAI))])
sec('Colophon', f'''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 4.06, December 15, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written from the organizations' own histories, exhibition pages, scholarly sources and press linked throughout, as of December 15, 2026. DOIs were checked against Crossref (DataCite for Zenodo) and web addresses for a live page; several museum and press sites refuse automated requests, and those pages were confirmed through recent Internet Archive snapshots. People appear only through public roles and published work; artworks are described and linked, not reproduced. Where sources disagreed on a date, the text says so or uses the organization's own account; organizations whose founding year could not be confirmed are left out of the lifespans chart. The demonstrations (scripts/demo54.py) read the git histories of nine creative-coding repositories (default branches, merges and bots excluded, authors counted by email, which overcounts people with several addresses), count OpenAlex works for ten phrases, and geocode {NV} venues with OpenStreetMap's Nominatim, five of them corrected by hand; borough outlines are NYC Open Data's public-domain Borough Boundaries. The figures are drawn by scripts/art54.py.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('4.06', 'December 15, 2026', TITLE, SUBTITLE, DESC, 'NYC|CREATIVE|CODE', 'An abstract night map: outlines of Manhattan, Brooklyn and Queens drawn in fine lines, with bright points where rooms for art and code are, and arcs between them.', body)
os.makedirs(f'{ROOT}/issues/4/articles/06', exist_ok=True)
open(f'{ROOT}/issues/4/articles/06/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
