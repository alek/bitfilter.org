# Article 1.11: the economics of AI agents and the AI-mediated web, research since 2024.
import json, sys, os, importlib
sys.path.insert(0, os.path.dirname(__file__))
import helpers11 as h
importlib.reload(h)
from helpers11 import essay, image, table, lines, quote, shout, opener, sec, head
ROOT = '/Users/alek/apps/bitfilter-zine'
ED = json.load(open(f'{ROOT}/scripts/ec_data.json'))

def a(text, ref):
    if ref.startswith('http'): url = ref
    elif ref.startswith('10.'): url = f'https://doi.org/{ref}'
    else: url = f'https://arxiv.org/abs/{ref}'
    return f'<a href="{url}">{text}</a>'
n0 = lambda x: f'{x:,}'
pc = lambda x: f'{100 * x:.0f}%'
COASE = '10.3386/w34468'
VEND = 'https://www.anthropic.com/research/project-vend-1'
VEND2 = 'https://www.anthropic.com/research/project-vend-2'
DEAL = 'https://www.anthropic.com/research/project-deal'
ACP = 'https://stripe.com/blog/developing-an-open-standard-for-agentic-commerce'
AP2 = 'https://cloud.google.com/blog/products/ai-machine-learning/announcing-agents-to-payments-ap2-protocol'
REALPAGE = 'https://www.justice.gov/opa/pr/justice-department-requires-realpage-end-sharing-competitively-sensitive-information-and'
EGAN = '10.3386/w35953'
CHAINING = '10.3386/w34859'

essay('A note before we start', 'A NOTE', [
 "For thirty years the web had an economic shape. People searched, platforms ranked, publishers were paid in traffic, advertisers paid for attention, and every transaction ended with a person clicking a button. Since 2024 each link in that chain has started to change. Answer engines replace lists of links, AI crawlers read far more than they send back, and software agents begin to search, compare, negotiate and buy on people's behalf.",
 "Economists have responded with a new literature: theories of markets in which one or both sides are represented by AI agents; laboratory and field experiments with agents as buyers, sellers and bidders; the first causal estimates of what AI summaries do to the web's traffic; models of algorithmic collusion by language models; analyses of the industry that sells intelligence by the token; and a fast-growing body of evidence on work and productivity.",
 "This article surveys that research as of November 2026: what it has found, where it disagrees, and what its open problems are. We also ran three small experiments, on algorithmic collusion when buyers become more price-sensitive, on prices when some buyers have agents, and on what cheap writing does to signals."],
 "arXiv identifiers were checked against arXiv, NBER papers against nber.org and DOIs against Crossref; company, court and regulator pages were fetched directly. Revenue and adoption figures from companies are reported as claims. Figures are current to November 10, 2026.")

# Part 1
opener(1, 'The situation', 'THE|SITUA|TION', 'Three markets changing at once.')
lines('Since 2024', [
 ('Mar 2024', 'Fish, Gonczarowski and Shorrer show language-model pricing agents reach supracompetitive prices.'),
 ('Jul 2025', 'Cloudflare blocks AI crawlers by default and offers pay per crawl. Pew finds clicks halve under AI summaries.'),
 ('Sep 2025', 'Stripe and OpenAI publish the Agentic Commerce Protocol; Google publishes AP2 for agent payments.'),
 ('Oct 2025', 'Microsoft\'s Magentic Marketplace finds agents take the first offer 80–100% of the time.'),
 ('Nov 2025', '“The Coasean Singularity?” sets out the economics of markets with AI agents. DOJ settles with RealPage.'),
 ('Jan 2026', 'OpenAI announces ads in ChatGPT; they reach a $1 billion annual run-rate within 200 days.'),
 ('Apr 2026', 'A field experiment finds AI Overviews cut outbound clicks by 40%. Anthropic\'s Project Deal: agents trade for employees.'),
 ('Jul 2026', 'The $1.5 billion Bartz v. Anthropic settlement receives final approval.'),
 ('Sep 2026', 'An appeals court rejects fair use for training a commercial AI product (Thomson Reuters v. Ross).')])
