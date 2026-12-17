# Article 2.04: internet and new media art, 2024 to November 2026.
import json, sys, os, importlib
sys.path.insert(0, os.path.dirname(__file__))
import helpers11 as h
importlib.reload(h)
from helpers11 import essay, image, table, lines, quote, shout, opener, sec, head
ROOT = '/Users/alek/apps/bitfilter-zine'
AD = json.load(open(f'{ROOT}/scripts/ar_data.json'))

def a(text, ref):
    if ref.startswith('http'): url = ref
    elif ref.startswith('10.'): url = f'https://doi.org/{ref}'
    else: url = f'https://arxiv.org/abs/{ref}'
    return f'<a href="{url}">{text}</a>'
n0 = lambda x: f'{x:,}'
pc = lambda x: f'{100 * x:.0f}%'
TAN = 'https://www.theartnewspaper.com'
AUG_INT = TAN + '/2025/03/05/christies-augmented-intelligence-sale'
OPEN_LETTER = 'https://openletter.earth/cancel-the-christies-ai-art-auction-f5135435'
LETTER_TAN = TAN + '/2025/02/10/christies-artificial-intelligence-auction-open-letter-protest'
AIDA = 'https://www.antiquesandthearts.com/ai-robot-generated-painting-brings-1-08m-for-sothebys'
BOTTO = 'https://botto.com/autonomous-ai-artist-botto-350k-sales-sothebys'
MESSI = TAN + '/2025/07/24/ai-portrait-footballer-lionel-messi-favorite-goal-raises-187-million-for-charity'
MESSI_HYP = 'https://hyperallergic.com/1029216/refik-anadol-soulless-ai-tribute-to-leo-messi/'
DATALAND_PR = 'https://www.related.com/press-releases/2024-09-24/refik-anadol-studio-presents-dataland-worlds-first-museum-ai-arts-opening'
DATALAND_AB = 'https://www.artbasel.com/stories/dataland-refik-anadol-efsun-erkilic-hans-ulrich-obrist-museum-ai-arts'
DATALAND_RCS = 'https://www.rightclicksave.com/article/the-artists-who-dream-with-data-refik-anadol-and-efsun-erk-l'
ECHOES = 'https://www.serpentinegalleries.org/whats-on/refik-anadol-echoes-of-the-earth-living-archive/'
AARON = 'https://www.whitney.org/exhibitions/harold-cohen-aaron'
ELECTRIC = 'https://www.tate.org.uk/whats-on/tate-modern/electric-dreams'
JDP = 'https://jeudepaume.org/en/evenement/the-world-through-ai/'
JDP_TAN = TAN + '/2025/04/07/jeu-de-paume-survey-artists-working-with-artificial-intelligence'
STILES = 'https://press.moma.org/wp-content/uploads/2025/08/PressRelease_SashaStiles_Final.pdf'
DROITCOUR = 'https://www.culturedmag.com/article/2025/10/01/art-ai-digital-guide-brian-droitcour/'
NGUYEN = 'https://brooklynrail.org/2026/02/artseen/sasha-stiles-a-living-poem/'
XHAIRY = 'https://whitney.org/exhibitions/xhairymutantx'
THECALL = 'https://www.serpentinegalleries.org/about/press/holly-herndon-and-mat-dryhurst-the-call/'
THECALL_EFLUX = 'https://www.e-flux.com/criticism/641034/holly-herndon-and-mat-dryhurst-s-the-call'
LEK = 'https://www.sadiecoles.com/artists/51-lawrence-lek/'
EMPIRES = 'https://knowingmachines.org/publications/calculating-empires'
SALV_NOISE = 'https://www.acmi.net.au/stories-and-ideas/the-age-of-noise/'
SALV_LAION = 'https://www.techpolicy.press/laion5b-stable-diffusion-and-the-original-sin-of-generative-ai/'

