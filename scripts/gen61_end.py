# Part 10 (assessment), glossary, reading list and colophon of article 5.01, run from gen61.py via exec().
opener(10 if OA else 9, 'Assessment', 'STATE', 'What is settled, what is argued, what is open.')
table('Settled and open', ['Question', 'State', 'Main sources'], [
 ['Can steganography be secure against a warden with a good model?', 'Settled yes, if both sides share the model', a('Hopper et al.', HOPPER) + ', ' + a('de Witt et al.', MEC)],
 ['Can AI text be watermarked robustly?', 'Settled no against determined paraphrase; useful cooperatively', a('Zhang et al.', SAND) + ', ' + a('SynthID', SYNTHID)],
 ['Do perturbations protect published images?', 'Largely settled no against future models', a('Radiya-Dixit et al.', RADIYA) + ', ' + a('Hönig et al.', HONIG)],
 ['How few poisoned documents suffice?', 'About 250 for simple backdoors, across sizes; broader effects open', a('Souly et al.', SOULY)],
 ['Is robots.txt obeyed?', 'Partly; least by AI search crawlers in one study', a('Kim et al.', KIMROBOTS) + ', ' + a('Longpre et al.', CONSENT)],
 ['Do tarpits stop crawlers?', 'They tax naive ones and detect rule-breakers', a('Cloudflare', LABYRINTH) + ', our model'],
 ['Can site content steer agents?', 'Yes today; defenses by design are closing it', a('Zhang et al.', POPUPS) + ', ' + a('CaMeL', CAMEL)],
 ['Can authors prove their text was trained on?', 'Sometimes, with long repeated traps or dataset inference', a('Meeus et al.', TRAPS) + ', ' + a('Maini et al.', LLMDI)],
 ['Do agents collude steganographically?', 'Capability emerging; not observed in deployment', a('Motwani et al.', COLLUSION)],
 ['Will bot authentication replace evasion games?', 'Open; standards drafted in 2025', a('Web Bot Auth', WEBBOTAUTH) + ', ' + a('AIPREF', AIPREF)]])
essay('Assessment', 'ASSESSMENT', [
 "The romantic version of resistance to AI, in which clever individuals defeat the models with invisible noise, painted faces and poisoned pixels, does not survive the evidence. Tools that exploit a model's current blind spots protect against that model and seldom against its successors, because the defender publishes once and the trainer adapts afterward. This is not a reason for despair but a reason to choose tactics by durability.",
 "What holds up is a smaller and more interesting set. Cryptographic steganography, now perfectly secure with shared models, gives people channels that cannot be distinguished from ordinary text. Differential privacy gives provable noise. Traps and dataset inference turn the trainer's memory into evidence. Site owners control their own servers and can tax, identify and charge the machines that visit, though every gate also falls on archives, assistive technology and people with slow devices. Agents are, for now, steerable by the environments they browse, which makes them detectable, and that window is closing as their designers separate instructions from data.",
 "Above all, the decisive moves of the last five years were collective: contracts, regulations, fines and the slow standardization of consent. The artists understood this first. Their work never promised invisibility; it made the machinery of reading visible, and that visibility is what the law and the bargaining table have used. Obfuscation, in Brunton and Nissenbaum's phrase, is a weapon for those without better ones. The task now is to build the better ones."])
shout('Closing', 'OPACITY|AS A RIGHT')
lines('Glossary', [
 ('Obfuscation', 'Adding ambiguous or misleading information to interfere with surveillance and data collection.'),
 ('Steganography', 'Hiding the existence of a message inside an innocent-looking cover.'),
 ('Steganalysis', 'Detecting that a cover carries a hidden message.'),
 ('Covertext', 'The innocent message or medium in which a secret is hidden.'),
 ('Minimum-entropy coupling', 'A joint distribution of message and covertext that gives perfectly secure steganography with maximal throughput.'),
 ('Watermark', 'A hidden signal placed in generated output so that its source can be identified.'),
 ('Unlearnable example', 'Training data altered so that models learn little from it.'),
 ('Cloak', 'A perturbation on one\'s own photos meant to mislead face recognition trained on them.'),
 ('Data poisoning', 'Altering training data to change what a model learns.'),
 ('Adversarial example', 'An input changed slightly so that a model errs.'),
 ('Tarpit', 'An endless, slow-loading set of generated pages that wastes an unwanted crawler\'s effort.'),
 ('Honeypot', 'A decoy that only an unwanted visitor would interact with, used to detect it.'),
 ('Proof of work', 'A computational puzzle a client must solve before being served.'),
 ('Prompt injection', 'Instructions placed in content an AI system reads, which it may follow.'),
 ('Canary, copyright trap', 'A unique planted sequence whose later recall proves training on the data.'),
 ('Exposure', 'How much more likely a model finds a planted canary than random alternatives, in bits.'),
 ('Dataset inference', 'Testing statistically whether a model was trained on a whole collection of documents.')])
