# Demonstration for article 5.10: venues and scene statistics from the whole Bklyn Sounds archive
# (Bklyner, June-September 2021; Dada Strain on Substack, January 2021-December 2026).
# Reads the gitignored cache filled by scripts/demo70_fetch.py; writes scripts/demo70_out.json (aggregates only, no newsletter text).
# Runs in a few seconds.
import re, json, os, collections, datetime, statistics
from urllib.parse import urlparse
from demo70_corpus import posts
HERE = os.path.dirname(os.path.abspath(__file__))
P = posts()

# ---------- venue names ----------
DROP = {'secret location', 'various locations', 'various venues', 'rsvp for location', 'private loft', 'secret bklyn location',
        'rsvp', 'tba', 'location tba', 'secret brooklyn location', 'secret loft', 'undisclosed location', 'address on rsvp'}
ALIAS = {
 'light & sound design studio': 'Light & Sound Design Studios', 'light & sound design studios': 'Light & Sound Design Studios',
 'light & sound design': 'Light & Sound Design Studios', 'light and sound design': 'Light & Sound Design Studios',
 'babys all right': "Baby's All Right", 'babys allright': "Baby's All Right",
 'h0lo': 'H0L0', 'holo': 'H0L0', 'bar lunatico': 'Bar LunÀtico', 'barbes': 'Barbès', 'theatre for a new audience at polonsky shakespeare center': 'Theatre for a New Audience', 'jolene soundroom': 'Jolene Sound Room', 'superior ingredients rooftop': 'Superior Ingredients', 'whitney museum of american art': 'Whitney Museum', 'little island amphitheatre': 'Little Island', 'the neilma sidney theatre at performance space': 'Performance Space New York', 'the keith haring theater at performance space': 'Performance Space New York', 'bric stoop': 'BRIC', 'zinc bar': 'Zinc Bar', 'the kitchen': 'The Kitchen',
 'nightclub 101': 'Nightclub 101', 'night club 101': 'Nightclub 101',
 'david rubinstein atrium': 'David Rubenstein Atrium', 'david rubenstein atrium': 'David Rubenstein Atrium', 'rubinstein atrium': 'David Rubenstein Atrium', 'rubenstein atrium': 'David Rubenstein Atrium',
 'ibeam': 'iBeam', 'sistas place': "Sista's Place", 'ki smith gallery': 'Ki Smith Gallery', 'ki-smith gallery': 'Ki Smith Gallery',
 'lowlands bar': 'Lowlands', 'lowlands': 'Lowlands', 'public records': 'Public Records', 'elsewhere rooftop': 'Elsewhere',
 'elsewhere zone one': 'Elsewhere', 'elsewhere hall': 'Elsewhere', 'musicland': 'Musicland', 'moma ps1': 'MoMA PS1', 'ps1': 'MoMA PS1',
 'sultan room': 'The Sultan Room', 'the sultan room': 'The Sultan Room', 'stone': 'The Stone', 'the stone': 'The Stone',
 'pianos': 'Pianos', 'joes pub': "Joe's Pub", 'dizzys': "Dizzy's Club", 'dizzys club': "Dizzy's Club", 'stlydias': "St. Lydia's", 'st lydias': "St. Lydia's",
 'issue project room': 'ISSUE Project Room', 'cmon everybody': "C'mon Everybody", 'owl': 'The Owl', 'the owl': 'The Owl', 'the owl music parlor': 'The Owl',
 'owl music parlor': 'The Owl', 'jupiter disco': 'Jupiter Disco', 'bossa nova civic club': 'Bossa Nova Civic Club', 'tv eye': 'TV Eye',
 'closeup': 'CloseUp', 'close up': 'CloseUp', 'blank forms': 'Blank Forms', 'blue note': 'Blue Note', 'the blue note': 'Blue Note',
 'jazz gallery': 'The Jazz Gallery', 'the jazz gallery': 'The Jazz Gallery', 'knockdown center': 'Knockdown Center', 'knockdown': 'Knockdown Center',
 'le poisson rouge': 'Le Poisson Rouge', 'lpr': 'Le Poisson Rouge', 'nublu': 'Nublu', 'nublu 151': 'Nublu', 'nublu classic': 'Nublu Classic',
 'cafe erzulie': 'Café Erzulie', 'café erzulie': 'Café Erzulie', 'roulette': 'Roulette', 'national sawdust': 'National Sawdust',
 'brooklyn bowl': 'Brooklyn Bowl', 'good room': 'Good Room', 'union pool': 'Union Pool', 'nowadays': 'Nowadays', 'sisters': 'Sisters',
 'mama tried': 'Mama Tried', 'signal': 'Signal', 'friends & lovers': 'Friends & Lovers', 'friends and lovers': 'Friends & Lovers',
 'earthly delights': 'Earthly Delights', 'trans-pecos': 'Trans-Pecos', 'transpecos': 'Trans-Pecos', 'property is theft': 'Property Is Theft',
 'black flamingo': 'Black Flamingo', 'gabriela': 'Gabriela', 'lena horne bandshell': 'Lena Horne Bandshell', 'village vanguard': 'Village Vanguard',
 'the village vanguard': 'Village Vanguard', 'xanadu': 'Xanadu', 'paragon': 'Paragon', 'artists space': 'Artists Space', 'cassette': 'Cassette',
 'sony hall': 'Sony Hall', 'cosmic arts': 'Cosmic Arts', 'sleepwalk': 'Sleepwalk', 'mood ring': 'Mood Ring', 'basement': 'Basement',
 'radio city music hall': 'Radio City Music Hall', 'house of yes': 'House of Yes', 'judson church': 'Judson Church', 'judson memorial church': 'Judson Church',
 'music hall of williamsburg': 'Music Hall of Williamsburg', 'drom': 'Drom', 'performance space': 'Performance Space New York',
 'performance space new york': 'Performance Space New York', 'giorno poetry systems': 'Giorno Poetry Systems', 'herbert von king park': 'Herbert Von King Park',
 'bryant park': 'Bryant Park', 'dada bar': 'Dada Bar', 'green room': 'Green Room', 'francis kite club': 'Francis Kite Club', 'city winery': 'City Winery',
 'bar bayeux': 'Bar Bayeux', 'industry city': 'Industry City', 'intercom': 'Intercom', 'dead letter no9': 'Dead Letter No. 9', 'dead letter no 9': 'Dead Letter No. 9',
 'summerstage': 'SummerStage', 'market hotel': 'Market Hotel', 'nyu bobst library': 'NYU Bobst Library', 'whitney museum': 'Whitney Museum',
 'the whitney': 'Whitney Museum', 'brooklyn paramount': 'Brooklyn Paramount', 'lohi rooftop': 'LoHi Rooftop', 'refuge': 'Refuge',
 'zürcher gallery': 'Zürcher Gallery', 'zurcher gallery': 'Zürcher Gallery', 'littlefield': 'Littlefield', 'silo': 'Silo', 'locust grove': 'Locust Grove',
 'ore bar': 'Ore Bar', 'vale of cashmere': 'Vale of Cashmere', 'ergot records': 'Ergot Records', 'stone circle theatre': 'Stone Circle Theatre',
 'barzakh cafe': 'Barzakh Café', 'brooklyn music school': 'Brooklyn Music School', 'lincoln center': 'Lincoln Center', 'superior ingredients': 'Superior Ingredients',
 'under the k bridge park': 'Under the K Bridge Park', 'bam cinema': 'BAM', 'bam': 'BAM', 'bam howard gilman opera house': 'BAM', 'bam harvey theater': 'BAM',
 'shapeshifter lab': 'ShapeShifter Lab', 'webster hall': 'Webster Hall', 'warsaw': 'Warsaw', 'terraza 7': 'Terraza 7', 'amant': 'Amant',
 'bric ballroom': 'BRIC', 'bric': 'BRIC', 'bric house': 'BRIC', 'mark morris dance center': 'Mark Morris Dance Center', 'jolene sound room': 'Jolene Sound Room',
 'rumsey playfield': 'SummerStage', 'celebrate brooklyn': 'Lena Horne Bandshell', 'prospect park bandshell': 'Lena Horne Bandshell',
 'pioneer works': 'Pioneer Works', '360 record shop': '360 Record Shop', 'bowery ballroom': 'Bowery Ballroom', 'elsewhere': 'Elsewhere',
}

