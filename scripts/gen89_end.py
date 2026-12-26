# Settled and open, assessment, glossary, reading list and colophon of article 7.04, run from gen89.py.

table('Settled and open', ['Question', 'State of the argument', 'Main sources'], [
 ['Is the between a place, not a gap?', 'Established in philosophy (Plato, Weil, Desmond) and media theory (Serres, Peters); art of the wire assumes it', a('Desmond', DESMOND_BETWEEN) + ', ' + a('Peters', PETERS_AIR) + ', ' + a('Serres', PARASITE)],
 ['Is the network immaterial?', 'No: cables, data centers, energy and labor are measurable', a('Starosielski', STAROSIELSKI) + ', ' + a('Hu', HU_CLOUD) + ', ' + a('IEA', IEA_AI) + '; our cable count'],
 ['Can a work of transit be conserved?', 'Partly: emulation keeps appearance, not timing; recording keeps one path', a('Re-collection', RECOLLECTION) + ', ' + a('Rhizome', ANTHOLOGY)],
 ['Do canonical net artworks survive?', f'Mostly, while someone pays: {LIVE} of {NW} in our sample', 'Part 6'],
 ['Does infrastructure art escape the sublime?', 'Disputed; works that operate on the channel do better than images of it', a('Hyperallergic on Paglen', PAGLEN_HYPER) + ', ' + a('Vishmidt', EFLUX_155)],
 ['Is "metaxological" a useful critical term?', 'Open: a heuristic for grouping works, with theological baggage', 'Part 1'],
 ['Did tokens rematerialize net art?', 'Partly and briefly; the token certifies a link that rots', a('2.04', BF_NEWMEDIA) + ', ' + a('4.04', BF_POSTNET)],
 ['Has the wire become a condition rather than a subject?', 'Arguably, by 2026: surveys, festivals and magazines treat it as given', a('Whitney', WHITNEY_ESSAY) + ', ' + a('Spike', SPIKE_85)]])

essay('Assessment', 'ASSESSMENT', [
 "The philosophy of the between gives art of the wire a better vocabulary than the one it usually borrows. \"Immaterial\", \"virtual\" and \"cloud\" describe the network as absence; metaxu, the parasite, protocol and the elemental describe it as a place with inhabitants, rules, owners and weather. Desmond's fourfold, used loosely, sorts the works: univocal visualizations that render data as clean form, equivocal glitches and errors, dialectical works that expose the protocol while it completes, and metaxological works whose subject is the transit itself and that hold it open: <i>Summer</i>, <i>The Pirate Cinema</i>, <i>Hole-in-Space</i>, the candy spill, Solar Protocol.",
 "The art history is longer than the internet. Duchamp's delay, Moholy-Nagy's phone call, Fluxus scores, Tinguely and Metzger, Haacke's telex and the telematic art of the 1980s made duration, transmission and perishing into form before the web existed; net.art inherited the problems along with the methods, including the market's ability to rematerialize whatever art dematerializes. The infrastructure art of the 2010s corrected the romance of the immaterial by going to the beaches, manholes and data centers; its weakness is a tendency to make the infrastructure sublime.",
 f"Our measurements give the between a size: {n(TOTAL_KM)} kilometers of submarine cable, seven and a half light-seconds long; round trips to other continents {min(m['stretch'] for m in TR)} to {max(m['stretch'] for m in TR)} times slower than light allows; a page that spends most of its time establishing a relation before it sends anything; and early artworks that survive at their addresses only while someone keeps paying for them. The works that matter most on this subject make that size felt, and the conservation of those works will be, for a long time, the conservation of a relation rather than an object."])

shout('Closing', 'THE|BETWEEN')