lines('Reading list', [
 ('Theory', a('Obfuscation', OBFUSC) + '. ' + a('Vernacular resistance', VERNAC) + '. ' + a('Weapons of the Weak', SCOTT) + '. ' + a('Poetics of Relation', GLISSANT)),
 ('Steganography', a('Simmons', SIMMONS) + '. ' + a('Cachin', CACHIN) + '. ' + a('Hopper, Langford and von Ahn', HOPPER) + '. ' + a('Meteor', METEOR) + '. ' + a('Minimum-entropy coupling', MEC) + '. ' + a('Secret collusion', COLLUSION)),
 ('Watermarks', a('Kirchenbauer et al.', KIRCH) + '. ' + a('SynthID-Text', SYNTHID) + '. ' + a('Watermarks in the Sand', SAND) + '. ' + a('WAVES', WAVES)),
 ('Anti-learnability', a('Unlearnable examples', UNLEARN) + '. ' + a('Fawkes', FAWKES) + '. ' + a('Radiya-Dixit et al.', RADIYA) + '. ' + a('Glaze', GLAZE) + '. ' + a('Hönig et al.', HONIG) + '. ' + a('Souly et al.', SOULY)),
 ('Surveillance', a('Thys et al.', THYS) + '. ' + a('Adversarial T-shirt', TSHIRT) + '. ' + a('Wearable jamming', JAMMING) + '. ' + a('Geo-indistinguishability', GEOIND) + '. ' + a('AI Act Article 5', AIACT5)),
 ('The agentic web', a('Consent in Crisis', CONSENT) + '. ' + a('Kim et al.', KIMROBOTS) + '. ' + a('AI Labyrinth', LABYRINTH) + '. ' + a('LLM Agent Honeypot', HONEYPOT) + '. ' + a('Pop-ups', POPUPS) + '. ' + a('CaMeL', CAMEL)),
 ('Auditing', a('Secret Sharer', SHARER) + '. ' + a('Copyright traps', TRAPS) + '. ' + a('LLM dataset inference', LLMDI) + '. ' + a('Stealing part of a production LM', STEALLM)),
 ('Art', a('Adam Harvey', HARVEY) + '. ' + a('Exposing.ai', EXPOSING) + '. ' + a('Gender Shades', GENDERSHADES) + '. ' + a('Anatomy of an AI System', ANATOMY) + '. ' + a('Scrapism', SCRAPISM)),
 ('In bitfilter', a('0.15 Digital art', BF_DIGART) + '. ' + a('1.12 New media art', BF_NETART) + '. ' + a('2.06 KV-cache security', BF_KVSEC) + '. ' + a('2.11 Limits of LLMs', BF_LIMITS) + '. ' + a('3.04 Post-internet art', BF_POSTNET) + '. ' + a('3.12 Puzzles', BF_PUZZLES))])
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 5.01, December 15, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written from the papers and pages linked throughout, with arXiv identifiers checked against the arXiv API, DOIs against Crossref and web addresses for a live page. Reported figures are the authors' own. This is a survey at the level of mechanisms and measured results: no exploit code or attack repositories are linked, and attacks on other people's systems are discussed as risks. The demonstrations (scripts/demo61.py) are illustrative and run on a public-domain novel and on models trained locally: a green-list watermark on a word-level bigram model with a crude resampling "paraphrase", a model of a crawler tarpit (no real crawling), proof-of-work arithmetic from a measured hash rate, and canaries in a small character-level GRU. Their numbers are properties of these small settings, not of production systems. A planned chart of OpenAlex publication counts was dropped because the API rate-limited every request (HTTP 429) while other analyses were running; no counts are reported.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('5.01', 'December 15, 2026', TITLE, SUBTITLE, DESC, 'ANTI|AI', 'Bold black-and-white dazzle stripes break across a grid; one corridor of a maze leads inward and never ends.', body)
os.makedirs(f'{ROOT}/issues/5/articles/01', exist_ok=True)
open(f'{ROOT}/issues/5/articles/01/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