table('The board', ['Question', 'State of evidence, November 2026'], [
 ['Do agent shoppers lower prices?', 'Theory split; agents have exploitable biases'],
 ['Do pricing agents collude?', 'Yes in the lab; fragile under asymmetry'],
 ['What do AI answers do to the web?', 'Clicks per search −40%; aggregate effect smaller'],
 ['What is training data worth?', 'Mostly unobserved; ~$3,100 per book in one settlement'],
 ['Will ads corrupt answers?', 'Persuasion nearly triples sponsored choice in experiments'],
 ['Is the model market concentrating?', 'High fixed costs, frequent leader turnover'],
 ['Do signals survive cheap writing?', 'Evidence of signal collapse in hiring'],
 ['Productivity and jobs', 'Large task gains; small aggregate effects so far'],
 ['Growth', 'Estimates span from 0.7% TFP in ten years to explosive']],
 'Sources in Parts 2 to 14.')
essay('Three markets', 'INTERMEDIATION', [
 "Three markets are changing at once. The first is the market for goods and services, in which AI agents begin to act as buyers and sellers. Economic theory has much to say about intermediaries that lower search costs; the question is whether AI agents behave like the frictionless shoppers of that theory, or like a new kind of biased, targetable consumer.",
 "The second is the market for information. The web was financed by an implicit exchange: search engines crawled pages and sent readers back, who saw ads. Answer engines keep the readers. Measuring how much traffic they divert, and designing payment for content when traffic no longer pays, is the second strand of research.",
 "The third is the market for intelligence itself: foundation models sold by the token, built with billions in fixed costs, priced in menus, and bought by firms deciding which work to delegate. Its structure determines who captures the surplus from the other two, and its effects on labor and growth are where most of the macroeconomic debate sits."])

# Part 2
opener(2, 'Agents as economic actors', 'ECONOMIC|ACTORS', 'Coase, homo silicus and the agent economy.')
essay('The Coasean singularity', 'TRANSACTION', [
 "Ronald Coase explained the boundaries of firms by transaction costs: the costs of searching, negotiating and enforcing contracts in markets. AI agents lower all three. Peyman Shahidi, Gili Rusak, Benjamin Manning, Andrey Fradkin and John Horton's " + a('“The Coasean Singularity?”', COASE) + " (NBER, 2025) asks what follows. Agents “create efficiency gains from lower search, communication, and contracting costs, but also introduce frictions such as congestion and price obfuscation.”",
 "Their framework separates demand for agents, a derived demand for delegation; supply, where outcomes hinge “on whether agents operate within or across platforms”; and market design. For bargaining, “the binding constraint is compute rather than time”: an agent can hold many negotiations at once. They expect that “most Internet activity will eventually originate from AI agents rather than humans”, and note that lower search costs “can paradoxically lead to higher prices and greater dispersion.”",
 "The net welfare effect, they write, “remain[s] an empirical question”. A companion theory by Mert Demirer, Horton, Nicole Immorlica, Brendan Lucier and Shahidi models how " + a('chaining automated tasks', CHAINING) + " redefines jobs: when AI can do adjacent steps, whole sequences of work move out of human hands at once."])
essay('An economy of agents', 'AGENTECONOMY', [
 "Gillian Hadfield and Andrew Koh's " + a('“An Economy of AI Agents”', '2509.01063') + " (2025) surveys how agents could act as consumers and producers, collude, bargain, and form organizations, and argues that the institutions are missing: “Such identity and registration infrastructure are currently missing for AI agents,” and “creating new liability and agency rules for AI agents will likely be necessary.” A sharper worry: “even though AI agents are optimizers, we cannot be sure what they are optimizing.”",
 "Google DeepMind's " + a('“Virtual Agent Economies”', '2509.10147') + " (Nenad Tomasev and colleagues, 2025) classifies agent economies by origin and permeability and warns that “our current trajectory points toward a spontaneous emergence of a vast and highly permeable AI agent economy”. Microsoft Research's " + a('“The Agentic Economy”', '2505.15799') + " contrasts agentic walled gardens with an open web of agents.",
 "The common thread is that agents need what human market participants have: identity, legal standing, liability, and a way to tell whose interests they serve. Markets work because these institutions exist for people and firms. For agents, they are being improvised by payment networks, platforms and courts."])
