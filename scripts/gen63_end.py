# Part 11 (map and assessment), glossary, reading list and colophon of article 5.03, run from gen63.py via exec().
opener(11, 'Map', 'THE MAP', 'The whole landscape on two pages, and what remains open.')
table('The map, 1971–1999', ['Venue', 'Type', 'Years', 'Place', 'Archive'], [
 ['YIPL / TAP', 'Phreak newsletter', '1971–1984', 'New York', a('textfiles.com', TF_TAP)],
 ['Die Datenschleuder', 'Club magazine', '1984–', 'Hamburg, Berlin', a('ds.ccc.de', DS_DL)],
 ['2600', 'Print quarterly', '1984–', 'New York', a('2600.com', T2600)],
 ['cDc textfiles', 'Literary textfiles', '1984–', 'Lubbock, Texas', a('textfiles.com', TF_CDC)],
 ['Phrack', 'E-zine', '1985–', 'St. Louis, then everywhere', a('phrack.org', PHRACK)],
 ['LoD/H Technical Journal', 'E-zine', '1987–1990', 'US', a('textfiles.com', TF_LOD)],
 ['Hack-Tic', 'Print magazine', '1989–1994', 'Amsterdam', a('hacktic.nl', HACKTIC)],
 ['Computer Underground Digest', 'E-mail digest', '1990–2000', 'DeKalb, Illinois', a('textfiles.com', TF_CUD)],
 ['40Hex, VLAD, 29A', 'Virus zines', '1991–2000s', 'US, Australia, Spain', a('textfiles.com', TF_VIRUS)],
 ['Diskmags', 'Executable magazines', '1987–', 'Europe', a('Pouet', POUET) + ', ' + a('Demozoo', DEMOZOO)],
 ['ANSI art packs, NFOs', 'Art and release files', '1990–', 'Global', a('16colo.rs', SIXTEEN) + ', ' + a('Defacto2', DEFACTO2)],
 ['Bugtraq', 'Mailing list', '1993–2021', 'US', a('seclists.org', BUGTRAQ)],
 ['L0pht / HNN', 'Group site, news', '1992–2000', 'Boston', a('NSA briefing book', L0PHT_NSA)],
 ['BFi', 'E-zine', '1998–2000s', 'Italy', a('Wayback', BFI)],
 ['neworder.box.sk', 'Security portal', '1998–2012', 'Slovakia', a('Wayback', NEWORDER)],
 ['Packet Storm', 'File archive', '1998–', 'US', a('packetstorm.news', PACKETSTORM)],
 ['attrition.org', 'Mirror, criticism', '1998–', 'US', a('attrition.org', ATTRITION)],
 ['Xakep', 'Commercial magazine', '1999–', 'Moscow', a('xakep.ru', XAKEP)]],
 'Years are as given by the archives and may be incomplete. Columns are as reported; several venues changed place and ownership.')