import unicodedata
def _fold(x): return ''.join(c for c in unicodedata.normalize('NFKD', x) if not unicodedata.combining(c))
def key(s):
    s = s.strip().strip('“”"\'‘’.:;').strip()
    s = re.sub(r'\s+\d+[-\d]*\s+.*$', '', s)          # trailing street address
    s = s.replace('’', "'").replace('‘', "'")
    k = _fold(s).lower().replace("'", '').replace('.', '').strip()
    k = re.sub(r'\s+', ' ', k)
    return s, k

MORE = {'bar lunatic': 'Bar LunÀtico', 'close-up': 'CloseUp', 'friends n lovers': 'Friends & Lovers', 'trans pecos': 'Trans-Pecos',
 'david rubinstein atrium at lincoln center': 'David Rubenstein Atrium', 'david rubinestein atrium': 'David Rubenstein Atrium', 'xanadu roller arts': 'Xanadu',
 'cassette nyc': 'Cassette', 'summer stage': 'SummerStage', 'central park summerstage': 'SummerStage', 'herbert von king': 'Herbert Von King Park',
 'music hall': 'Music Hall of Williamsburg', 'music hall of wburg': 'Music Hall of Williamsburg', 'giorno poetry society': 'Giorno Poetry Systems',
 'superior ingrediants': 'Superior Ingredients', 'intercomm': 'Intercom', 'inter-comm': 'Intercom', 'lo-hi': 'LoHi Rooftop', 'lo hi': 'LoHi Rooftop', 'lohi': 'LoHi Rooftop',
 'the dance floor': 'Dance Floor', 'apollo theatre': 'Apollo Theater', 'stone circle theater': 'Stone Circle Theatre', 'under the k bridge': 'Under the K Bridge Park',
 'guggenheim': 'Guggenheim Museum', 'the pocket': 'The Pocket Jazz Club', 'outpost artists resource': 'Outpost Artists Resources', 'greenwich music school': 'Greenwich House Music School',
 'the metropolitan museum of art': 'Metropolitan Museum of Art', 'the kitchen at westbeth': 'The Kitchen', 'soup & sounds': 'Soup & Sound', 'honeys': "Honey's",
 'roulette intermedium': 'Roulette', 'le poisson rouge manhattan': 'Le Poisson Rouge', 'elsewhere-zone one': 'Elsewhere', 'sultan room': 'The Sultan Room',
 'the sultan room': 'The Sultan Room', 'industry city courtyard': 'Industry City'}