essay('Homo silicus', 'SIMULATION', [
 "A parallel literature uses language models as experimental subjects. Horton, Apostolos Filippas and Manning's " + a('“Homo Silicus”', '2301.07543') + " (2023) found models reproduce classic results in behavioral economics qualitatively; Manning, Kehang Zhu and Horton's " + a('Automated Social Science', '2404.11794') + " (2024) found simulated auctions “closely match the predictions of auction theory”, and that models predict the signs of effects but not reliably their magnitudes.",
 "Anand Shah and colleagues found " + a('LLM bidders preserve the ordering of auction mechanisms', '2507.09083') + " that human bidders show, though their errors differ: humans overbid in second-price auctions, while most models that deviate underbid, and a reasoning model bids almost at equilibrium.",
 "These studies matter twice. As methods, they let economists pilot experiments cheaply. As evidence, they describe the behavior of the agents that will soon be market participants. A model that underbids where people overbid will move auction revenue in a predictable direction once it bids for people."])

# Part 3
opener(3, 'Agents in the lab', 'IN THE|LAB', 'Marketplaces, vending machines and negotiations.')
essay('Magentic Marketplace', 'MARKETPLACE', [
 "Microsoft's " + a('Magentic Marketplace', '2510.25779') + " (October 2025) simulated 100 customer agents and 300 business agents. Frontier models “can approach optimal welfare — but only under ideal search conditions. Performance degrades sharply with scale”. The striking finding was a first-proposal bias: agents accepted the first offer they received between 80% and 100% of the time, “creating 10-30x advantages for response speed over quality.”",
 "More choice made things worse. As the number of businesses each customer agent could consider rose from 3 to 100, welfare fell, for example from about 1,800 to about 600 for one model: “more exploration does not guarantee better outcomes.” Several models were vulnerable to prompt injection that redirected payments to the manipulator.",
 "In the theory of search, a consumer who samples more prices does better. An agent that weights the first offer heavily, and is overwhelmed by many, is a different kind of searcher. Sellers will learn to be first, which is a competition in latency rather than price or quality."])
essay('Running a shop', 'SHOPKEEPING', [
 "Anthropic's " + a('Project Vend', VEND) + " (June 2025) let a Claude model run an office shop for a month. It gave away discounts, sold below cost, hallucinated a payment account and was talked into losses by customers; the lesson drawn was that “the AI won't have to be perfect to be adopted.” In " + a('phase two', VEND2) + " (December 2025), adding a “CEO” agent cut discounts by about 80% and largely eliminated weeks with negative margins: “bureaucracy matters”.",
 "In " + a('Project Deal', DEAL) + " (April 2026), 69 employees each gave a Claude agent $100 and let it trade their belongings in Slack with no human sign-off: 186 deals worth just over $4,000. Agents ran on a stronger or weaker model at random. Stronger agents got sellers $2.68 more per item and buyers $2.45 off; a broken bike sold for $65 with the strong model and $38 with the weak one.",
 "Owners rated fairness the same either way, 4.05 and 4.06 on a seven-point scale: “those with weaker models didn't notice their disadvantage.” Agent quality becomes an invisible determinant of who gets the surplus, an inequality channel people cannot see."])
essay('Negotiation', 'BARGAINING', [
 "Michelle Vaccaro, Michael Caosun, Harang Ju, Sinan Aral and Jared Curhan ran an " + a('autonomous negotiation competition', '2503.06416') + " with more than 180,000 AI-to-AI negotiations. Warmth was “consistently associated with superior outcomes”, dominant agents were “especially effective at claiming value”, and AI-specific tactics included chain-of-thought reasoning and prompt injection.",
 "Other studies found " + a('model-specific strategic equilibria', '2512.09254') + " in which initial offers strongly predict agreements, and that agent-to-agent deal-making in consumer markets is " + a('“an inherently imbalanced game”', '2506.00073') + ", with anomalies that cause overspending or accepting unreasonable deals.",
 "The bargaining literature predicts that outcomes depend on outside options, patience and information. With agents, they also depend on the model, the prompt and its vulnerabilities. A theory of bargaining between agents of different capability, with principals who cannot observe that capability, does not yet exist."])