lines('Glossary', [
 ('Metaxu, metaxy', 'Greek for "between"; in Plato the daimonic realm of messengers, in Weil the intermediate goods that separate and connect, in Voegelin the tension of human existence.'),
 ('Metaxological', "William Desmond's fourth sense of being, after the univocal, equivocal and dialectical: mediation held open, without either term absorbing the other."),
 ('Passio essendi, conatus essendi', "Desmond's terms for the patience of being (having been given to be) and the endeavor to be (self-preserving striving)."),
 ('Parasite', "Serres's figure of the third in every relation: the guest, the biological parasite and noise on the line."),
 ('Protocol', "Galloway's term for the rules (TCP/IP, DNS, HTTP) that govern a decentralized network as a form of distributed control."),
 ('Elemental media', "Peters's widening of media to the elements, environments and techniques that make existence possible."),
 ('Event score', 'A short written instruction that is the artwork, performed by anyone or only imagined (Fluxus).'),
 ('Dematerialization', 'Lippard and Chandler\'s 1968 term for the turn from objects to ideas, documents and processes in conceptual art.'),
 ('Telematic art', "Roy Ascott's term for art made through computer-mediated telecommunication networks."),
 ('Landing site', 'The beach or shore station where a submarine cable comes ashore; few sites carry most of a region\'s traffic.'),
 ('Fiber floor', 'The minimum possible round-trip time: twice the distance divided by the speed of light in glass (about 204,000 km/s).'),
 ('TCP segment, TLS record', 'The pieces in which a page crosses the network (segments of at most about 1,448 bytes) and is decrypted (records of up to 16 KB).'),
 ('Link rot', 'The loss of a web resource at its address; reference rot, when the address answers with different content.'),
 ('Emulation', 'Running old software inside a simulation of the hardware and operating system it was made for, as a conservation strategy.'),
 ('Infrastructural sublime', 'The aesthetic of vast, inaccessible technical systems that produces awe instead of understanding; a recurring critique of infrastructure art.')])

lines('Reading list', [
 ('The between', a('Plato, Symposium 202e', SYMPOSIUM) + '. ' + a('Metaxy', METAXY) + '. ' + a('Desmond, Being and the Between', DESMOND_BETWEEN) + '. ' + a('Art, Origins, Otherness', DESMOND_AOO) + '. ' + a('Thinking Metaxologically', DESMOND_THINKING) + '. ' + a('Notes on metamodernism', METAMOD) + '.'),
 ('Media theory', a('Serres, The Parasite', PARASITE) + '. ' + a('Shannon 1948', SHANNON) + '. ' + a('Peters, Speaking into the Air', PETERS_AIR) + '. ' + a('The Marvelous Clouds', PETERS_CLOUDS) + '. ' + a('Galloway, Protocol', PROTOCOL) + '. ' + a('Excommunication', EXCOMM) + '.'),
 ('Infrastructure', a('Starosielski, The Undersea Network', STAROSIELSKI) + '. ' + a('Hu, A Prehistory of the Cloud', HU_CLOUD) + '. ' + a('Parikka, A Geology of Media', PARIKKA_GEOLOGY) + '. ' + a('Mattern', MATTERN) + '. ' + a('Hogan on data centers and water', HOGAN_WATER) + '. ' + a('Bratton, The Stack', BRATTON_STACK) + '.'),
 ('Time and memory', a('Chun, The Enduring Ephemeral', CHUN_EPHEMERAL) + '. ' + a('Updating to Remain the Same', CHUN_UPDATING) + '. ' + a('Ernst, Digital Memory and the Archive', ERNST_ARCHIVE) + '. ' + a('Re-collection', RECOLLECTION) + '. ' + a('The Cobweb', COBWEB) + '.'),
 ('Antecedents', a('Burnham, Systems Esthetics', BURNHAM_SYSTEMS) + '. ' + a('Dematerialization', DEMATERIALIZATION) + '. ' + a('Auto-destructive art', METZGER) + '. ' + a('30 Years after Les Immatériaux', IMMATERIAUX_30) + '. ' + a('Hole-in-Space', HOLE_IN_SPACE) + '.'),
 ('Works and essays', a('Net art lives', WHITNEY_ESSAY) + '. ' + a('Summer', SUMMER_RHIZOME) + '. ' + a('The Glitch Moment(um)', MENKMAN_MOMENTUM) + '. ' + a('In Defense of the Poor Image', POOR_IMAGE) + '. ' + a('Red Lines', ROTH_REDLINES) + '. ' + a('Solar Protocol', SOLAR_PROTOCOL) + '. ' + a('Anatomy of an AI System', ANATOMY_AI) + '.'),
 ('Critique and the present', a('Vishmidt, Infrastructural Critique', EFLUX_155) + '. ' + a('Lovink, Extinction Internet', LOVINK_EXTINCTION) + '. ' + a('The Sublimity of the Surveillance State', PAGLEN_HYPER) + '. ' + a('Poetics of Encryption', POETICS_ARTFORUM) + '. ' + a('Spike #85', SPIKE_85) + '.'),
 ('In bitfilter', a('0.01 low-resolution computer art', BF_LOWRES) + '. ' + a('1.03 digital art since 2025', BF_DIGART) + '. ' + a('2.04 internet and new media art', BF_NEWMEDIA) + '. ' + a('3.11 event and being', BF_EVENT) + '. ' + a('4.04 post-internet art', BF_POSTNET) + '. ' + a('4.06 New York creative computing', BF_NYCCC) + '. ' + a('4.07 electronic music', BF_MUSIC) + '. ' + a('5.02 collage', BF_COLLAGE) + '. ' + a('6.04 minor theory', BF_MINOR) + '. ' + a('6.10 against crawlers', BF_CRAWLERS) + '.')])