def canon(raw):
    raw = re.split(r'\s[-–—]\s', raw.strip())[0]
    m = re.match(r'(.*?)\.\s+(.+)$', raw)
    if m and hood_of(m.group(2)): raw = m.group(1)
    raw = re.sub(r",?\s+(manhattan|w'burg|w’burg)$", '', raw, flags=re.I)
    s, k = key(raw)
    k = re.sub(r'\s*(rooftop|garden|courtyard|-?zone one|upstairs|nursery|backyard)$', '', k) if not k.startswith('lohi') else k
    if k in MORE: return MORE[k]
    if len(k) > 60: return None
    if not k or k in DROP or len(k) < 2 or re.search(r'secret|gmail|dm for|for location|^rsvp|^washington$|^tba$|undisclosed', k): return None
    if re.match(r'light (and|&) sound|l ?& ?sd\b|lsd loft', k): return 'Light & Sound Design Studios'
    if k.startswith('public record'): return 'Public Records'
    if k.startswith('nowadays'): return 'Nowadays'
    if k.startswith('bossa'): return 'Bossa Nova Civic Club'
    if k in ('h010', 'h0l0', 'holo', 'h0lo'): return 'H0L0'
    if 'loft' in k and re.search(r'private|diy|location|revealed', k): return None
    if k in ALIAS: return ALIAS[k]
    if k.startswith('the ') and k[4:] in ALIAS: return ALIAS[k[4:]]
    return s

# ---------- neighborhoods: newsletter label -> (canonical neighborhood, borough) ----------
HOOD = {
 'ridgewood': ('Ridgewood', 'Queens'), 'bushwick': ('Bushwick', 'Brooklyn'), 'gowanus': ('Gowanus', 'Brooklyn'), 'greenpoint': ('Greenpoint', 'Brooklyn'),
 "w'burg": ('Williamsburg', 'Brooklyn'), 'williamsburg': ('Williamsburg', 'Brooklyn'), "east w'burg": ('East Williamsburg', 'Brooklyn'),
 'east williamsburg': ('East Williamsburg', 'Brooklyn'), "south w'burg": ('South Williamsburg', 'Brooklyn'), 'south williamsburg': ('South Williamsburg', 'Brooklyn'),
 'downtown bklyn': ('Downtown Brooklyn', 'Brooklyn'), 'downtown brooklyn': ('Downtown Brooklyn', 'Brooklyn'), 'bed-stuy': ('Bed-Stuy', 'Brooklyn'),
 'red hook': ('Red Hook', 'Brooklyn'), 'crown heights': ('Crown Heights', 'Brooklyn'), 'park slope': ('Park Slope', 'Brooklyn'), 'maspeth': ('Maspeth', 'Queens'),
 'prospect-lefferts': ('Prospect Lefferts Gardens', 'Brooklyn'), 'clinton hill': ('Clinton Hill', 'Brooklyn'), 'sunset park': ('Sunset Park', 'Brooklyn'),
 'broadway & myrtle': ('Bushwick', 'Brooklyn'), 'myrtle & broadway': ('Bushwick', 'Brooklyn'), 'prospect park': ('Prospect Park', 'Brooklyn'),
 'long island city': ('Long Island City', 'Queens'), 'harlem': ('Harlem', 'Manhattan'), 'loisaida': ('East Village', 'Manhattan'),
 'east village': ('East Village', 'Manhattan'), 'prospect heights': ('Prospect Heights', 'Brooklyn'), 'fort greene': ('Fort Greene', 'Brooklyn'),
 'brooklyn heights': ('Brooklyn Heights', 'Brooklyn'), 'greenwich village': ('Greenwich Village', 'Manhattan'), 'the village': ('Greenwich Village', 'Manhattan'),
 'chelsea': ('Chelsea', 'Manhattan'), 'lower east side': ('Lower East Side', 'Manhattan'), 'dumbo': ('DUMBO', 'Brooklyn'), 'coney island': ('Coney Island', 'Brooklyn'),
 'flatbush': ('Flatbush', 'Brooklyn'), 'upper east side': ('Upper East Side', 'Manhattan'), 'midtown': ('Midtown', 'Manhattan'),
 'uptown': (None, 'Manhattan'), 'lincoln center': ('Upper West Side', 'Manhattan'), 'new school': ('Greenwich Village', 'Manhattan'),
 'central park': ('Central Park', 'Manhattan'), 'navy yard': ('Navy Yard', 'Brooklyn'), 'the bronx': ('South Bronx', 'Bronx'), 'bronx': ('South Bronx', 'Bronx'),
 'grand army plaza': ('Prospect Park', 'Brooklyn'), 'eastern parkway': ('Crown Heights', 'Brooklyn'), 'forest park': ('Forest Park', 'Queens'),
 'flushing-meadows park': ('Flushing Meadows', 'Queens'), 'little island': ('Chelsea', 'Manhattan'), 'astoria': ('Astoria', 'Queens'),
 'jackson heights': ('Jackson Heights', 'Queens'), 'kensington': ('Kensington', 'Brooklyn'), 'ditmas park': ('Ditmas Park', 'Brooklyn'),
 'windsor terrace': ('Windsor Terrace', 'Brooklyn'), 'boerum hill': ('Boerum Hill', 'Brooklyn'), 'carroll gardens': ('Carroll Gardens', 'Brooklyn'),
 'cobble hill': ('Cobble Hill', 'Brooklyn'), 'bay ridge': ('Bay Ridge', 'Brooklyn'), 'east flatbush': ('East Flatbush', 'Brooklyn'), 'tribeca': ('Tribeca', 'Manhattan'),
 'soho': ('SoHo', 'Manhattan'), 'west village': ('West Village', 'Manhattan'), 'chinatown': ('Chinatown', 'Manhattan'), 'washington heights': ('Washington Heights', 'Manhattan'),
 'inwood': ('Inwood', 'Manhattan'), 'mott haven': ('South Bronx', 'Bronx'), 'staten island': ('Staten Island', 'Staten Island'), 'bed stuy': ('Bed-Stuy', 'Brooklyn'),
 'bedford-stuyvesant': ('Bed-Stuy', 'Brooklyn'), 'flatbush ave': ('Flatbush', 'Brooklyn'), 'brownsville': ('Brownsville', 'Brooklyn'), 'east new york': ('East New York', 'Brooklyn'),
 'canarsie': ('Canarsie', 'Brooklyn'), 'woodside': ('Woodside', 'Queens'), 'sunnyside': ('Sunnyside', 'Queens'), 'flushing': ('Flushing', 'Queens'),
 'jamaica': ('Jamaica', 'Queens'), 'rockaway': ('Rockaways', 'Queens'), 'rockaways': ('Rockaways', 'Queens'), 'glendale': ('Glendale', 'Queens'),
 'cypress hills': ('Cypress Hills', 'Brooklyn'), 'midtown east': ('Midtown', 'Manhattan'), 'hells kitchen': ("Hell's Kitchen", 'Manhattan'),
 'upper west side': ('Upper West Side', 'Manhattan'), 'morningside heights': ('Morningside Heights', 'Manhattan'), 'noho': ('Greenwich Village', 'Manhattan'),
 'nolita': ('SoHo', 'Manhattan'), 'meatpacking': ('West Village', 'Manhattan'), 'financial district': ('Financial District', 'Manhattan'),
 'governors island': ('Governors Island', 'Manhattan'), 'manhattan': (None, 'Manhattan'), 'queens': (None, 'Queens'), 'bklyn': (None, 'Brooklyn'), 'brooklyn': (None, 'Brooklyn'),
}
# Neighborhoods for venues the newsletter labels only "Manhattan" (or not at all), assigned by bitfilter from the venues' published addresses.
VENUE_HOOD = {
 'Le Poisson Rouge': ('Greenwich Village', 'Manhattan'), 'The Stone': ('Greenwich Village', 'Manhattan'), 'Nublu': ('East Village', 'Manhattan'),
 'Nublu Classic': ('East Village', 'Manhattan'), 'Blue Note': ('Greenwich Village', 'Manhattan'), 'The Jazz Gallery': ('Flatiron', 'Manhattan'),
 "Joe's Pub": ('Greenwich Village', 'Manhattan'), 'Bowery Ballroom': ('Lower East Side', 'Manhattan'), 'Village Vanguard': ('West Village', 'Manhattan'),
 'Judson Church': ('Greenwich Village', 'Manhattan'), 'Drom': ('East Village', 'Manhattan'), 'Pianos': ('Lower East Side', 'Manhattan'),
 'Artists Space': ('Tribeca', 'Manhattan'), 'Sony Hall': ('Midtown', 'Manhattan'), 'Radio City Music Hall': ('Midtown', 'Manhattan'),
 'Performance Space New York': ('East Village', 'Manhattan'), 'Giorno Poetry Systems': ('Lower East Side', 'Manhattan'), "Dizzy's Club": ('Upper West Side', 'Manhattan'),
 'City Winery': ('Chelsea', 'Manhattan'), 'Webster Hall': ('East Village', 'Manhattan'), 'Zürcher Gallery': ('Greenwich Village', 'Manhattan'),
 'Bryant Park': ('Midtown', 'Manhattan'), 'David Rubenstein Atrium': ('Upper West Side', 'Manhattan'), 'NYU Bobst Library': ('Greenwich Village', 'Manhattan'),
 'Whitney Museum': ('West Village', 'Manhattan'), 'Ki Smith Gallery': ('East Village', 'Manhattan'), 'Lincoln Center': ('Upper West Side', 'Manhattan'),
 'SummerStage': ('Central Park', 'Manhattan'), 'Washington Square Park': ('Greenwich Village', 'Manhattan'), 'MoMA PS1': ('Long Island City', 'Queens'),
 'Lena Horne Bandshell': ('Prospect Park', 'Brooklyn'), 'BAM': ('Fort Greene', 'Brooklyn'), 'BRIC': ('Fort Greene', 'Brooklyn'),
 'Roulette': ('Downtown Brooklyn', 'Brooklyn'), 'Public Records': ('Gowanus', 'Brooklyn'), "Sista's Place": ('Bed-Stuy', 'Brooklyn'),
 'Café Erzulie': ('Bushwick', 'Brooklyn'), 'Superior Ingredients': ('Williamsburg', 'Brooklyn'), 'Brooklyn Paramount': ('Downtown Brooklyn', 'Brooklyn'),
 'CloseUp': ('Lower East Side', 'Manhattan'), 'Dead Letter No. 9': ('Bushwick', 'Brooklyn'),
}