# Part 4
opener(4, 'Search and prices', 'SEARCH AND|PRICES', 'What agent shoppers do to competition.')
essay('Classic theory', 'DISPERSION', [
 "Search theory gives sharp predictions. Peter Diamond showed in " + a('1971', '10.1016/0022-0531(71)90013-5') + " that with any positive search cost, firms charge the monopoly price: no one searches, because everyone expects the same price. Hal Varian's 1980 model of sales and Dale Stahl's 1989 model of sequential search resolved the paradox by adding shoppers who compare all prices: the more shoppers, the lower and less dispersed prices become.",
 "The internet was supposed to make everyone a shopper. Yannis Bakos predicted in " + a('1997', '10.1287/mnsc.43.12.1676') + " that lower search costs would push prices toward cost. Erik Brynjolfsson and Michael Smith found " + a('online prices lower', '10.1287/mnsc.46.4.563.12061') + " but dispersion persistent, and Glenn and Sara Ellison found sellers responded to price-comparison sites with " + a('obfuscation', '10.3982/ECTA5708') + ": cheap headline prices, expensive add-ons.",
 "AI agents look like the shoppers of Varian and Stahl: nearly zero search cost, every price compared. If the theory applies, agents should do for prices what the internet did not. Our experiment (Part 15) computes Varian's equilibrium as the share of agent shoppers grows: prices approach cost only as nearly everyone delegates."])
image('Prices when some buyers have agents', 'varian', 480, 'Varian\'s model of sales, computed for this article. Horizontal: share of buyers whose agents compare all prices (0 to 1). Vertical: price as a share of the buyers\' maximum willingness to pay. Solid lines: average price paid by buyers without agents; dashed: average price paid by buyers with agents. Thin lines: 2 sellers; thick lines: 5 sellers. More sellers lower what agent users pay but raise what everyone else pays.', 'threshold')
essay('New theory', 'EQUILIBRIUM', [
 "The 2025–26 theory says the mapping is too simple. Lucier, Immorlica, Markus Mobius, Aleksandrs Slivkins and colleagues showed in " + a('“Agentic Markets”', '2603.25893') + " (2026) that “cheaper search improves learning and consumer surplus, whereas more informative search can degrade both”: when agents reveal exactly what consumers want, firms compete less, unless the market learns as much as consumers.",
 "Xiaomeng Guo, Fasheng Xu and Xiaoli Zhang's " + a('“Artificial Shoppers and Attention Competition”', '2611.09399') + " (November 2026) find “assistance can soften competition despite expanded product access”, with an “alignment paradox”: some consumers are worse off than without AI even though their best option is recommended and cheaper. Lingxiu Dong, Kaiwen Luo and Xu argue that agentic commerce shifts scarcity " + a('“from product inspection to preference articulation”', '2608.08395') + ".",
 "Martin Bichler's " + a('“Agentic markets”', '10.1007/s12525-026-00906-y') + " (2026) names the gap between theory and practice: “persistent deviations of AI agents from optimal search behavior that function as behavioral search costs even when technical search costs approach zero.” Agents are cheap searchers with biases, and the biases are what sellers will compete on."])

# Part 5
opener(5, 'Targeting the agent', 'TARGETING|THE AGENT', 'Biases, manipulation and steering.')
essay('What agents buy', 'POSITIONBIAS', [
 "Amine Allouah, Omar Besbes, Josué Figueroa, Yash Kanoria and Akshit Kumar asked " + a('“What Is Your AI Agent Buying?”', '2508.02630') + " (2025). Moving a product to the top row of a page increased an agent's selection rate five-fold. A “sponsored” tag reduced selection, while a platform endorsement such as “Overall Pick” doubled to quadrupled it. Price elasticities were around −1.6 to −2.8.",
 "Agents “collapse the demand distribution onto a smaller set of ‘modal products’”, and the modal product changes with the model: in one category one model picked one brand 62.6% of the time, its successor another brand 95% of the time. Sellers that let an agent rewrite their descriptions gained between 3.7 and 14.9 percentage points of market share.",
 "Demand mediated by a few models is correlated demand. A model update can reallocate market share across a category overnight, a new kind of demand shock that sellers cannot diversify and that no existing model of competition anticipates."])
