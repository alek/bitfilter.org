# Part 12 (assessment), glossary, reading lists and colophon of article 5.04, run from gen64.py via exec().
opener(12, 'Assessment', 'STATE', 'What is settled, what is argued, what is open.')
table('Settled and open', ['Question', 'State of the debate', 'Main sources'], [
 ['Did the counterculture shape personal computing?', 'Settled in outline; Turner\'s account is standard, though centered on Brand\'s network', a('Turner', TURNER) + ', ' + a('Turner 2005', TURNER_WELL)],
 ['Was the Californian Ideology neoliberal or romantic?', 'Both readings are argued; most now combine them', a('Barbrook and Cameron', BARBROOK_CAMERON) + ', ' + a('Streeter', STREETER)],
 ['Is cyberlibertarianism a right-wing politics?', 'Argued strongly; disputed by those who see a left-libertarian strand', a('Winner', WINNER) + ', ' + a('Golumbia', GOLUMBIA)],
 ['Was the neurozine counterculture absorbed or self-commodified?', 'Open; Frank\'s thesis is powerful but totalizing', a('Frank', FRANK) + ', ' + a('Sobchack', SOBCHACK)],
 ['How central were women and Black writers to cyberculture?', 'More than the magazines show; their work is archived elsewhere', a('Nelson', NELSON) + ', ' + a('Cyberfeminism Index', CFINDEX)],
 ['Does TESCREAL describe a real ideological bundle?', 'Contested; historically suggestive, analytically debated', a('Gebru and Torres', GEBRU_TORRES) + ', ' + a('Mondo response', MONDO_TESCREAL)],
 ['Was the European net criticism more accurate?', 'On platforms and labor, largely yes; it had less influence', a('Lovink', LOVINK_DF) + ', ' + a('Mute', MUTE)],
 ['Did print survive the network?', 'Yes, as a niche and as an art form', a('Ludovico', LUDOVICO14)],
 ['Are the archives representative?', 'No; they reflect donors and fans', a('anarchivism', ANARCH) + ', ' + a('Whole Earth Index', WE)]])
essay('Assessment', 'ASSESSMENT', [
 "The cyberculture zines were right about the importance of what was coming and wrong about almost everything else. They correctly saw that networked computers would change publishing, community, sexuality, politics and work, and they saw it a decade before most institutions did. They imagined the change as liberation from bodies, states, scarcity and hierarchy, and they were mistaken about who would own the network, what it would be paid for with and whom it would empower. The small magazines that said so at the time, Processed World, Mute, the nettime list, Variant and the cyberfeminists, were more accurate and less read.",
 "As intellectual history, the period's achievement is a style of thought: the mixing of theory, technology, art, drugs and fiction in one cheap or glossy publication, without a discipline to police the borders. Beyond Cyberpunk! putting Baudrillard and gadget catalogs in the same stack, Cheap Truth treating criticism as agitation and Mondo making the cover the argument were real inventions, and they are the zines' most usable legacy. Their worst habit, the conversion of every political question into a question of tools and consciousness, is also their most influential one, and it is being repeated now in the language of AI.",
 "The scholarship has reached a stable view on the history (Turner), a lively argument on the politics (Barbrook and Cameron against the romantics, Golumbia against the libertarians) and an open question on the present: whether the return of the extropian and techno-optimist canon in AI is a revival of a defeated idea or the first full test of it. The zines themselves are now easier to read than at any time since they were published, scanned by fans and institutions, and reading them, rather than reading about them, is the best protection against both nostalgia and dismissal."])
