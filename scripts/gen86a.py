# Front matter, part 1 (the state of the scene) and part 2 (talk) of article 7.01, run from gen86.py.
AT = {v['label']: v for v in D['attention'].values()}
def views(l): return f"{AT[l]['avg2026']:,}"
NP = D['n_places']; BB = D['by_boro']

essay('A note before we start', 'A NOTE', [
 "This is a field guide to the New York underground as it stands at the end of 2026: the talk, the rooms, the parties, the clothes, the shelves and the neighborhoods where people in their twenties spend their nights, from the lowbrow to the highbrow. It covers 2024 to December 2026, and it is written against a deadline that every guide to a scene misses: by the time it is read, some of these rooms will have closed and some of these names will be over.",
 "bitfilter has mapped the city before, and this article does not repeat those maps. " + a('4.10', BF_AVANT) + " covered the institutional avant-garde (theater, dance, new music, the big clubs, microcinemas and the first account of Dimes Square); " + a('5.10', BF_BKLYN) + " mapped ninety music venues from five years of one critic's listings; " + a('4.06', BF_CREATIVE) + " covered creative computing and " + a('4.07', BF_ELECTRONIC) + " electronic music. Of the " + str(NP) + " places on this article's map, only " + str(D['overlap']) + " appear in those earlier maps (part 8). The emphasis here is on what they left out: the talk and its media, the little magazines and reading parties, the parties of the post-2024 generation, streetwear, bookstores, comedy, the Bronx and Harlem, and the politics of a city that elected a democratic-socialist mayor.",
 "<b>How it was made.</b> Claims are reported as claims, attributed to the outlet that made them, with dates. Every venue named was checked against a current source, and closures are reported as facts with their dates. A small program (scripts/demo86.py) measures the attention curves of the scene's artifacts from Wikipedia pageviews and maps the places discussed. What this article does not do: it gives no addresses for unlicensed parties, names no private individuals beyond public figures in their public roles, and says nothing about where to buy anything illegal. It describes a scene; it is not a door list."])

table('The map in one table', ['Scene', 'Where', 'What to know', 'Part'], [
 ['The talk', 'Lower Manhattan, online', 'Red Scare fading, the Friedland show rising, newsletters that throw parties', '2'],
 ['Little magazines', 'Brooklyn, the Lower East Side', 'The Drift, n+1, The Metropolitan Review, Heavy Traffic', '3'],
 ['Reading in public', 'Libraries, bars, parks', 'Reading parties, silent book clubs, phone-free nights', '3'],
 ['Clubs and parties', 'Bushwick, Ridgewood, East Williamsburg, the Bronx', 'Themed nights, a new queer generation, Pacha, bodega raves', '4'],
 ['Bands', 'Brooklyn, Ridgewood', 'Geese, the Dimes cohort grown up, rooms closing', '5'],
 ['Clothes', 'Bowery, Mulberry, Hester, Lafayette', 'Supreme after the sale, the grown-up tier, downtown designers', '6'],
 ['Skating', 'Tompkins, Coleman, the Brooklyn Banks', 'The Banks reopened after fifteen years', '6'],
 ['Screens and stages', 'Bushwick, Williamsburg', 'A short-film cinema, comedy rooms, theater', '7'],
 ['Galleries', 'Chinatown, Two Bridges', 'The boom recedes; Lyles & King closes', '7'],
 ['Neighborhoods', 'Five boroughs', 'From Canal Street to Mott Haven and Sugar Hill', '8'],
 ['Critique', 'Everywhere', 'Scene as content, who is left out, deep cuts', '9']],
 'The article\'s own grouping. Parts 1 and 9 are about the city as a whole.')