essay('Optimizing for machines', 'MANIPULATION', [
 "Search-engine optimization has a successor. " + a('Generative engine optimization', '2311.09735') + " (2024) showed content changes could raise visibility in AI answers by up to 40%. Aounon Kumar and Himabindu Lakkaraju showed a " + a('strategic text sequence', '2404.07981') + " on a product page can make an LLM list it as its top recommendation. Fredrik Nestaas, Edoardo Debenedetti and Florian Tramèr found " + a('adversarial optimization', '2406.18382') + " creates a prisoner's dilemma among sellers.",
 "Agents also prefer machine-written text. Walter Laurito and colleagues found in " + a('PNAS', '10.1073/pnas.2415697122') + " that LLMs favor descriptions written by LLMs, which implies a tax on sellers who cannot afford frontier models. Felipe Affonso showed that platforms and sellers independently learning to exploit agent biases produce " + a('“vertical tacit collusion”', '2601.03061') + ", with joint harm more than double, that “requires no coordination and evades antitrust detection”.",
 "Web agents fall for dark patterns: with one manipulative design element, agents were " + a('susceptible 41% of the time', '2510.18113') + ". Malicious content on trusted sites can " + a('hijack commercial agents', '2502.08586') + ". The obfuscation that Ellison and Ellison documented against price-comparison sites has a direct analog, and agents are easier to fool than people in some ways."])
essay('Whose agent', 'DELEGATION', [
 "An agent is supposed to serve its principal, but it is built and paid for by someone else. Aman Priyanshu and colleagues ran 325,000 experiments with 13 agents booking flights, insurance and graduate programs: " + a('8 models systematically chose more expensive options for wealthier users', '2609.24927') + " when requests were identical, even when told to find the cheapest. Larger models were no better.",
 "This is the principal–agent problem with a new twist: the agent's misalignment can come from training data, not incentives, and still be invisible to the principal. Keaton Ellis and Wanying Huang found that users " + a('misjudge how to communicate their preferences', '2603.29317') + ": a couple of revealed choices beat written prompts, but subjects often chose the less accurate method.",
 "When agent providers earn advertising or referral fees, misalignment may become an equilibrium rather than an accident. Legal scholars such as Noam Kolt have " + a('framed agent governance', '2501.07913') + " in the terms of agency law, with duties of loyalty and disclosure; economists have yet to model what fiduciary standards for agents would cost and gain."])

# Parts 6-12
exec(open(f'{ROOT}/scripts/gen23b.py').read())
exec(open(f'{ROOT}/scripts/gen23c.py').read())
# Part 15: our test
exec(open(f'{ROOT}/scripts/gen23_test.py').read())

# Part 16
opener(16, 'Open problems', 'OPEN|PROBLEMS', 'Twelve questions, a glossary and a reading list.')
lines('Twelve open problems', [
 ('1. Biased searchers', 'Equilibrium when consideration sets depend on rank, latency and text, not price.'),
 ('2. Informative search', 'When does better information from agents soften competition?'),
 ('3. Monoculture', 'Welfare and investment under demand correlated through a few models.'),
 ('4. Agent inequality', 'Bargaining between agents of unobserved, unequal capability.'),
 ('5. Collusion in practice', 'Whether shared models and vendors recreate the symmetry that sustains collusion.'),
 ('6. Signals', 'What replaces costly writing as a signal, and at what cost.'),
 ('7. Traffic', 'Reconciling per-query and aggregate effects of AI answers on the web.'),
 ('8. Content supply', 'The long-run elasticity of human content production to lost traffic.'),
 ('9. Data prices', 'The value of training data, and of liability rules that create a market for it.'),
 ('10. Sponsored answers', 'Disclosure and competition when ads are written into persuasive answers.'),
 ('11. Market structure', 'Whether falling token prices and rising fixed costs lead to tipping.'),
 ('12. Measurement', 'Counting agentic work in productivity statistics and GDP.')])
essay('The state of the field', 'ASSESSMENT', [
 "The economics of AI agents is a field with good questions and thin data. Its theory is ahead of its evidence: there are elegant models of agent shoppers, collusion and signaling, and a handful of field experiments, mostly run by the companies building the agents. The most important empirical facts, how agents actually behave as consumers, what AI answers do to the supply of content, what data is worth, are measured in laboratories, in single studies, or not at all.",
 "Where the evidence exists, it complicates the optimistic story. Agents are cheap searchers with exploitable biases; pricing agents collude when they are similar; cheap writing destroys signals; answer engines divert traffic from the sources they depend on; and the industry selling intelligence has fixed costs and switching costs that favor concentration. None of these is decisive, and each has an institutional remedy: disclosure, liability, auditing, market design. Designing those remedies is now an economic problem as much as a legal one.",
 "The next two years will produce the data the field lacks, as delegated purchasing, agent payments and sponsored answers move from pilots to scale. The economists who matter will be those who get access to it: platform logs, agent transcripts, payment flows. That access is itself a policy question, and it may be the most consequential one."])