def hood_of(label):
    if not label: return None
    l = label.strip().strip('“”"\'').lower().replace('’', "'")
    l = re.sub(r'^\d+[^,]*,\s*', '', l)              # "486 Halsey St., Bed-Stuy" -> "bed-stuy"
    l = re.sub(r'^.*?\d+\s+[\w. ]+?(st|ave|avenue|street|pl|place|blvd|rd)\.?\s+', '', l)
    l = l.split(',')[-1].strip()
    l = re.sub(r'\s+\$.*$', '', l).strip()
    if l in HOOD: return HOOD[l]
    for k in sorted(HOOD, key=len, reverse=True):
        if re.search(r'\b' + re.escape(k) + r'\b', l): return HOOD[k]
    if re.search(r',\s*ny$|\bny$', l) or 'kingston' in l or 'catskill' in l or 'coxsackie' in l or 'oak hill' in l: return ('Upstate', 'Upstate NY')
    return None

# ---------- listings ----------
DAYS = 'Mon|Tue|Tues|Wed|Thu|Thur|Thurs|Fri|Sat|Sun'
PAREN = re.compile(r'[\(\[]([^()\[\]]{0,200}?)@\s*([^()\[\]]{1,200}?)[\)\]]')   # (Fri 12/27, 8p @ Venue, Area - $15); late 2026 issues use [...]
OLD = re.compile(r'\(([^()]{0,160}?\b\d{1,2}(?::\d\d)?\s*(?:a|p)\.?m\.?\b[^()]{0,120}?)\)', re.I)   # Bklyner-era "(address, 9 pm, $10)"