shout('Closing', 'ACCESS|DENIED')
lines('Glossary', [
 ('Access to tools', 'The Whole Earth Catalog\'s motto: self-sufficiency through information about tools.'),
 ('Neurozine', 'bOING bOING\'s word for a zine about altering and extending the mind.'),
 ('Cyberdelia', 'The fusion of psychedelic and digital culture in the late 1980s and early 1990s.'),
 ('Smart drugs', 'Substances promoted in the period as cognitive enhancers; mentioned here as discourse only.'),
 ('Teledildonics', 'Ted Nelson\'s word for sex transmitted through networks.'),
 ('Extropy', 'The opposite of entropy: the extropians\' name for unlimited growth of order and capability.'),
 ('Crypto-anarchy', 'The view that strong cryptography and digital cash would make states obsolete (Timothy May).'),
 ('Californian Ideology', 'Barbrook and Cameron\'s name for the fusion of counterculture and free-market technological determinism.'),
 ('Cyberlibertarianism', 'Winner\'s term for technological determinism joined to radical libertarian politics.'),
 ('Hip consumerism', 'Thomas Frank\'s term for nonconformity sold as a product.'),
 ('Culture jamming', 'Altering media and advertising to subvert their messages (Negativland, Dery, Adbusters).'),
 ('Net criticism', 'Netzkritik: criticism of networked culture by its users, developed on nettime.'),
 ('Tactical media', 'Temporary, do-it-yourself media interventions (Next 5 Minutes, Garcia and Lovink).'),
 ('Afrofuturism', 'Black speculative culture as a chronopolitical practice (Dery, Nelson, Eshun).'),
 ('TESCREAL', 'Gebru and Torres\'s acronym for a bundle of ideologies behind the pursuit of AGI.'),
 ('Visioneering', 'McCray\'s term for making speculative technologies seem imminent.')])
lines('Reading list: the zines', [
 ('Whole Earth', a('Whole Earth Index', WE) + '. ' + a('Whole Earth Review, May 1985', WE_MAY85) + '. ' + a('Signal', WE_SIGNAL) + '. ' + a('Space Colonies', WE_SPACE) + '. ' + a('Radical Software', RADSOFT) + '. ' + a('Computer Lib', IA_COMPLIB)),
 ('Science fiction', a('Cheap Truth', CHEAPTRUTH) + '. ' + a('Science Fiction Eye 1', IA_SFEYE1) + '. ' + a('Beyond Cyberpunk!', BCP)),
 ('Neurozines', a('High Frontiers', AN_HF) + '. ' + a('Reality Hackers', AN_RH) + '. ' + a('Mondo 2000', AN_MONDO) + '. ' + a('bOING bOING', AN_BOING) + '. ' + a('Future Sex', FUTSEX) + '. ' + a('Mondo 2000 History Project', MONDO_HIST)),
 ('Design and the fringe', a('Language Technology / Electric Word', AN_LT) + '. ' + a('Verbum', AN_VERBUM) + '. ' + a('Emigre', EMIGRE) + '. ' + a('FringeWare Review', AN_FW) + '. ' + a('Factsheet Five', AN_F5) + '. ' + a('RE/Search', RESEARCH) + '. ' + a('Cybervision', AN_CYBERVISION)),
 ('Transhumanism and beyond', a('Extropy', AN_EXTROPY) + '. ' + a('Meet the Extropians', REGIS94) + '. ' + a('H+', AN_HPLUS) + '. ' + a('21C', AN_21C) + '. ' + a('Black Ice', AN_BLACKICE) + '. ' + a('Decoder', AN_DECODER)),
 ('Counter-voices', a('Processed World', AN_PW) + '. ' + a('Adbusters', ADBUSTERS) + '. ' + a('Mute', MUTE) + '. ' + a('nettime', NETTIME) + '. ' + a('Neural', NEURAL) + '. ' + a('Variant', VARIANT) + '. ' + a('Telepolis', TELEPOLIS))])