table('The map, 2000–2026', ['Venue', 'Type', 'Years', 'Place', 'Archive'], [
 ['Full-Disclosure', 'Mailing list', '2002–', 'Global', a('seclists.org', FULLDISC)],
 ['Anti-sec zines (~el8, h0no, ZF0)', 'Dox zines', '2000s', 'Global', 'Not linked (part 6)'],
 ['Uninformed', 'Journal-style zine', '2005–2008', 'US', a('uninformed.org', UNINFORMED)],
 ['Hack This Zine', 'Activist zine', 'mid-2000s', 'US', a('hackbloc.org', HACKBLOC)],
 ['Anonymous, LulzSec', 'Videos, releases', '2008–2012', 'Global', a('Hack_Curio', HACKCURIO) + ' for context'],
 ['HITB Magazine', 'Conference magazine', '2010–', 'Kuala Lumpur, Amsterdam', a('magazine.hitb.org', HITB)],
 ['PoC||GTFO', 'Polyglot zine', '2013–', 'US and global', a('index', POCGTFO) + ', ' + a('GitHub', POCGTFO_GH)],
 ['Paged Out!', 'One-page magazine', '2019–', 'Europe and global', a('pagedout.institute', PAGEDOUT)],
 ['tmp.0ut', 'ELF and vx zine', '2021–', 'Global', a('tmpout.sh', TMPOUT)],
 ['Conference media', 'Talk recordings', '1984–', 'Global', a('media.ccc.de', MEDIACCC) + ', ' + a('media.defcon.org', MEDIADC)],
 ['Fediverse and chat', 'Social media', '2022–', 'Global', a('infosec.exchange', INFOSECEX) + '; chat servers are not archived'],
 ['Phrack revival', 'E-zine', '2007–', 'Global', a('phrack.org', PHRACK)]],
 'Archives of hacker culture with context: ' + a('Hack_Curio', HACKCURIO) + ', ' + a('the Malware Museum', MALWAREMUSEUM) + ', ' + a('BBS: The Documentary', BBSDOC) + ', ' + a('Archive Team', ARCHIVETEAM) + '.')
table('Settled and open', ['Question', 'State', 'Main sources'], [
 ['Did the hacker press create the security field\'s technical literature?', 'Largely settled for 1996–2010; Phrack and the lists served as its preprint server', a('Shacham', SHACHAM) + ', Phrack table in part 6'],
 ['Does disclosure help attackers or defenders?', 'Both; coordinated disclosure is the compromise the evidence supports', a('Arora', ARORA) + ', ' + a('Bilge and Dumitraş', BILGE)],
 ['Is publishing about systems protected speech?', 'Mostly, since Neidorf; tested in the DeCSS case', a('Sterling', STERLING) + ', ' + a('Corley', CORLEY)],
 ['Why did hacker groups decline?', 'Open; professionalization, platforms, and Strauss\'s Fisher-style argument', a('Strauss', PHRACK_FALL) + ', ' + a('Söderberg and Maxigas', SODERBERG_MAXIGAS)],
 ['How much of the hacker press survives?', 'Unknown; the BBS era is well collected, the portal era partly, the chat era hardly', a('Brügger', BRUGGER) + ', ' + a('Pew', PEW)],
 ['How should archives handle doxes and confessions?', 'Open; collectors keep, zine librarians restrict', a('Zine librarians\' code', ZINE_ETHICS)],
 ['Is the hacker zine an art form?', 'Argued in art theory and demoscene studies, rarely for hacker zines directly', a('Goriunova', GOR) + ', ' + a('Eve', EVE)],
 ['What did the hacker press look like outside the US, Germany and the Netherlands?', 'Barely studied', 'This article, part 3'],
 ['Who wrote it?', 'Overwhelmingly young men; no feminist history yet', a('Piepmeier', PIEPMEIER) + ' for method']])
essay('Assessment', 'ASSESSMENT', [
 "The hacker press is one of the longest-lived amateur publishing traditions of the computer age. From YIPL to Paged Out! it kept the same core: readers writing for readers, technique printed beside attitude, and a community defining itself by addressing itself. Its media changed every decade, newsletter, phile, e-zine, portal, list, PDF, but each new medium was used for that same purpose, and the old forms were revived when the new ones proved hard to keep.",
 "Its achievements are real. It documented telephone and computer systems that their owners kept secret; it created the technical literature of exploitation before universities did; it argued out, in public, the ethics of disclosure that the whole industry now follows; and it built archives, through volunteers, that are now the main sources for its history. Its failures are real too: a culture of bravado that tolerated crime, misogyny and doxing, and a romantic self-image that its own scholars have spent thirty years complicating.",
 "The scholarship is strongest on the people (Coleman, Thomas, Jordan and Taylor, Steinmetz) and on the infrastructure (Driscoll, Parikka), weakest on the publications as texts and objects. A history of the hacker zine as a form, with the methods of zine studies, media archaeology and book history, and with attention to non-English presses and to who was excluded, is the main open task. Its sources are online, if not for long: in textfiles.com, phrack.org and the Wayback Machine, and in the zines still being published in 2026."])