lines('Twelve things going around town', [
 ('The wake', 'Dimes Square is declared dead again, this time with a play about its last days and a restaurant seized by the state (part 1).'),
 ('The mood', 'A democratic-socialist mayor, elected with the help of indie-rock benefit shows, doubled grants for individual artists (part 1).'),
 ('Early nights', 'Surveys say young New Yorkers stay home more, drink less and go out earlier; the parties that thrive are cheap, themed or sober (parts 1 and 4).'),
 ('The talk show', 'The Adam Friedland Show grew from a podcast into an interview venue for senators and streamers alike (part 2).'),
 ('The masthead party', 'Little magazines are social scenes; launch lines stretch down the block (part 3).'),
 ('Reading as nightlife', 'Reading parties and phone-free nights spread from Brooklyn to the public library (part 3).'),
 ('The new queer underground', 'Organizers in their mid-twenties run a new circuit of parties and a community center (part 4).'),
 ('A Club Kid movie', 'An A24 film about a New York party promoter won a prize at Cannes in 2026 (part 4).'),
 ('Geese', 'A Brooklyn band on Saturday Night Live in January 2026; the first guitar band in years to cross over (part 5).'),
 ('Supreme in eyewear', 'Supreme now belongs to EssilorLuxottica; the scarcity model that defined downtown has thinned (part 6).'),
 ('The Banks', 'Skaters got the Brooklyn Banks back after fifteen years (part 6).'),
 ('Closings', 'Bluestockings, Lyles & King, KiKi\'s and, at year end, the Music Hall of Williamsburg (parts 3, 5, 7).')])

table('The scene in twenty dates', ['When', 'What'], [
 ['June 2024', 'Commentators describe a downtown avant-garde that is turning conservative and Catholic (CS Monitor)'],
 ['August 2024', 'Time Out reports a rave series inside a Bronx bodega'],
 ['2024', 'EssilorLuxottica agrees to buy Supreme from VF Corporation for $1.5 billion'],
 ['April 2025', 'The FADER reports a boom in themed club nights driven by young audiences priced out of concerts'],
 ['Spring 2025', 'Sovereign House, the scene\'s salon, closes when its lease ends'],
 ['June 24, 2025', 'Zohran Mamdani wins the Democratic primary for mayor'],
 ['September 2025', 'Bluestockings announces it will close at the end of 2025 after 26 years'],
 ['September 2025', 'Eckhaus Latta shows in a Walker Street walk-up; Elena Velez at The Box'],
 ['November 2025', 'Mamdani is elected mayor; the Red Scare hosts\' Wikipedia pages peak the same month'],
 ['December 2025', 'Public Records announces a 1,000-capacity venue at Bush Terminal; Music Hall of Williamsburg learns its lease will end'],
 ['January 2026', 'Geese play Saturday Night Live'],
 ['April 2026', 'Time Out reports that literary events have become a mainstream night out'],
 ['May 2026', 'An open-air Solomun party on the floor of the Fulton Fish Market in Hunts Point'],
 ['May 2026', 'Cannes gives Jordan Firstman\'s Club Kid the Un Certain Regard prize'],
 ['June 2026', 'Pacha New York opens on the old Brooklyn Mirage site; KiKi\'s is seized for unpaid taxes'],
 ['July 2026', 'Lyles & King closes in Chinatown after 118 exhibitions'],
 ['October 2026', 'Shorts Movie Theater opens on Troutman Street; the city doubles grants for artists to $10,000'],
 ['November 2026', 'Barnes & Noble opens the city\'s largest new bookstore in a decade on Avenue A'],
 ['December 2026', 'The FADER profiles a new generation of queer party organizers'],
 ['End of 2026', 'Music Hall of Williamsburg\'s lease runs out']],
 'Dates as reported by the sources cited in the parts that follow.')

# ---- Part 1 -----------------------------------------------------------------------------------------------------
opener(1, 'The state of the scene', 'STATE|OF|PLAY', 'After Dimes Square; the Mamdani mood; City Hall and the night; rent, early nights and staying home; what the attention curves show.')

