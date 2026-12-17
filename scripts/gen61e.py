# Part 8 (personal practice) and part 9 (research attention) of article 5.01, run from gen61.py via exec().
OA = D.get('openalex', {})
def oa(ph, y): return OA.get(ph, {}).get(str(y), 0)

opener(8, 'Practice', 'WHAT|WORKS', 'Threat models and an evidence-ranked practice for individuals.')
essay('Start with a threat model', 'THREATS', [
 "\"Fighting AI\" bundles different adversaries with different capabilities: a model trainer scraping public content once, a face-recognition vendor building a database, an advertiser profiling behavior, an agent acting for someone else on your site, a state with cameras and subpoenas. Each technique in this article works against some and not others, and the first step is the security discipline of naming which one matters.",
 "Against trainers of future models, anything published is permanent, so the questions are whether to publish, under what terms, and how to prove use later. Against recognition, law and limiting exposure work better than perturbation. Against profiling, obfuscation and minimization both help. Against agents and crawlers on one's own site, the site owner has real control, and the question is collateral cost.",
 "The second step is to accept the asymmetry argument of Radiya-Dixit and colleagues: a defense that must hold against all future models is weak unless it rests on something other than a model's current blind spots, such as cryptography, mathematics, law or collective bargaining."])
table('An evidence-ranked practice', ['Practice', 'Against', 'Evidence', 'Durability'], [
 ['Do not publish, or publish less', 'Training, recognition, profiling', 'Trivially effective', 'High'],
 ['Legal objection and deletion (' + a('GDPR Art. 21', GDPR21) + ', state laws)', 'Trainers and data brokers in scope', 'Works where enforced', 'High'],
 ['Encryption, local-first and self-hosted tools', 'Platforms reading private data', 'Well established', 'High'],
 [a('Copyright traps', TRAPS) + ' and canaries', 'Undisclosed training', 'Detectable when long and repeated', 'High'],
 ['Provenance signing (' + a('C2PA', C2PA) + ')', 'Claims that work is not yours', 'Works when the chain is kept', 'Medium'],
 ['robots.txt, ' + a('AI preferences', AIPREF) + ', TDM reservation', 'Compliant crawlers; legal record', a('Partly obeyed', KIMROBOTS), 'Medium'],
 ['Reverse-proxy blocking, proof of work', 'Scrapers of your site', a('Effective, with costs', SOMESITE), 'Medium'],
 ['Decoy queries and ad clicks', 'Behavioral profiling', 'Partial; detectable', 'Low to medium'],
 [a('Glaze', GLAZE) + ', ' + a('Fawkes', FAWKES) + ' and other perturbations', 'Specific current models', a('Bypassed', HONIG), 'Low'],
 ['Adversarial makeup and clothing', 'Specific detectors', 'Fragile', 'Low']],
 'Durability is protection against models and systems that do not exist yet.')
essay('What mostly does not work', 'FRAGILE', [
 "The research is consistent about the weakest tactics. Perturbations on published images protect against the model they were tuned for and against little that comes later. Adversarial clothing and makeup work in the lab against one detector and rarely in the street against an unknown one. Markov babble and generic poisoning are filtered. Hidden instructions for agents stop working as agents separate data from instructions.",
 "None of this makes them worthless. They raise costs, express refusal, create friction that a court or regulator can point to, and sometimes buy the months that matter. But treating them as protection rather than protest is a mistake the literature warns against repeatedly, and the people who rely on them most, working artists and targeted communities, bear the cost of that mistake.",
 "A good rule: a technique that relies on a model failing to see something is temporary; one that relies on mathematics, law, contracts or the trainer's own memory (as traps do) is not."])
essay('Collective action', 'COLLECTIVE', [
 "The most consequential refusals of the period were collective and contractual. The Writers Guild of America's 2023 contract, won after a 148-day strike, set " + a('terms for AI', WGA) + ": AI-generated material is not literary material, writers cannot be required to use AI, and the guild reserved the right to assert that exploiting writers' material to train AI is prohibited. Performers' unions negotiated consent and compensation for digital replicas.",
 "Collective licensing, opt-out registries and lawsuits by authors, artists and publishers form the other front, with outcomes still being decided in courts in several countries. Technical tools appear in these fights mainly as evidence: crawler logs, traps, provenance records.",
 "Brunton and Nissenbaum ended Obfuscation by arguing that obfuscation is a stopgap for people without better options. A decade later the better options turn out to be the old ones: organizing, contracts and law, with technology as their instrument."])

if OA:
    opener(9, 'Research attention', 'COUNTING|RESISTANCE', 'What the literature studies, by year.')
    image('Research attention', 'rates', 400, "Works per year in OpenAlex, 2014–2026, whose titles or abstracts contain each phrase (log scale; scripts/demo61.py). Bright lines: prompt injection, LLM watermarks and text watermarking, all near zero before 2022; gray: adversarial examples, data poisoning, membership inference, unlearnable examples, linguistic steganography, anti-facial recognition and robots.txt crawling. 2026 is incomplete, and phrase search overcounts unrelated uses.")
    essay('What the counts say', 'COUNTS', [
     f"Prompt injection went from {oa('prompt injection', 2022)} works in 2022 to {oa('prompt injection', 2025):,} in 2025; LLM watermarking from {oa('LLM watermark', 2022)} to {oa('LLM watermark', 2025)}. Adversarial examples, the parent field, had {oa('adversarial examples', 2019):,} works in 2019 and {oa('adversarial examples', 2025):,} in 2025; data poisoning grew from {oa('data poisoning', 2019)} to {oa('data poisoning', 2025):,}.",
     f"The self-protection literature is small by comparison: unlearnable examples had {oa('unlearnable examples', 2025)} works in 2025 and anti-facial recognition {oa('anti-facial recognition', 2025)}. Research on robots.txt and crawling had {oa('web crawler robots.txt', 2025)}. The field studies attacks on AI and defenses of AI far more than defenses against it.",
     "That imbalance is the strongest argument for the practice above. The tools individuals rely on are maintained by a handful of groups; the models they target are improved by thousands."])