def price_of(s):
    s = s.replace(',', '')
    if re.search(r'\bfree\b', s, re.I) and not re.search(r'\$\s*\d', s): return 0.0, 'free'
    nums = [float(x) for x in re.findall(r'\$\s*(\d+(?:\.\d+)?)', s)]
    if nums: return min(nums), 'paid'
    if re.search(r'donation|sliding|pay what', s, re.I): return None, 'donation'
    if re.search(r'tba|tbd', s, re.I): return None, 'tba'
    return None, None

def date_of(when, post_date):
    m = re.search(r'(\d{1,2})/(\d{1,2})', when)
    if not m: return None
    y = int(post_date[:4]); mo, d = int(m.group(1)), int(m.group(2))
    if mo < 1 or mo > 12 or d < 1 or d > 31: return None
    pm = int(post_date[5:7])
    if pm == 12 and mo == 1: y += 1
    if pm == 1 and mo == 12: y -= 1
    try: return datetime.date(y, mo, d).isoformat()
    except ValueError: return None

def hour_of(when):
    m = re.search(r'\b(\d{1,2})(?::(\d\d))?\s*(a|p)\b', when)
    if not m: return None
    h = int(m.group(1)) % 12 + (12 if m.group(3) == 'p' else 0)
    return h

GENRE = collections.OrderedDict([
 ('dance/DJ', r'\bDJ|\bdj\b|techno|house music|\bhouse\b|disco|dance-?floor|club night|all night|selector|\bparty\b|rave|jungle|drum.?n.?bass|amapiano|gqom|footwork|ballroom'),
 ('jazz/improv', r'jazz|improvis|free-?jazz|saxophon|trumpet|bassist|drummer|quartet|quintet|trio\b|big[- ]band|bop\b|\bAACM\b|avant-jazz'),
 ('experimental/electronic', r'experimental|noise|ambient|drone|electro-?acoustic|modular|synth|sound art|minimalis|tape loop|electronic'),
 ('classical/new music', r'classical|composer|string quartet|chamber|orchestra|new music|contemporary music|opera|premiere'),
 ('rock/punk/indie', r'\bpunk|rock\b|indie|post-punk|garage|guitar band|shoegaze|hardcore|no wave'),
 ('hip-hop/R&B/soul', r'hip-?hop|rapper|\brap\b|r&b|\bsoul\b|funk|neo-soul|gospel'),
 ('Caribbean/African/Latin', r'caribbean|calypso|soca|kompa|konpa|haitian|reggae|dancehall|dub\b|jamaica|trinidad|afro|african|ethio|highlife|afrobeat|cumbia|salsa|latin|brazil|bossa|samba|cuban|puerto ric|dominican|bomba|plena'),
 ('folk/roots/global', r'\bfolk|bluegrass|country|americana|klezmer|balkan|ukrain|polish|indian classical|raga|arabic|turkish|greek|celtic|traditional'),
 ('words/film/talk', r'book|reading|talk\b|conversation|panel|lecture|screening|film|documentary|poet|poetry'),
])

def tags(t):
    return [g for g, rx in GENRE.items() if re.search(rx, t, re.I)]

ARTIST_STOP = re.compile(r'@|^\(|^\$|recommend|^free$|^share|^subscribe|^note|^also|^and$|^new$|^\d', re.I)

listings, mention_counts, embeds, ticket_domains, artists = [], collections.Counter(), collections.Counter(), collections.Counter(), collections.Counter()
artists_by_year = collections.defaultdict(collections.Counter); artist_case = {}
paras_by_post = {}
for p in P:
    y = p['date'][:4]
    # embeds and ticket links
    for dom in re.findall(r'(?:src|href)="https?://(?:www\.|w\.|open\.|embed\.)?([a-z0-9.-]+)', p['html']):
        d = dom.lower()
        for name, pat in [('Bandcamp', 'bandcamp.com'), ('SoundCloud', 'soundcloud.com'), ('YouTube', 'youtube.com|youtu.be'), ('Spotify', 'spotify.com'),
                          ('Mixcloud', 'mixcloud.com'), ('NTS', 'nts.live'), ('Instagram', 'instagram.com')]:
            if re.search(pat, d): embeds[(y, name)] += 1
    paras = [x for x in re.split(r'</p>|<p[^>]*>', p['html']) if x.strip()]
    for para in paras:
        txt = re.sub(r'<[^>]+>', '', para)
        import html as _h; txt = _h.unescape(txt)
        found = list(PAREN.finditer(txt))
        old = [] if found or p['date'] > '2022-12-31' else list(OLD.finditer(txt))
        for mi, m in enumerate(found):
            when, rest = m.group(1), m.group(2)
            nxt = found[mi + 1].start() if mi + 1 < len(found) else len(txt)
            prv = found[mi - 1].end() if mi > 0 else 0
            after = txt[m.end():nxt]; before = txt[prv:m.start()]
            blurb = (before + ' ' + after) if len(after.split()) > 8 else before
            parts = re.split(r'\s+[-–—]\s*(?=\$|free|FREE|Free|tba|TBA|sliding|\d|donation|suggest|RSVP|rsvp)', rest, maxsplit=1)
            vh = parts[0]; pr = parts[1] if len(parts) > 1 else rest
            v, hood = (vh.split(',', 1) + [''])[:2] if ',' in vh else (vh, '')
            cv = canon(v)
            hd = hood_of(hood) or hood_of(v)
            if cv in VENUE_HOOD and (hd is None or hd[0] is None): hd = VENUE_HOOD[cv]
            price, ptype = price_of(pr)
            body = blurb
            links = re.findall(r'href="https?://(?:www\.)?([a-z0-9.-]+)', para)
            for d in links[-2:]:
                if any(t in d for t in ['dice.fm', 'eventbrite', 'ra.co', 'residentadvisor', 'tixr', 'ticketweb', 'ticketmaster', 'axs.com', 'seetickets', 'partiful', 'posh.vip', 'withfriends', 'venuepilot', 'tockify', 'showclix', 'universe.com', 'bandsintown', 'songkick', 'ticketleap', 'eventim', 'shotgun.live', 'fever']):
                    ticket_domains[(y, d)] += 1
            strongs = [re.sub(r'<[^>]+>', '', s).strip(' .,:;!') for s in re.findall(r'<strong>(.*?)</strong>', para, re.S)]
            names = [_h.unescape(s) for s in strongs if s and len(s) < 60 and not ARTIST_STOP.search(s) and s != cv]
            for n in names: artists[n.casefold()] += 1; artists_by_year[y][n.casefold()] += 1; artist_case.setdefault(n.casefold(), n)
            listings.append(dict(post=p['url'], post_date=p['date'], src=p['src'], date=date_of(when, p['date']), dow=(re.search(DAYS, when) or [None])[0],
                                 hour=hour_of(when), venue=cv, venue_raw=v.strip(), hood=hd[0] if hd else None, borough=hd[1] if hd else None,
                                 price=price, ptype=ptype, tags=tags(body), artists=names, words=len(body.split()),
                                 highest='Highest Recommendation' in body or 'Highest Recommendation' in txt[m.end():m.end() + 30]))
        for m in old:
            listings.append(dict(post=p['url'], post_date=p['date'], src=p['src'], date=None, dow=None, hour=None, venue=None, venue_raw=None,
                                 hood=None, borough=None, price=price_of(m.group(1))[0], ptype=price_of(m.group(1))[1],
                                 tags=tags(txt[:m.start()]), artists=[], words=len(txt[:m.start()].split()), highest=False, old=True,
                                 context=txt[max(0, m.start() - 600):m.start()]))