essay('A note before we start', 'A NOTE', [
 "Internet art was born on a web that seemed open, cheap and strange: personal sites, browsers as canvases, communities that made their own tools. The web of 2024–26 is different. Platforms consolidated and then fractured; machine-generated content became a large share of what is published; AI companies' crawlers read everything while sending few readers back; sites put up walls; and the archives that kept net art's memory struggled to keep up.",
 "Art responded on every front. Generative AI entered auction houses and museums, provoking open letters and new forms of criticism. The market for crypto art contracted and its infrastructure closed, even as museums collected it. Artists made datasets, governance and the training process itself their medium; theorists named the age of “mean images” and “slop”; and a small-web revival built personal sites again, behind new kinds of gates.",
 "This article surveys these trends from 2024 to November 2026, from auctions and exhibitions to theory, law, preservation and tools. We also ran two small experiments: a simulation of what happens to a style distribution when generative models learn from their own output, and a measurement of how fifty-three art-world websites treat machines."],
 "Sources checked against the original pages, papers (arXiv and Crossref) and court documents. Prices, attendance and user numbers from sellers, organizers and companies are reported as their claims. Current to November 12, 2026.")

# Part 1
opener(1, 'The situation', 'THE|SITUA|TION', 'Three internets at once.')
lines('Since 2024', [
 ('Feb 2024', 'Whitney shows Harold Cohen\'s AARON; Serpentine shows Refik Anadol\'s Living Archive.'),
 ('Oct 2024', 'Herndon and Dryhurst\'s The Call opens at the Serpentine. Sotheby\'s sells an Ai-Da painting for $1.08m.'),
 ('Feb 2025', 'An open letter asks Christie\'s to cancel its first AI-art sale; the sale makes $728,784.'),
 ('Mar 2025', 'The D.C. Circuit holds in Thaler that copyright requires a human author.'),
 ('Jul 2025', 'Glitch ends app hosting. Cloudflare introduces pay per crawl.'),
 ('Aug 2025', 'Christie\'s closes its digital art department.'),
 ('Dec 2025', 'Merriam-Webster names “slop” its word of the year. Rhizome announces the end of Conifer.'),
 ('Jun 2026', 'DATALAND, a museum of AI art, opens in Los Angeles.'),
 ('Aug 2026', 'The generative-art platform fxhash closes. EU labeling rules for synthetic media apply.')])
table('The board', ['Question', 'State in November 2026'], [
 ['AI art in the market', 'Single sales up to $1.87m; one dedicated auction, then retreat'],
 ['AI art in museums', 'Major surveys and commissions; sharp criticism'],
 ['Crypto art market', 'Down from $2.9bn in 2021; platforms closing'],
 ['Museum collecting of digital art', 'Rising: CryptoPunks at MoMA, purchases at the Pompidou'],
 ['Artists and AI training', 'Lawsuits unresolved in the US; lost in the UK'],
 ['The open web', 'More bots than people; more walls than before'],
 ['Net art\'s memory', 'Key tools retired; the main archive under strain'],
 ['Browser as medium', 'WebGPU in all major engines, with gaps']],
 'Sources in Parts 2 to 12.')
essay('Three internets', 'INTERNETS', [
 "Three internets coexist in the art of this period. The first is the platform internet of feeds and recommendation, where most images are now seen, and where generated content competes with human work for attention. Its art is about scale, data and the machinery of distribution.",
 "The second is the market internet of tokens, auctions and collectors, which boomed in 2021 and spent 2024–26 contracting and consolidating into institutions. Its art is generative code, on-chain works and, increasingly, AI-made pieces sold through traditional houses.",
 "The third is the small web: personal sites, indie tools, live-coding communities and archives, the internet of the original net artists, revived partly in reaction to the other two. Its art is about making, keeping and refusing. Much of what follows is the friction between these three."])