essay('After Dimes Square', 'AFTER|DIMES', [
 "The scene that defined downtown in the early 2020s formed on a few blocks of Canal and Division Streets and took its name from the restaurant " + a('Dimes', WP_DIMES) + "; " + a('4.10', BF_AVANT) + " told its first chapter. The second chapter, 2024 to 2026, was a long wake. Sovereign House, the salon owned by a fintech founder that GQ had called the scene's last bastion and that hosted far-right speakers alongside fashion shows and magazine launches, closed when its lease ran out in the spring of 2025 (" + a('Wikipedia', WP_DIMES) + "). Matthew Gasda, whose apartment plays had satirized the scene from inside, completed a trilogy with " + a('The Last Days of Downtown', AIRMAIL_GASDA) + " in 2026, which Air Mail called a eulogy and Vice a post-mortem (" + a('TDF', TDF_GASDA) + ").",
 "Real estate tells the other half. In October 2025 the " + a('Commercial Observer', CO_DIMES) + " found the blocks turning from appliance stores and dumpling shops into a dining and hotel district with staying power; by May 2026 Le Dive, the wine bar on the Canal Street corner that photographs had made famous, was opening a second location in the West Village (" + a('Feed Me', LEDIVE_WV) + "). A conservative magazine argued that the scene " + a('did not die but grew up', BLAZE_DIMES) + "; the more accurate reading is that the posture moved online and the blocks stayed behind as a restaurant row.",
 "<b>What it left.</b> A vocabulary (contrarian, post-ironic, trad-curious), a set of media (part 2), a cohort of bands (part 5) and designers (part 6), and a lesson that later scenes learned: a downtown can be built from content before it has produced much work, and converted into rents within three years."],
 'Dimes Square\'s Wikipedia page drew about ' + views('Dimes Square') + ' views a month in 2026, roughly what it drew in 2024; its peak month was July 2025.')

essay('KiKi\'s and the end of an address', 'KIKI\'S', [
 "If the scene had an ending, it was administrative. In June 2026 New York State seized KiKi's, the Greek restaurant on Division Street that had served as the scene's canteen, for failing to pay about a million dollars in taxes, according to Bloomberg as cited by " + a('Wikipedia', WP_DIMES) + "; regulars spent the following weeks debating whether the scene was over. The same summer the Chinatown gallery that had been one of the first to arrive, Lyles & King, closed (part 7).",
 "The Drunken Canal, the scene's print newspaper, had already ended in 2022 (" + a('Wikipedia', WP_DRUNKEN) + "; " + a('Interview', INTERVIEW_CANAL) + "), and its co-founder moved to an online successor, " + a('Byline', MAGCULTURE_BYLINE) + ". By 2026 the institutions that remained from the Dimes years were the ones with low costs and a broadcast: a podcast, a radio station on Canal Street, a few galleries and a reading series.",
 "The pattern is old. Every downtown scene since SoHo has been followed by restaurants and hotels; what is new is the speed, and the fact that the scene's own media had sold the neighborhood as a brand before the first wine bar opened."])

essay('The Mamdani mood', 'THE|MOOD', [
 "The single largest change in the city's cultural weather between 2024 and 2026 was political. Zohran Mamdani, a 34-year-old democratic socialist, won the Democratic primary for mayor on June 24, 2025 and the general election that November (" + a('Wikipedia', WP_MAMDANI) + "). The FADER reported in October 2025 how musicians organized " + a('Indie Rockers for a Better New York', FADER_MAMDANI) + ", a benefit-show series started by Rachel Brown of Water From Your Eyes and Charlie Dore-Young of Sweet Baby Jesus, who had met at a Bushwick venue that closed in 2016. Brown told the magazine that nearly all the money they had ever made had gone to rent.",
 "The campaign recast the scene's central grievance, rent, as a political program, and it pulled a part of the downtown and Brooklyn music world into electoral politics for the first time in a generation. It also rearranged the contrarian scene. Ross Barkan argued that the election marked a change in mood that helped end Dimes Square, whose reactionary chic now looked like the losing side's aesthetic (as summarized by " + a('Wikipedia', WP_DIMES) + "). The Adam Friedland Show (part 2) interviewed the mayor-elect right after his victory.",
 "<b>Caution.</b> A mood is not a policy. The FADER's musicians were betting on affordability, and a year into the administration the rent of a Bushwick practice space has not changed because of a mayor. The measurable changes so far are in cultural funding and in who runs the city's night offices."],
 'Mamdani\'s Wikipedia page drew about 9.3 million views in November 2025 alone, more than half of what all the other artifacts in this article drew together over six years.')