sec('Colophon', f'''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 7.04, December 26, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Demonstration</dt><dd>scripts/demo89.py, run December 26, 2026, about fifteen minutes in all. (1) Cables: the {n(CB['n_cables'])} cable records of TeleGeography's public submarine cable map API, fetched at four per second; lengths parsed from the stated "length" field ({n(CB['n_with_length'])} have one); only aggregates are kept, and the raw records stay in the git-ignored cache. Light time uses a group index of 1.468. The map is published under CC BY-SA 4.0 with attribution required; its geocoded data is a licensed commercial product, so no routes or coordinates are reproduced. (2) Traceroute (-n, three probes per hop, two-second wait, thirty hops) and ten pings to ftp.fau.de, ftp.jaist.ac.jp, mirror.aarnet.edu.au, mirror.ac.za and mirror.ufscar.br from a home connection in New York; destination coordinates are the cities the mirrors are operated from, which may differ from the machines' exact sites; hops 1–3 and all addresses and host names are discarded. (3) Five fetches of {PG['url']} over Python's ssl module with identity encoding, timing every recv(). (4) The first addresses of {NW} works, fetched with curl following redirects, and the Internet Archive's CDX API for each address's first capture.</dd>
    <dt>Links</dt><dd>DOIs were checked against Crossref and every other URL fetched on December 26, 2026 (scripts/demo89_linkcheck.py). Rhizome's Net Art Anthology and editorial pages, the Metropolitan Museum's collection page and Melville House's book page refused automated requests and were confirmed through Internet Archive snapshots; Seeing Networks in New York City is offline and is linked through its February 2025 snapshot. Some works are linked at their original addresses, which is part of the subject.</dd>
    <dt>Sources</dt><dd>Works, dates and exhibitions are taken from artist, museum, publisher and festival pages and Wikipedia, each linked; magazine and journal arguments are attributed and paraphrased, with short quotations only. Desmond's four senses are paraphrased from the publisher's description of Being and the Between and its secondary literature; the analogies to networks are ours. Some details are given from standard references without a linked source: Duchamp's Green Box note on "delay"; the dispute over Moholy-Nagy's telephone pictures; Fluxus and mail art history; Metzger's 1961 South Bank demonstration; Lippard's 1973 postface; Ascott's eleven sites; Robert Adrian's 1982 project; the details of Les Immatériaux's headphones and sites; Weil's prisoners; Haacke's News; Jevbratt's method; Staehle's 2001 view of Lower Manhattan; Bitnik's Random Darknet Shopper; Oliver's Transparency Grenade; Arnall's rod and the Telefónica site; and Abu Hamdan's Saydnaya.</dd>
    <dt>Not covered</dt><dd>The market and AI art (2.04), post-internet art and the new aesthetic (4.04) and digital art theory since 2025 (1.03) are linked rather than repeated. Sound art of transmission beyond Lucier and Basinski is in 4.07.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('7.04', 'December 26, 2026', TITLE, SUBTITLE, DESC, 'THE|WIRE', f"Forty-eight faint fibers sagging across a black field like cable on a seabed; along them, about {BEST['segments_at_1448']} short bright dashes, one for each TCP segment in which one page of this site crossed the network, placed by arrival time, with most of the picture left as empty glass between them.", body)
os.makedirs(f'{ROOT}/issues/7/articles/04', exist_ok=True)
open(f'{ROOT}/issues/7/articles/04/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