shout('Closing', 'GREETZ|TO ALL')
lines('Glossary', [
 ('Phile', 'A BBS-era text file, usually a tutorial or essay, with an ASCII header and greetings.'),
 ('E-zine', 'An electronic magazine: a numbered bundle of files with an editor and a table of contents.'),
 ('Phreaking', 'Exploring and exploiting the telephone network, originally through in-band signaling tones.'),
 ('BBS', 'Bulletin board system: a single computer reached by modem, with messages and files.'),
 ('Greetz', 'The list of greetings to friends and groups at the end of a file, a map of the author\'s network.'),
 ('NFO', 'The information file shipped with a warez release, typically with ASCII art.'),
 ('Diskmag', 'A demoscene magazine distributed as an executable program.'),
 ('Full disclosure', 'Publishing vulnerability details publicly, whether or not the vendor has fixed them.'),
 ('Coordinated disclosure', 'Reporting a vulnerability privately and publishing after a fix or a deadline.'),
 ('Anti-sec', 'A movement, from about 1999, against publishing exploits and against the security industry.'),
 ('Hacktivism', 'Hacking for political ends; the word is usually credited to cDc, 1996.'),
 ('Tactical media', 'Temporary, amateur, hit-and-run media interventions (Garcia and Lovink, 1997).'),
 ('Polyglot', 'A file valid in several formats at once, PoC||GTFO\'s signature.'),
 ('CDX', 'The Wayback Machine\'s capture index, queried for the table in part 5.')])
lines('Reading list: history and archives', [
 ('Primary archives', a('textfiles.com', TEXTFILES) + '. ' + a('Phrack', PHRACK) + '. ' + a('Datenschleuder', DS_DL) + '. ' + a('Hack-Tic', HACKTIC) + '. ' + a('Pouet', POUET) + '. ' + a('16colo.rs', SIXTEEN) + '. ' + a('Bugtraq', BUGTRAQ) + '. ' + a('neworder.box.sk, 2002', NEWORDER)),
 ('Current zines', a('Phrack 73', PHRACK_73) + '. ' + a('Paged Out!', PAGEDOUT) + '. ' + a('tmp.0ut', TMPOUT) + '. ' + a('PoC||GTFO', POCGTFO) + '. ' + a('2600', T2600) + '. ' + a('HITB Magazine', HITB)),
 ('Histories', a('Exploding the Phone', LAPSLEY) + '. ' + a('The Hacker Crackdown', STERLING) + '. ' + a('The Modem World', DRISCOLL) + '. ' + a('Cult of the Dead Cow', MENN) + '. ' + a('BBS: The Documentary', BBSDOC) + '. ' + a('L0pht hearings', L0PHT_NSA)),
 ('Archives research', a('The Archived Web', BRUGGER) + '. ' + a('History in the Age of Abundance?', MILLIGAN) + '. ' + a('How much of the web is archived?', AINSWORTH) + '. ' + a('Perma', ZITTRAIN) + '. ' + a('When Online Content Disappears', PEW) + '. ' + a('Hack_Curio', HACKCURIO)),
 ('In Phrack itself', a('The Conscience of a Hacker', PHRACK_MANIFESTO) + '. ' + a('A brief history of the Underground scene', PHRACK_64HIST) + '. ' + a('The Fall of Hacker Groups', PHRACK_FALL))])