# Part 2
opener(2, 'AI goes to auction', 'AUCTION|AND MUSEUM', 'Prices, protests and surveys.')
essay('Sales', 'AUCTIONS', [
 "The auction houses tested AI art in 2024–25. Sotheby's sold " + a('Ai-Da\'s AI God: Portrait of Alan Turing', AIDA) + ", painted by a humanoid robot, for $1.08 million in November 2024, most of its digital day sale's $1,250,640. A month earlier Sotheby's had sold six works by " + a('Botto', BOTTO) + ", an AI “artist” steered by votes from a community of collectors, for $351,600.",
 "Christie's held the first major AI-art auction, " + a('Augmented Intelligence', AUG_INT) + ", online from February 20 to March 5, 2025. It made $728,784 with 28 of 34 lots sold; the top lot was a Refik Anadol at $277,200. Christie's reported that 37% of bidders were new to the house and 48% were Millennials or Gen Z.",
 "The highest price came later. " + a('A Goal in Life', MESSI) + ", Anadol's AI “data sculpture” of a Lionel Messi goal, raised $1.87 million for education charities in a Christie's online sale in July 2025. " + a('Hyperallergic', MESSI_HYP) + " framed it as exposing “the calculated hostility of artificial intelligence and the frigidity of the fine art world”."])
quote('The open letter', 'We ask that, if you have any respect for human artists, you cancel the auction.', 'Open letter to Christie\'s, February 2025; 6,566 signatures when checked in November 2026')
essay('The letter', 'PROTEST', [
 "Before Christie's sale opened, artists published an " + a('open letter', OPEN_LETTER) + " asking the house to cancel it. Its argument was about training data: “These models, and the companies behind them, exploit human artists,” it said, as quoted by " + a('The Art Newspaper', LETTER_TAN) + ".",
 "Christie's replied that “The works in this auction are using artificial intelligence to enhance their bodies of work.” The sale went ahead; the letter's signatures grew from 3,576 when first reported to 6,566 by November 2026.",
 "The exchange set the terms of the period's debate. One side sees AI as a new tool in artists' hands, as photography and video once were; the other sees systems built from artists' labor without consent. Both are true of different works, which is why the argument has moved from aesthetics to data, consent and law."])
table('AI art at auction', ['Sale', 'Result'], [
 ['Botto, Sotheby\'s, October 2024', '$351,600 (six lots)'], ['Ai-Da, AI God, Sotheby\'s, November 2024', '$1.08 million'],
 ['Christie\'s Augmented Intelligence, March 2025', '$728,784 (top lot $277,200)'], ['Anadol, A Goal in Life, Christie\'s, July 2025', '$1.87 million (for charity)']],
 'Prices including fees, as reported by the sellers and the art press.')
essay('Museums', 'SURVEYS', [
 "Museums took up the history and the present. The Whitney's " + a('Harold Cohen: AARON', AARON) + " (2024) showed Cohen's decades-old drawing program with plotters working in the gallery, set against today's image generators. Tate Modern's " + a('Electric Dreams', ELECTRIC) + " (2024–25) surveyed art and technology before the internet, from Vera Molnar to Rebecca Allen.",
 "Paris's Jeu de Paume staged " + a('The World Through AI', JDP) + " in 2025, organized around analytical and generative AI, with artists from Trevor Paglen and Hito Steyerl to Kate Crawford and Vladan Joler; " + a('The Art Newspaper', JDP_TAN) + " called it the first substantial institutional survey of its scope. MoMA commissioned Sasha Stiles's " + a('A LIVING POEM', STILES) + ", a poem written with her AI alter ego that “continuously rewrites itself every 60 minutes” in the museum's lobby.",
 "Criticism was sharp. Brian Droitcour " + a('wrote', DROITCOUR) + " that “MoMA has opted in so hard to A.I. that it's another way of opting out”, pointing instead to smaller, do-it-yourself practices; Terry Nguyen, in " + a('The Brooklyn Rail', NGUYEN) + ", concluded: “A LIVING POEM is not poetry, but rhetoric.”"])