essay('City Hall and the night', 'CITY|HALL', [
 "The administration's cultural moves are concrete. In October 2026 the city " + a('doubled the cap on grants', NYC_GRANTS) + " to individual artists and small nonprofits from $5,000 to $10,000, the first increase in nearly twenty years, and described the Department of Cultural Affairs budget for fiscal 2027 as the largest in its history; the same announcement included a partnership with the Metropolitan Opera for 70,000 free tickets for first-time operagoers. The city also created a new post, executive director of music, and named Rachael Pazdan to it (" + a('Daily Pioneer', DP_PAZDAN) + ").",
 "The Office of Nightlife's " + a('2026 annual report', NIGHTLIFE_REPORT) + " describes the office as a non-enforcement liaison between agencies and businesses, and organizes its work around business development, quality of life, safety and equity. Hospitality operators want more: permanent outdoor dining rules, dancing recognized in liquor licensing and faster permits (" + a('amNY', AMNY_TABLE) + ").",
 "For the underground, the relevant question is whether a friendlier City Hall changes the economics that closed its rooms: rent, insurance, liquor licensing and noise complaints. Grants of $10,000 help an artist; they do not keep a 200-capacity room open. The clubs that survived 2024 to 2026 did so by becoming bigger, institutional or multi-purpose (" + a('4.10', BF_AVANT) + ")."])

essay('Rent, early nights and staying home', 'EARLY|NIGHTS', [
 "The demand side changed as much as the supply. National surveys of young adults describe a generation that stays in: a 2026 YPulse summary reported that most Gen Z respondents stay home for at least half their weekends, citing saving money and recharging (" + a('YPulse', YPULSE_HOME) + "), and a year earlier the same firm linked falling interest in clubbing to closures (" + a('YPulse', YPULSE_CLUBS) + "). In New York, Time Out asked in April 2026 whether the city was becoming " + a('a 6 p.m. city', TO_6PM) + ", reporting a survey in which more New Yorkers preferred an early dinner to a late one.",
 "The scene adapted rather than shrank. The parties that grew were cheap, themed or sober (part 4); the literary event became a night out (part 3); run clubs turned into dating venues and after-parties. The common thread is a lower price of entry and a reason to be there that is not drinking. The underground that once ran on cheap rent and cheap beer now runs on cheap tickets and a shared activity.",
 "<b>A caveat on the evidence.</b> Most of these numbers come from market-research firms and promoters with an interest in the story, and few are specific to New York. They agree in direction; their magnitudes should be read loosely."])

image('Attention curves', 'curves', 160, "One strip per artifact: monthly English Wikipedia pageviews from January 2020 to November 2026, each scaled to its own peak; vertical lines mark January 2024 and January 2026. From the top, in order of peak month: " + '; '.join(f"{D['attention'][t]['label']} (peak {D['attention'][t]['peak'][:4]}-{D['attention'][t]['peak'][4:]})" for t in D['curve_order']) + ". Supreme and the Club Kids peaked in late 2020; Dimes Square in July 2025; Red Scare and both its hosts in November 2025, the month of the mayoral election (the data do not say why); Geese in January 2026, the month of Saturday Night Live; Elena Velez in February 2026. Pageviews measure curiosity, not importance: they are a proxy for when the wider internet looked something up. From scripts/demo86.py.")

image('Rising and fading', 'rising', 160, "One bar per artifact with a 2024 baseline: the ratio of its 2026 monthly average pageviews to its 2024 average, on a log scale centered on no change; bars to the right rose. From the top: " + '; '.join(f"{D['attention'][t]['label']} {r:.2f}" for t, r in D['ratio_order']) + ". The bands and designers who broke out in 2025 and 2026 are on the right; the Dimes-era media (Red Scare, Montez Press Radio, The Drunken Canal) and the revivals (indie sleaze, the Club Kids) are on the left, though Dimes Square itself held steady as a place name.")