# Gazetteer: canonical venues with at least two listings; attribute old-format listings by the last venue named before the parenthesis.
vc = collections.Counter(l['venue'] for l in listings if l['venue'])
GAZ = [v for v, c in vc.items() if c >= 2]
def find_venue(ctx):
    best, pos = None, -1
    for v in GAZ:
        for m in re.finditer(r'(?<![\w])' + re.escape(v).replace("\\'", "['’]") + r'(?![\w])', ctx, re.I):
            if m.start() > pos: best, pos = v, m.start()
    return best
for l in listings:
    if l.get('old'):
        v = find_venue(l.pop('context')); l['venue'] = v
        if v:
            hs = [x['hood'] for x in listings if x['venue'] == v and x['hood']]
            bs = [x['borough'] for x in listings if x['venue'] == v and x['borough']]
            if hs: l['hood'] = collections.Counter(hs).most_common(1)[0][0]
            if bs: l['borough'] = collections.Counter(bs).most_common(1)[0][0]
            if v in VENUE_HOOD and not l['hood']: l['hood'], l['borough'] = VENUE_HOOD[v]

# Prose mentions of gazetteer venues anywhere in the archive (listings excluded by counting all and subtracting).
for p in P:
    for v in GAZ:
        n = len(re.findall(r'(?<![\w])' + re.escape(v).replace("\\'", "['’]") + r'(?![\w])', p['text'], re.I))
        if n: mention_counts[v] += n

# ---------- venue table ----------
venues = {}
for l in listings:
    v = l['venue']
    if not v: continue
    e = venues.setdefault(v, dict(name=v, n=0, first=None, last=None, hoods=collections.Counter(), boroughs=collections.Counter(), tags=collections.Counter(),
                                  prices=[], free=0, years=collections.Counter(), raw=collections.Counter(), highest=0))
    e['n'] += 1; e['raw'][l['venue_raw'] or ''] += 1
    d = l['date'] or l['post_date']
    if e['first'] is None or d < e['first']: e['first_post'] = l['post']
    if e['last'] is None or d > e['last']: e['last_post'] = l['post']
    e['first'] = min(e['first'] or d, d); e['last'] = max(e['last'] or d, d)
    if l['hood']: e['hoods'][l['hood']] += 1
    if l['borough']: e['boroughs'][l['borough']] += 1
    for t in l['tags']: e['tags'][t] += 1
    if l['price']: e['prices'].append(l['price'])
    if l['ptype'] == 'free': e['free'] += 1
    e['years'][d[:4]] += 1; e['highest'] += l['highest']
for v, e in venues.items():
    hd = e['hoods'].most_common(1)[0][0] if e['hoods'] else (VENUE_HOOD.get(v, (None, None))[0])
    bo = e['boroughs'].most_common(1)[0][0] if e['boroughs'] else (VENUE_HOOD.get(v, (None, None))[1])
    if v in VENUE_HOOD and (hd is None): hd, bo = VENUE_HOOD[v]
    e['hood'], e['borough'] = hd, bo
    e['median_price'] = statistics.median(e['prices']) if e['prices'] else None
    e['free_share'] = e['free'] / e['n']
    e['top_tags'] = [t for t, _ in e['tags'].most_common(3)]
    e['mentions'] = mention_counts.get(v, 0)