essay('A museum of AI', 'DATALAND', [
 "Refik Anadol's studio built the period's largest bet. After a " + a('Serpentine exhibition', ECHOES) + " in 2024, his first major institutional solo show in the UK, built around a “Large Nature Model” trained on images from natural-history collections, the studio announced " + a('DATALAND', DATALAND_PR) + " as “the world's first Museum of AI Arts”, in Frank Gehry's Grand LA development.",
 "It opened on June 20, 2026, a year later than announced, with Machine Dreams: Rainforest. " + a('Art Basel', DATALAND_AB) + " reported organizer figures of five galleries, 150 supercomputers and four petabytes of data on site; " + a('Right Click Save', DATALAND_RCS) + " described timed entry of up to twenty people every ten minutes and quoted Anadol: “We are changing the artwork right now.”",
 "DATALAND is the spectacle model of AI art: immersive, data-heavy, institution-scale and expensive. Whether it draws a public that sustains it, and whether its claims about ethically sourced data hold up, are questions its first year will answer."])

# Part 3
opener(3, 'Data as medium', 'DATA AS|MEDIUM', 'Training sets, governance and simulation.')
essay('Holly and the choir', 'HERNDON', [
 "Holly Herndon and Mat Dryhurst have made training itself their subject. " + a('xhairymutantx', XHAIRY) + ", at the 2024 Whitney Biennial, is a text-to-image model trained on “Holly”: whatever you ask for, you get a version of her. It also uses the Whitney's website, a trusted source for future training sets, to seed her image into the models of others.",
 "Their Serpentine exhibition " + a('The Call', THECALL) + " (2024–25) trained “polyphonic AI models” on a songbook recorded by fifteen UK choirs, with the exhibition centered on “governance frameworks” and “new vocal datasets”. Reviewing it for " + a('e-flux', THECALL_EFLUX) + ", George Kafka quoted the artists calling the choir “one of our oldest coordination technologies.”",
 "Their position is the counterpoint to the Christie's letter: not refusal, but artists building their own datasets with consent and their own rules for using them. It turns the economics of AI, who contributes data and who controls models, into the work of art."])
essay('Maps and noise', 'CRITIQUE', [
 "Kate Crawford and Vladan Joler's " + a('Calculating Empires', EMPIRES) + ", two maps each more than 12 meters long tracing technology and power since 1500, opened in Milan in late 2023 and won a Silver Lion at the 2025 Venice Architecture Biennale. It treats AI as the latest layer of a long history of communication, computation, control and classification.",
 "Eryk Salvaggio's writing has become the field's running commentary. In " + a('“The Age of Noise”', SALV_NOISE) + " (2024) he argues that “Nothing in the training data holds any more meaning than anything else.” His " + a('essay on LAION-5B', SALV_LAION) + ", the dataset behind early Stable Diffusion, concludes: “Artificial Intelligence systems start with data, and policy should too.”",
 "Both treat the dataset, not the generated image, as the object to look at. That shift, from output to input, is the main critical move of the period."])
essay('Simulations', 'GAME ENGINES', [
 "Game engines have become an art medium of their own. " + a('Lawrence Lek', LEK) + ", whose films and games imagine AI characters, won the 2024 Frieze London Artist Award and showed NOX at the Hammer Museum, The Bass in Miami and ArtScience Museum in Singapore in 2025–26. Ayoung Kim, who works with game engines and LiDAR, won the LG Guggenheim Award in 2025 and entered MoMA's collection.",
 "The 2026 Whitney Biennial included a video-game installation by Leo Castañeda and projected code by Sung Tieu, and the Whitney's artport continues to commission works made for the browser.",
 "Simulation art shares a premise with AI art, that the artist builds a system and the work is what it does, but its tools are the ones the games industry made, and its subject is often the world those systems will produce."])

exec(open(f'{ROOT}/scripts/gen28b.py').read())
exec(open(f'{ROOT}/scripts/gen28_test.py').read())
exec(open(f'{ROOT}/scripts/gen28_end.py').read())