# ---- Part 2 -----------------------------------------------------------------------------------------------------
opener(2, 'Talk', 'THE|TALK', 'Red Scare at eight; the talk-show turn; menswear talk; newsletters that throw parties; radio; the Catholic turn.')

essay('Red Scare at eight', 'RED|SCARE', [
 a('Red Scare', WP_REDSCARE) + ", the podcast hosted by the actress " + a('Dasha Nekrasova', WP_NEKRASOVA) + " and the writer " + a('Anna Khachiyan', WP_KHACHIYAN) + " from their homes in Lower Manhattan, turned eight in March 2026 and had released 487 episodes by mid-December. It began in 2018 associated with the so-called dirtbag left and is now associated with the new right and support for Donald Trump; it popularized the name Dimes Square, and its guest list over the years ran from Slavoj Žižek and Adam Curtis to Steve Bannon, Tucker Carlson and Curtis Yarvin.",
 "The business has shrunk. According to figures compiled on its Wikipedia page, the show's Patreon brought in about $38,800 a month in February 2026, down from $58,000 in February 2022, and paying members fell from 13,200 in November 2023 to 8,600 in April 2026. Our pageview data agree: interest in the show and in both hosts peaked in November 2025 and averaged in 2026 about half of its 2024 level.",
 "<b>Reading it.</b> Red Scare matters less as a show than as a template: two hosts, no producer, an ironic register that lets anything be said and nothing be meant, and a paid tier that turns listeners into a community. That template outlived the politics it was first used for, and every talk show in this part borrows from it."],
 'Red Scare averaged ' + views('Red Scare') + ' Wikipedia views a month in 2026; Dasha Nekrasova ' + views('Dasha Nekrasova') + ', Anna Khachiyan ' + views('Anna Khachiyan') + '.')

essay('The talk-show turn', 'TALK|SHOW', [
 "The podcast that rose as Red Scare fell came out of the same downtown world. " + a('The Adam Friedland Show', WP_FRIEDLAND) + ", co-created by Friedland and Nick Mullen out of their earlier podcast Cum Town, rebuilt itself as a late-night talk show on a set, with surreal character bits around straight interviews. Cultured magazine called it in April 2026 " + a('the vanguard of the new media interview', CULTURED_FRIEDLAND) + ", with guests ranging from the streamer Clavicular to Representative Ilhan Omar, and it interviewed Zohran Mamdani right after his election.",
 "The turn is from transgression to access. Where Red Scare's value was saying what others would not, the Friedland show's value is getting people others cannot, and letting the absurdity of the format do the critical work. It is the same downtown irony repurposed as a booking strategy.",
 "Its weakness is the one every interview show eventually faces: once politicians seek you out, the joke is on whom? For now the show keeps the joke on the guest, and its 2026 pageviews held at about " + views('The Adam Friedland Show') + " a month, above its 2024 level."])

essay('Menswear talk', 'FITS', [
 a('Throwing Fits', WP_FITS) + ", the menswear and culture podcast started in 2020 by James Harris and Lawrence Schlossman, is the clothes side of the same conversation: loud, funny, insider and commercially fluent, with collaborations such as a shirt with the English clothier " + a('Drake\'s', DRAKES_FITS) + ".",
 "Its importance to a guide like this one is as a taste engine. A recommendation on the show moves product in a way magazine coverage no longer does, and its listeners' favorite stores and brands (part 6) are a map of where downtown actually shops.",
 "<b>Critique.</b> The show's register, consumption as connoisseurship, is a good description of what streetwear became after its youth: a hobby for men with money and opinions. It is honest about that, which is more than most of its competitors."])

