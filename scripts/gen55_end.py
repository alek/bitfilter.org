# Part 10 (assessment), glossary, reading lists and colophon of article 4.07, run from gen55.py via exec().
opener(10, 'Assessment', 'EDGES', 'Where the frontier is, what is settled, what is open.')
table('Where the edge is', ['Frontier', 'Where', 'Why it counts', 'Risk'], [
 ['Fast local club musics as composition', 'Dar es Salaam, Kampala, Lisbon, Durban, Chicago', 'New rhythmic and timbral languages from function, not theory', 'Value flows to intermediaries; scenes burn out'],
 ['Scene-owned institutions', 'Nyege Nyege, NAAFI, Príncipe, SVBKVLT', 'Locals set the terms of curation and release', 'Politics, funding, a single platform (Bandcamp)'],
 ['Systems as scores', 'Max, SuperCollider, Tidal, Strudel, norns', 'Composition as building and playing processes', 'Becomes a style, as glitch did'],
 ['Artist-trained models', 'RAVE, custom models, Herndon and Dryhurst', 'AI as instrument under the musician\'s control', 'Compute costs; closed models dominate'],
 ['Drone, organ and long form', 'Venice, Stockholm, festival commissions', 'Attention as material against the stream', 'Depends on public money and prestige institutions'],
 ['Clubs as politics', 'Tbilisi, Kampala, Berlin', 'Dance floors as public space and refuge', 'Repression; heritage without funding']],
 'A judgment from the sources in parts 3–7, not a ranking.')
table('Settled and open', ['Question', 'State', 'Main sources'], [
 ['Did experimental electronic music come from art schools?', 'Partly: the British strand did, Detroit and Chicago did not', a('Frith and Horne', ART_INTO_POP) + ', ' + a('Eshun', ESHUN_READER)],
 ['Is "IDM" a useful label?', 'As history yes; as a value judgment no', a('Alwakeel', ALWAKEEL) + ', ' + a('Vice', IDM_VICE)],
 ['Has the music lost its future (hauntology)?', 'Contested; the scenes of part 5 suggest not', a('Retromania', RETRO_REV) + ', ' + a('Born', BORN_MDM)],
 ['Do international labels extract value from local scenes?', 'Open; varies label by label', a('Koechlin', NYEGE_YTM) + ', ' + a('Belchior Nunes and Raposo', PRINCIPE_CH)],
 ['Is streaming bad for musicians?', 'Bad for most experimental musicians\' income; evidence thin overall', a('Hesmondhalgh', HESMONDHALGH)],
 ['Is training on recordings lawful?', 'Undecided in US courts; settled by license for some labels', a('RIAA', RIAA) + ', ' + a('WMG–Suno', WMG_SUNO)],
 ['Can memorized lyrics infringe?', 'Yes, per a Munich court (not final)', a('GEMA', GEMA_OPENAI)],
 ['Is AI music replacing listening?', 'Not yet: uploads up, streams 1–3% (Deezer)', a('Deezer', DEEZER_JUL)],
 ['Has booking become more equal?', 'Improving: women 30% of bookings in 2022–23', a('FACTS 2024', FACTS_RA)],
 ['Can public funding sustain the festival network?', 'Under pressure in Berlin and the Netherlands', a('The Art Newspaper', BERLIN_CUTS) + ', ' + a('taz', BERLIN_TAZ)]])
essay('Assessment', 'ASSESSMENT', [
 "The tradition this article began with, electronic music as a medium for ideas at the meeting of the art school, the design studio and the club, has held its shape for thirty years and outlived its labels. Autechre's stance, the musician as builder of systems, is now common practice in live coding, modular synthesis and the training of personal models. The Designers Republic's and Tomato's idea, music and design as one system, is the default for every audiovisual live show. And the art-school side of the tradition has reached the top of the institutional world, in museums, festivals and the Venice Biennale.",
 "But the frontier has moved. The most inventive electronic music of the last decade came from scenes the old canon did not know: singeli, batida, gqom, footwork, Indonesian gabber, Chinese experimental club, and the collectives that run them. Their experiment comes from function and community rather than from theory, and their best institutions are their own. Where they meet the European festival network, they produce the most interesting music now being made in this field, and the most serious arguments about curation, value and voice.",
 "Three pressures will decide the next decade: the economics of recorded music, which already pays experimental musicians almost nothing; the ownership and funding of festivals, which are now the tradition's main patrons; and generative AI, which so far floods platforms rather than replacing musicians, but threatens the discovery channels small scenes depend on. The tradition's answer to AI is already visible, in models trained and played by musicians themselves. Whether it survives the economics depends less on musicians than on the institutions, public and independent, that pay for time to experiment."])