# Venue types for the most-listed venues, assigned by bitfilter from the newsletter's own descriptions and the venues' sites.
TYPE = {
 'club': ['Nowadays', 'Good Room', 'Bossa Nova Civic Club', 'Elsewhere', 'H0L0', 'Signal', 'Black Flamingo', 'Nightclub 101', 'Paragon', 'House of Yes', 'Basement', 'Gabriela', 'Xanadu', '99 Scott', 'Mood Ring', 'Earthly Delights', 'Friends & Lovers', 'Jupiter Disco'],
 'bar or restaurant with a stage': ['Public Records', 'Union Pool', 'Sisters', 'Bar LunÀtico', 'Barbès', 'TV Eye', 'Mama Tried', 'Lowlands', 'Café Erzulie', 'Property Is Theft', 'Cassette', 'Sleepwalk', 'Bar Bayeux', 'Trans-Pecos', 'The Owl', 'Pianos', 'Nublu', 'Nublu Classic', 'Dada Bar', 'CloseUp', 'Superior Ingredients', 'The Sultan Room'],
 'jazz club': ['Blue Note', 'Village Vanguard', "Dizzy's Club", 'Smalls', 'Birdland', 'Zinc Bar', 'The Jazz Gallery'],
 'nonprofit or institution': ['Roulette', 'The Stone', 'Pioneer Works', 'National Sawdust', 'iBeam', "Joe's Pub", 'Performance Space New York', 'Artists Space', 'MoMA PS1', 'ISSUE Project Room', 'Blank Forms', 'Judson Church', 'Giorno Poetry Systems', 'David Rubenstein Atrium', 'Lincoln Center', 'BAM', 'BRIC', 'Whitney Museum', "Sista's Place", 'Brooklyn Music School', 'The Kitchen', 'NYU Bobst Library'],
 'concert hall or large club': ['Knockdown Center', "Baby's All Right", 'Brooklyn Bowl', 'Le Poisson Rouge', 'Bowery Ballroom', 'Sony Hall', 'Music Hall of Williamsburg', 'Radio City Music Hall', 'Drom', 'City Winery', 'Market Hotel', 'Brooklyn Paramount', 'Webster Hall', 'Warsaw'],
 'record store': ['360 Record Shop', 'Cosmic Arts', 'Ergot Records'],
 'park or outdoor': ['Lena Horne Bandshell', 'SummerStage', 'Herbert Von King Park', 'Bryant Park', 'Vale of Cashmere', 'Washington Square Park', 'Under the K Bridge Park', 'Dance Floor'],
 'loft, gallery or roving party': ['Light & Sound Design Studios', 'Musicland', 'Ki Smith Gallery', 'Zürcher Gallery', 'Industry City', 'Refuge'],
}
VTYPE = {v: t for t, vs in TYPE.items() for v in vs}

# ---------- aggregates ----------
def yr(l): return l['post_date'][:4]
years = sorted({yr(l) for l in listings})
out = {}
out['corpus'] = dict(
  posts=len(P), bklyner=sum(p['src'] == 'bklyner' for p in P), substack=sum(p['src'] == 'substack' for p in P),
  substack_bs=sum(p['src'] == 'substack' and 'bklyn sounds' in p['title'].lower() for p in P),
  paywalled=sum(p['audience'] != 'everyone' for p in P), first=P[0]['date'], last=P[-1]['date'],
  first_bs=min(p['date'] for p in P if 'bklyn sounds' in p['title'].lower() or p['src'] == 'bklyner'),
  words_read=sum(p['words'] for p in P), words_full=sum(max(p['full_words'], p['words']) for p in P),
  bylines=collections.Counter(b for p in P for b in p.get('bylines', []) or []).most_common(5))
out['posts_by_year'] = {y: dict(posts=sum(p['date'][:4] == y for p in P), paid=sum(p['date'][:4] == y and p['audience'] != 'everyone' for p in P),
                                words=sum(p['words'] for p in P if p['date'][:4] == y),
                                bs=sum(p['date'][:4] == y and ('bklyn sounds' in p['title'].lower() or p['src'] == 'bklyner') for p in P))
                        for y in sorted({p['date'][:4] for p in P})}
out['listings'] = dict(total=len(listings), with_venue=sum(1 for l in listings if l['venue']), dated=sum(1 for l in listings if l['date']),
                       old_format=sum(1 for l in listings if l.get('old')))
out['venues_total'] = len(venues); out['venues_2plus'] = sum(1 for e in venues.values() if e['n'] >= 2); out['venues_5plus'] = sum(1 for e in venues.values() if e['n'] >= 5)
out['venues_1'] = sum(1 for e in venues.values() if e['n'] == 1)
# per-year: listings, unique venues, new venues (first appearance), venues not seen again, borough and hood shares, free share, median price
first_year = {v: e['first'][:4] for v, e in venues.items()}; last_year = {v: e['last'][:4] for v, e in venues.items()}
out['by_year'] = {}
for y in years:
    L = [l for l in listings if yr(l) == y]
    vs = {l['venue'] for l in L if l['venue']}
    pr = [l['price'] for l in L if l['price'] is not None]
    bc = collections.Counter(l['borough'] for l in L if l['borough']); hc = collections.Counter(l['hood'] for l in L if l['hood'])
    tc = collections.Counter(t for l in L for t in l['tags'])
    out['by_year'][y] = dict(listings=len(L), venues=len(vs), new=sum(1 for v in vs if first_year[v] == y), last=sum(1 for v in vs if last_year[v] == y),
                             free_share=sum(l['ptype'] == 'free' for l in L) / max(1, sum(l['ptype'] is not None for l in L)),
                             median_price=statistics.median([x for x in pr if x > 0]) if any(x > 0 for x in pr) else None,
                             paid_prices=sorted(x for x in pr if x > 0),
                             borough={b: c / max(1, sum(bc.values())) for b, c in bc.most_common()},
                             hoods=dict(hc.most_common(12)), tags={t: c / max(1, len(L)) for t, c in tc.most_common()},
                             top_venues=collections.Counter(l['venue'] for l in L if l['venue']).most_common(10),
                             hhi=sum((c / max(1, len([l for l in L if l['venue']]))) ** 2 for c in collections.Counter(l['venue'] for l in L if l['venue']).values()))