essay('Newsletters that throw parties', 'NEWS|LETTERS', [
 "The scene's most effective media in 2026 are newsletters that are also event promoters. " + a('Perfectly Imperfect', PI_EVENTS) + ", the recommendations newsletter that became a small social platform, says events are central to its identity and counts about twenty thousand users in New York; in May 2026 it co-hosted a party with Back Market devoted to people's old, sticker-covered laptops (" + a('The FADER', FADER_PI) + ") and launched a Brooklyn guide at the Ace Hotel.",
 "On the news side, " + a('Hell Gate', WP_HELLGATE) + ", the worker-owned city news site founded in 2022 by veterans of the Village Voice and Gothamist, is the closest thing the city has to an alt-weekly; the Columbia Journalism Review spent its 2024 election night at the outlet's watch party, under a disco ball (" + a('CJR', CJR_HELLGATE) + "). Its reporting on the end of Bluestockings (part 3) is an example of the beat: the economics of small cultural institutions, told from inside.",
 "The pattern is that media now earn trust in person. A newsletter that throws a party proves it has readers; a party that publishes a newsletter proves it has taste. Both are ways of selling access to a scene that cannot be found by searching."])

essay('Radio', 'RADIO', [
 a('The Lot Radio', LOT_ABOUT) + ", streaming around the clock from a shipping container on a triangular lot in Greenpoint since 2016, is the city's unofficial broadcaster of DJ culture; its founder told Brooklyn Magazine in December 2025 how he found the lot for sale in 2015 and how bookings work (" + a('Brooklyn Magazine', BKMAG_LOT) + "). In 2026 it remains where a young DJ in New York gets a first hour on air.",
 a('Montez Press Radio', WP_MONTEZ) + ", on the second floor of 46 Canal Street since 2019, is the other pole: an internet station, performance space and non-profit that hosted the readings and performances of the Dimes years (" + a('MPR', MPR) + "). Its pageviews have fallen by two-thirds since 2024 (part 1), but it is still on the air, which is more than most of the scene's institutions can say.",
 "Radio survived where print did not because it is cheap, live and social: a show is a hangout with a soundtrack, and its archive is a portfolio. Compared with the algorithmic feeds most listeners use, an hour chosen by a person is the scarce thing."])

essay('The Catholic turn', 'TRAD', [
 "A recurring story of 2022 to 2025 was that downtown's avant-garde had become conservative and Catholic. The Christian Science Monitor reported in June 2024 on " + a('New York\'s avant-garde conservatives', CSM_CATHOLIC) + ", among them a podcast host who said she felt more like an artistic degenerate than a conservative; The Week collected " + a('the debate over the trend', WEEK_CATHOLIC) + ", and a Manhattan parish's pastor complained in the National Catholic Register that viral coverage had depicted his church as " + a('a hip venue', NCR_PARISH) + " full of young right-wingers.",
 "The critics' case is that the turn was aesthetic: Gothic churches and Latin as costume, a way to signal opposition to liberalism without the social teaching. The defenders' case is that some converts were sincere and apolitical, and that a generation raised without religion found something real. Both can be true, and neither side has numbers; no survey measures a scene of a few hundred people.",
 "By 2026 the story had faded with the scene that carried it. What remains is a sensibility in fashion and film (rosaries as accessories, liturgy as set design) and a question the scene raised and did not answer: whether irony can be a road into belief."])

table('Talk: status, December 2026', ['Medium', 'Status', 'Signal'], [
 ['Red Scare', 'Running; paying members down a third since 2023', 'Fading'],
 ['The Adam Friedland Show', 'Running as a video talk show; interviews politicians', 'Rising'],
 ['Throwing Fits', 'Running; covers New York menswear', 'Holding'],
 ['Perfectly Imperfect', 'Newsletter, app and events', 'Rising'],
 ['Hell Gate', 'Worker-owned news, expanding culture coverage', 'Rising'],
 ['The Lot Radio', 'On air 24 hours; new site in 2026', 'Holding'],
 ['Montez Press Radio', 'On air on Canal Street', 'Fading'],
 ['The Drunken Canal', 'Ended 2022; successor online', 'Closed']],
 'Signals combine the pageview trend from part 1 with the reporting cited in this part; they are judgments.')