shout('Closing', 'SYSTEM|AS|SCORE')
lines('Glossary', [
 ('Musique concrète', 'Music made from recorded sounds treated as sound objects (Schaeffer, Paris, 1948).'),
 ('IDM', '"Intelligent dance music": a 1990s label, from a 1993 mailing list, for experimental electronic music; rejected by most of its artists.'),
 ('Glitch', 'Music built from digital errors and artifacts; named "post-digital" by Cascone (2000).'),
 ('Microsound', 'Sound at the scale of milliseconds; granular synthesis (Roads).'),
 ('Max, Pure Data', 'Graphical patching languages for real-time music, from IRCAM (Puckette).'),
 ('SuperCollider', 'An audio server and programming language for synthesis (McCartney, 1996).'),
 ('Live coding', 'Writing and changing music software during a performance, usually with the code projected.'),
 ('Algorave', 'A club night of algorithmic, often live-coded dance music (since 2012).'),
 ('Eurorack', 'A modular synthesizer format introduced by Doepfer in the mid-1990s.'),
 ('Euclidean rhythm', 'The most even placement of k onsets among n steps (Toussaint).'),
 ('Neural audio synthesis', 'Generating or transforming audio with neural networks, such as RAVE and DDSP.'),
 ('Singeli', 'Very fast electronic dance music from Dar es Salaam.'),
 ('Batida', 'The club music of Lisbon\'s African diaspora, associated with Príncipe Discos.'),
 ('Gqom', 'Minimal broken-beat house from Durban.'),
 ('Footwork', 'Fast, polyrhythmic dance music from Chicago, made for footwork battles.'),
 ('Hauntology', 'Mark Fisher\'s term for culture haunted by lost futures.')])
lines('Reading list: history and theory', [
 ('Studios', a('Schaeffer', SCHAEFFER) + '. ' + a('Radiophonic Workshop', RADIOPHONIC) + '. ' + a('Oram', ORAM_RES) + '. ' + a('Meta-Xenakis', META_XENAKIS)),
 ('Art school and pop', a('Art into Pop', ART_INTO_POP) + '. ' + a('Industrial media ecology', GODDARD_TG) + '. ' + a('Lena, Banding Together', LENA)),
 ('Detroit and sonic fiction', a('Eshun', ESHUN_READER) + '. ' + a('Sicko', SICKO_REV) + '. ' + a('Underground Resistance', UR_SCHUMACHER)),
 ('Glitch and microsound', a('Cascone', CASCONE) + '. ' + a('Roads', ROADS) + '. ' + a('Hainge', HAINGE) + '. ' + a('Church', CHURCH)),
 ('Tools', a('Max at Seventeen', PUCKETTE) + '. ' + a('SuperCollider', MCCARTNEY) + '. ' + a('Live coding', COLLINS03) + '. ' + a('Sonic Technologies', STRACHAN) + '. ' + a('RAVE', RAVE)),
 ('Criticism', a('Rationalizing Culture', BORN_RC) + '. ' + a('Music and Digital Media', BORN_MDM) + '. ' + a('Sonic Warfare', GOODMAN) + '. ' + a('Beyond Unwanted Sound', THOMPSON) + '. ' + a('Low End Theory', JASEN) + '. ' + a('Audio Culture', AUDIO_CULTURE) + '. ' + a('Together, Somehow', GARCIA))])
lines('Reading list: scenes and economics', [
 ('Warp and IDM', a('Artificial Intelligence oral history', AI_ORAL) + '. ' + a('IDM list', IDM_VICE) + '. ' + a('IDM as minor literature', ALWAKEEL) + '. ' + a('NTS Sessions', AE_NTS_RA)),
 ('Design', a('The Designers Republic', TDR_EYE) + '. ' + a('Tomato', TOMATO_EYE)),
 ('Internet genres', a('Microsound to Vaporwave', BORN_HAWORTH) + '. ' + a('Vaporwave aesthetics', COLE_VAPOR) + '. ' + a('Deconstructed club', DECON) + '. ' + a('Footwork', FOOTWORK)),
 ('Global scenes', a('Nyege Nyege', NYEGE_BC) + '. ' + a('Koechlin', NYEGE_YTM) + '. ' + a('Singeli', SINGELI) + '. ' + a('Príncipe', PRINCIPE_CH) + '. ' + a('Gqom', GQOM_RBMA) + '. ' + a('NAAFI', NAAFI_RBMA) + '. ' + a('SVBKVLT', SVBKVLT_BC)),
 ('Economics', a('Hesmondhalgh 2020', HESMONDHALGH) + '. ' + a('Music Streaming around the World', HESMONDHALGH_LUMINOS) + '. ' + a('Platform imaginaries', BANDCAMP_PLAT) + '. ' + a('FACTS 2024', FACTS24)),
 ('AI', a('Jukebox', JUKEBOX) + '. ' + a('MusicGen', MUSICGEN) + '. ' + a('Ethics review', BARNETT) + '. ' + a('Where does the buck stop?', MORREALE) + '. ' + a('Deezer 2026', DEEZER_JUL))])
sec('Colophon', f'''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 4.07, December 15, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written from the books, papers, label and festival pages and press reports linked throughout, with DOIs checked against Crossref, arXiv identifiers against arXiv and web addresses for a live page. Dates, deals, rulings and counts are reported as their sources give them; where sources disagree (founding years, crowd sizes, upload shares) the text says so or uses the more conservative figure. Company statistics, such as Deezer's AI-upload counts, are the companies' own. No artwork, cover art or recorded music by any artist is reproduced: works are described and linked. The demonstration (scripts/demo55.py, seconds to run) generates an original piece from code alone; the figures (scripts/art55.py) are drawn from it or schematic. Planned publication counts were not collected because OpenAlex, the arXiv API and dblp all refused or failed on the day.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('4.07', 'December 15, 2026', TITLE, SUBTITLE, DESC, 'ELECTRONIC|EXPERIMENT', 'Thirteen concentric rings, each carrying an evenly spaced rhythm of one to thirteen onsets in sixteen steps, every fourth ring joined into a polygon.', body)
os.makedirs(f'{ROOT}/issues/4/articles/07', exist_ok=True)
open(f'{ROOT}/issues/4/articles/07/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