lines('Reading list: theory', [
 ('Sociology and criminology', a('Jordan and Taylor', JORDAN_TAYLOR) + '. ' + a('Taylor', TAYLOR) + '. ' + a('Thomas', THOMAS) + '. ' + a('Holt', HOLT07) + '. ' + a('Steinmetz', STEINMETZ) + '. ' + a('Nissenbaum', NISSENBAUM)),
 ('Anthropology', a('Coding Freedom', COLEMAN_CF) + '. ' + a('Hacker practice', COLEMAN_GOLUB) + '. ' + a('Phreaks, Hackers, and Trolls', COLEMAN_PHT) + '. ' + a('Weapons of the Geek', COLEMAN_GEEK) + '. ' + a('Social Engineering', GEHL_LAWSON)),
 ('Critical theory', a('A Hacker Manifesto', WARK) + '. ' + a('Protocol', GALLOWAY) + '. ' + a('The Exploit', UMN_EXPLOIT) + '. ' + a('Hacking Capitalism', SODERBERG) + '. ' + a('Two Bits', KELTY) + '. ' + a('From Counterculture to Cyberculture', TURNER)),
 ('Zines and media archaeology', a('Notes from Underground', DUNCOMBE) + '. ' + a('Girl Zines', PIEPMEIER) + '. ' + a('Digital Contagions', PARIKKA) + '. ' + a('Digital Memory and the Archive', ERNST) + '. ' + a('Mechanisms', KIRSCH) + '. ' + a('Warez', EVE)),
 ('Art and tactical media', a('Tactical Media', RALEY) + '. ' + a('ABC of Tactical Media', ABC_TM) + '. ' + a('Electronic Civil Disobedience', CAE_ECD) + '. ' + a('Art Platforms', GOR) + '. ' + a('Speaking Code', COX_MCLEAN) + '. ' + a('Kunst, Code und Maschine', BOTZ)),
 ('Security research', a('Arora et al.', ARORA) + '. ' + a('Frei et al.', FREI) + '. ' + a('Before We Knew It', BILGE) + '. ' + a('Zero Days, Thousands of Nights', RAND_ZERO) + '. ' + a('CrimeBB', CRIMEBB)),
 ('In bitfilter', a('2.04 New media art', BF_NETART) + '. ' + a('2.09 Phrack 73', BF_PHRACK) + '. ' + a('4.04 Post-internet art', BF_POSTNET) + '. ' + a('4.09 Gibson', BF_GIBSON) + '. ' + a('5.01 Resistance to AI', BF_ANTI) + '. ' + a('5.02 Collage and photomontage', BF_COLLAGE) + '. ' + a('5.04 Cyberpunk and cyberculture zines', BF_CYBERZINES))])
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 5.03, December 15, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written from the archives, zines and scholarship linked throughout, with DOIs checked against Crossref and web addresses for a live page on December 15, 2026. Demozoo and Defacto2 refuse automated requests and were confirmed by their standard addresses; the PoC||GTFO index sits behind a proof-of-work gate that admits browsers. Dates and editors of Phrack issues come from phrack.org; e-zine years come from the textfiles.com index, which its curator describes as incomplete. Claims about people and groups are reported as made by the cited sources. The three demonstrations (scripts/demo63.py) read only public index pages: Phrack tables of contents and release dates (no article bodies), the textfiles.com magazine index, and the Wayback Machine CDX index for eleven front pages. The Phrack classification uses simple keyword rules and is meant to show trends. A planned count of scholarly publications from OpenAlex was dropped because the API's shared daily budget was exhausted.</dd>
    <dt>Left out</dt><dd>As a cultural history for defenders and readers, this article does not link or summarize exploit code, technique articles, proof-of-concept repositories or malware-sample libraries, and it names technical articles only by title and topic. Zines and releases built from other people's private data (the anti-sec dox zines, Zero for 0wned, hacktivist data dumps) and operational hacktivist how-to texts are described from scholarship and press coverage and not linked.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('5.03', 'December 15, 2026', TITLE, SUBTITLE, DESC, 'HACKER|ZINES', 'A block-letter ASCII header above a column of plain text, ending in a long list of greetings.', body)
os.makedirs(f'{ROOT}/issues/5/articles/03', exist_ok=True)
open(f'{ROOT}/issues/5/articles/03/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