lines('Reading list: criticism and scholarship', [
 ('History', a('From Counterculture to Cyberculture', TURNER) + '. ' + a('The WELL', TURNER_WELL) + '. ' + a('The Net Effect', STREETER) + '. ' + a('The Visioneers', MCCRAY) + '. ' + a('Imaginary Futures', BARBROOK_IF) + '. ' + a('Reading Writing Interfaces', EMERSON)),
 ('Critique', a('The Californian Ideology', BARBROOK_CAMERON) + '. ' + a('Cyberlibertarian Myths', WINNER) + '. ' + a('Cyberselfish', BORSOOK96) + '. ' + a('Cyberlibertarianism', GOLUMBIA) + '. ' + a('The Conquest of Cool', FRANK) + '. ' + a('Burning Man at Google', TURNER_BM)),
 ('Reading the zines', a('Sobchack', SOBCHACK) + '. ' + a('Flame Wars', FLAMEWARS) + '. ' + a('Escape Velocity', DERY_EV) + '. ' + a('TechGnosis', DAVIS_TG) + '. ' + a('Cyberia', RUSHKOFF) + '. ' + a('Hacking Away at the Counterculture', ROSS90)),
 ('Bodies and difference', a('Stone', STONE) + '. ' + a('Hayles', HAYLES93) + '. ' + a('Hillis', HILLIS) + '. ' + a('Foster', FOSTER) + '. ' + a('Afrofuturism', NELSON) + '. ' + a('Eshun', ESHUN) + '. ' + a('Cyberfeminism Index', CFINDEX)),
 ('Europe and print', a('Dark Fiber', LOVINK_DF) + '. ' + a('Post-Digital Print (review)', LUDOVICO_PDP) + '. ' + a('Post-digital publishing', LUDOVICO14) + '. ' + a('Pranking Rhetoric', HAROLD)),
 ('After', a('Platform Capitalism', SRNICEK) + '. ' + a('Surveillance Capitalism', ZUBOFF) + '. ' + a('TESCREAL', GEBRU_TORRES) + '. ' + a('Crypto Anarchy, Cyberstates, and Pirate Utopias', LUDLOW_CA) + '. ' + a('Routledge Companion to Cyberpunk Culture', RCC)),
 ('In bitfilter', a('2.04 New media art', BF_NETART) + '. ' + a('3.04 Graphic design', BF_GD) + '. ' + a('4.04 Post-internet art', BF_POSTNET) + '. ' + a('4.09 Gibson', BF_GIBSON) + '. ' + a('5.01 Resistance to AI', BF_ANTI) + '. ' + a('5.02 Collage', BF_COLLAGE) + '. ' + a('5.03 Hacker zines', BF_HACKZINES))])
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 5.04, December 16, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written from the zines, archives and scholarship linked throughout, with DOIs checked against Crossref and web addresses for a live page on December 16, 2026. Publication details (places, dates, editors, issue counts) come from the archives and the magazines' own pages and are reported as they give them; several are approximate, and where sources disagree the text says so or uses the more cautious figure. Where a book has no stable public page, a scholarly review or a lending copy on the Internet Archive is linked. Claims about people and movements are reported as made by the cited sources. Drug coverage in these magazines is described as historical discourse only. No scanned magazine page is reproduced; the cover is an original composition. The three demonstrations (scripts/demo64.py, figures scripts/art64.py) read the uncopyrighted Ansible Editions text of Cheap Truth, the anarchivism.org infoboxes and the Internet Archive's public search index, and run in under a minute.</dd>
    <dt>Left out</dt><dd>Two titles in the list of sources that prompted this article, Virus 23 and Process, could not be identified with confidence in any archive or catalog and are not discussed. The founding details of Mediamatic are given from secondary knowledge and were not confirmed on its current site. The Internet Archive returned no download data for Omni's scans. No bibliometric count of the scholarship was attempted.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('5.04', 'December 16, 2026', TITLE, SUBTITLE, DESC, 'CYBER|ZINES', 'Six photocopies of one halftone page, each copied from the last, the dots thickening into blotches.', body)
os.makedirs(f'{ROOT}/issues/5/articles/04', exist_ok=True)
open(f'{ROOT}/issues/5/articles/04/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