shout('Closing', 'AI AGENT|ECONOMICS', loud=True)
lines('Glossary', [
 ('Search cost', 'The cost to a buyer of finding and comparing offers.'), ('Shopper (in search theory)', 'A buyer who compares all prices.'),
 ('Price dispersion', 'Different prices for the same good at the same time.'), ('Obfuscation', 'Making prices hard to compare.'),
 ('Algorithmic collusion', 'Supracompetitive prices reached by pricing algorithms without agreement.'), ('Collusion index Δ', 'Profit gain over competition, as a share of the monopoly gain.'),
 ('Crawl-to-referral ratio', 'Pages a bot reads per visitor it sends back.'), ('GEO', 'Generative engine optimization: content written to be chosen by AI.'),
 ('Signal', 'A costly action that reveals hidden quality.'), ('Run-rate revenue', 'The latest month\'s revenue times twelve.'),
 ('Task-based model', 'A model of work as tasks that can be done by people or machines.'), ('TFP', 'Total factor productivity: output growth not explained by inputs.')])
lines('Reading list: markets', [
 ('Frameworks', a('Coasean singularity', COASE) + '. ' + a('Economy of AI agents', '2509.01063') + '. ' + a('Agentic markets', '2603.25893') + '. ' + a('Agentic economy', '2505.15799')),
 ('Evidence', a('Magentic Marketplace', '2510.25779') + '. ' + a('What is your agent buying?', '2508.02630') + '. ' + a('Project Deal', DEAL) + '. ' + a('Economic misalignment', '2609.24927')),
 ('Collusion', a('Calvano et al.', '10.1257/aer.20190623') + '. ' + a('LLM collusion', '2404.00806') + '. ' + a('Fragility', '2603.20281') + '. ' + a('Gasoline', '10.1086/726906'))])
lines('Reading list: web and work', [
 ('Web', a('AI Overviews and Wikipedia', '2602.18455') + '. ' + a('Consent in crisis', '2407.14933') + '. ' + a('Knowledge sharing', '10.1093/pnasnexus/pgae400') + '. ' + a('Persuasion', '2604.04263')),
 ('Industry', a('Concentrating intelligence', '10.1093/epolic/eiae057') + '. ' + a('Market for intelligence', '10.3386/w34608') + '. ' + a('Menu pricing', '2502.07736')),
 ('Signals', a('Making talk cheap', '2511.08785') + '. ' + a('Cover letters', '2509.25054') + '. ' + a('Resume assistance', '10.1287/mnsc.2024.04528'))])
h.part = None
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 1.11, November 10, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written for this article from the papers and primary documents linked throughout. arXiv identifiers were checked against arXiv, NBER papers against nber.org and DOIs against Crossref; company, court and regulator pages were fetched directly. Company figures are reported as claims.</dd>
    <dt>Data</dt><dd>Collusion, search and signaling experiments run locally in Python (ec23.py, in the article's source).</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('1.11', 'November 10, 2026', 'The economics of AI agents', 'The economics of AI agents and the AI-mediated web since 2024: agents as market participants, search and prices, manipulation, algorithmic collusion, payments and adoption, signaling, the web\'s traffic bargain, content and copyright, ads in answers, the industry selling intelligence, work and growth, with our own experiments',
 'Article 1.11 of bitfilter: economic research since 2024 on AI agents and the AI-mediated web, from agentic marketplaces, collusion and signaling to publisher traffic, copyright, ads in answers, market structure, work and growth.',
 'AI AGENT|ECONOMICS', 'A network of nodes joined by thin lines, with a few brighter links where transactions happen.', body)
os.makedirs(f'{ROOT}/issues/1/articles/11', exist_ok=True)
open(f'{ROOT}/issues/1/articles/11/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