# concentration: share of listings in top 10 / top 25 venues
vn = sorted((e['n'] for e in venues.values()), reverse=True); tot = sum(vn)
out['concentration'] = dict(top10=sum(vn[:10]) / tot, top25=sum(vn[:25]) / tot, top50=sum(vn[:50]) / tot, gini=None, counts=vn)
n = len(vn); s = sorted(vn); out['concentration']['gini'] = (2 * sum((i + 1) * x for i, x in enumerate(s)) / (n * sum(s)) - (n + 1) / n)
# weekday and start hour
out['dow'] = collections.Counter((l['dow'] or '')[:3] for l in listings if l['dow'])
out['hour'] = collections.Counter(l['hour'] for l in listings if l['hour'] is not None)
out['tags_by_borough'] = {b: dict(collections.Counter(t for l in listings if l['borough'] == b for t in l['tags']).most_common()) for b in ['Brooklyn', 'Queens', 'Manhattan', 'Bronx']}
out['n_by_borough'] = dict(collections.Counter(l['borough'] for l in listings if l['borough']))
out['price_by_tag'] = {t: (statistics.median([l['price'] for l in listings if t in l['tags'] and l['price']]) if [l for l in listings if t in l['tags'] and l['price']] else None,
                          sum(1 for l in listings if t in l['tags'] and l['ptype'] == 'free') / max(1, sum(1 for l in listings if t in l['tags'] and l['ptype'])))
                       for t in GENRE}
out['embeds'] = {f'{y}|{n}': c for (y, n), c in sorted(embeds.items())}
out['tickets'] = {f'{y}|{d}': c for (y, d), c in sorted(ticket_domains.items())}
out['artists_top'] = [(artist_case[a], c) for a, c in artists.most_common(120)]
out['artists_by_year'] = {y: [(artist_case[a], c) for a, c in cnt.most_common(15)] for y, cnt in artists_by_year.items()}
out['artists_unique'] = len(artists); out['artists_once'] = sum(1 for c in artists.values() if c == 1)
out['highest'] = sum(l['highest'] for l in listings)
out['vocab'] = {w: {y: sum(len(re.findall(rx, p['text'], re.I)) for p in P if p['date'][:4] == y) for y in sorted({p['date'][:4] for p in P})}
                for w, rx in [('musicking', r'musick'), ('community', r'communit'), ('DIY', r'\bDIY\b'), ('gentrif', r'gentrif'), ('rent', r'\brent\b|rents\b'),
                              ('closing', r'\bclos(?:ed|ing|ure)\b|shutter'), ('Highest Recommendation', r'Highest Recommendation'), ('Bklyn', r'\bBklyn\b'),
                              ('free', r'\bFREE\b'), ('residency', r'residenc'), ('series', r'\bseries\b')]}
coh = {}
for v, e in venues.items():
    if e['n'] < 2: continue
    fy = e['first'][:4]; coh.setdefault(fy, []).append(set(e['years']))
out['cohorts'] = {fy: {y: sum(1 for ys in L if y in ys) / len(L) for y in ['2023', '2024', '2025', '2026']} | {'n': len(L)} for fy, L in sorted(coh.items())}
VT = sorted(venues.values(), key=lambda e: -e['n'])
out['venues'] = [dict(name=e['name'], n=e['n'], first=e['first'], last=e['last'], first_post=e.get('first_post'), last_post=e.get('last_post'), hood=e['hood'], borough=e['borough'], median_price=e['median_price'],
                      free_share=round(e['free_share'], 2), tags=e['top_tags'], mentions=e['mentions'], highest=e['highest'],
                      years=dict(sorted(e['years'].items())), raw=[r for r, _ in e['raw'].most_common(4)]) for e in VT]
tl = collections.Counter(); tv = collections.Counter(); tfree = collections.Counter(); tpr = collections.defaultdict(list)
for l in listings:
    t = VTYPE.get(l['venue'])
    if not t: continue
    tl[t] += 1; tfree[t] += l['ptype'] == 'free'
    if l['price']: tpr[t].append(l['price'])
for v in venues: 
    if v in VTYPE: tv[VTYPE[v]] += 1
out['types'] = {t: dict(listings=tl[t], venues=tv[t], free=tfree[t] / max(1, tl[t]), median=statistics.median(tpr[t]) if tpr[t] else None) for t in TYPE}
out['typed_share'] = sum(tl.values()) / max(1, sum(1 for l in listings if l['venue']))
for e in out['venues']: e['type'] = VTYPE.get(e['name'])
out['hood_counts'] = dict(collections.Counter(e['hood'] for e in VT if e['n'] >= 2 and e['hood']).most_common())
out['hood_listings'] = dict(collections.Counter(l['hood'] for l in listings if l['hood']).most_common())
out['unlocated'] = sum(1 for l in listings if l['venue'] and not l['hood'])
json.dump(out, open(f'{HERE}/demo70_out.json', 'w'), indent=1, default=str)
c = out['corpus']
print('posts', c['posts'], 'bklyner', c['bklyner'], 'substack', c['substack'], 'bs-titled', c['substack_bs'], 'paywalled', c['paywalled'], c['first'], c['last'])
print('listings', out['listings'], 'venues', out['venues_total'], '2+', out['venues_2plus'], '5+', out['venues_5plus'])
for y, d in out['by_year'].items(): print(y, d['listings'], d['venues'], 'new', d['new'], 'free %.2f' % d['free_share'], 'med$', d['median_price'], {k: round(v, 2) for k, v in d['borough'].items()})
print('conc', {k: (round(v, 3) if isinstance(v, float) else None) for k, v in out['concentration'].items() if k != 'counts'})
print('unlocated', out['unlocated'])
