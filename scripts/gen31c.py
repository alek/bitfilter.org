# Parts 5 and 6 of article 2.07, run from gen31.py via exec().

# Part 5
opener(5, 'Tools and agents', 'TOOL|DESIGN', 'Descriptions, benchmarks and what fails.')
essay('Descriptions are an interface', 'SMELLS', [
 "A tool's description is the only documentation the model reads, and most are poor. " + a('Hasan et al.', '2602.14878') + " examined 856 tools on 103 servers in 2026 and found that 97.1% of descriptions had at least one “smell”, and 56% did not state their purpose clearly. Rewriting them raised task success by a median of 5.85 percentage points, but also raised the number of execution steps by two-thirds and made results worse in a sixth of cases.",
 a('Wang et al.', '2602.18914') + " studied 10,831 servers and eighteen categories of smell. Missing or inaccurate statements of functionality had the largest effect on whether a model chose a tool; and in competition between servers offering the same function, descriptions written to their standard were chosen 72% of the time against a 20% baseline. 73% of servers repeated tool names used by others.",
 "The second finding has a dark side. If description quality decides which server a model picks, then descriptions are a market, and the " + a('preference manipulation', '2505.11154') + " attacks of Part 7 are its abuse. The specification's tool-naming guidance of November 2025 and the deterministic ordering of July 2026 address the mechanics; the content is still up to each author."])
essay('Benchmarks', 'BENCH|MARKS', [
 "In mid-2025 several benchmarks began testing agents on real MCP servers rather than simulated tools. Salesforce's " + a('MCP-Universe', '2508.14704') + " used real servers for navigation, repositories, finance, 3-D design, browsers and web search; the best model, GPT-5, completed 43.72% of tasks. " + a('MCPMark', '2509.24002') + " stress-tested create, read, update and delete operations over tasks averaging 17 tool calls: the best model passed 52.56% on one attempt and 33.86% on all four of four attempts.",
 a('LiveMCPBench', '2508.01780') + " gave agents a large pool of real tools to choose from; Claude Sonnet 4 led at 78.95%, with most models between 30 and 50%. Scale AI's " + a('MCP-Atlas', '2602.00933') + " (2026), 36 servers and 220 tools, reported a best pass rate of 82.2% at its scoring threshold; its " + a('leaderboard', ATLAS_LB) + " tracks newer models. " + a('MCP-Bench', '2508.20453') + " and " + a('MCPToolBench++', '2508.07575') + " cover multi-server tasks and more than 4,000 servers.",
 "The numbers are not comparable across benchmarks, which differ in tasks, scoring and dates. What they share is a gap between single-call accuracy, which is high, and long multi-step tasks over real systems, where even the best models fail a large fraction of the time and reliability across repeated attempts is much lower than success on one."])
table('Selected benchmarks', ['Benchmark', 'Setting', 'Best reported'], [
 ['MCP-Universe (Aug 2025)', 'Real servers, 6 domains', 'GPT-5, 43.72%'],
 ['LiveMCPBench (Aug 2025)', 'Large pool of live tools', 'Claude Sonnet 4, 78.95%'],
 ['MCPMark (Sep 2025)', 'CRUD tasks, ~17 calls each', 'GPT-5, 52.56% pass@1; 33.86% pass^4'],
 ['MCP-Atlas (Jan 2026)', '36 servers, 220 tools', '82.2% at its coverage threshold'],
 ['MCPWorld (Jun 2025)', 'API, GUI and hybrid tasks', '75.12% for one framework']],
 'From the papers\' abstracts; ' + a('MCPWorld', '2506.07672') + ' is a testbed for computer-use agents. Best scores are those reported at publication.')
essay('What fails', 'FAILURES', [
 "The benchmark papers describe the same failures. Agents call the wrong tool among similar ones, pass malformed or semantically wrong arguments, lose track of state over long tasks, stop early or loop, and misread large results. Long contexts, many tools and unfamiliar servers make each worse.",
 "Several are partly server problems. Vague descriptions cause wrong selection; schemas without examples cause bad arguments; results that dump whole documents push out the task. Anthropic reports that adding examples of tool use raised accuracy on complex parameters from 72% to 90%; the June 2025 revision's structured output and the November change to return validation errors to the model let agents check and correct themselves.",
 "Good servers are designed for a model as user: few tools with distinct names and clear purposes, schemas with examples, compact results with links rather than dumps, errors that say how to fix the call, and operations that are safe to retry. That last point became mandatory in practice with the stateless revision."])

# Part 6
opener(6, 'Authorization', 'AUTHORI|ZATION', 'OAuth for servers nobody registered.')
essay('OAuth for MCP', 'OAUTH', [
 "A remote server acting for a user needs that user's permission and a token proving it. The March 2025 revision chose OAuth 2.1. Its first version made the MCP server an authorization server as well, which few services wanted to be; the " + a('June revision', CH_0618) + " reclassified servers as resource servers that publish metadata pointing to a separate authorization server, and required clients to name the server they want a token for, so that tokens are bound to one audience.",
 "Each step solved a real problem and added work. A conforming client must discover the protected-resource metadata, discover the authorization server's metadata, register itself, run an authorization-code flow with PKCE, send resource indicators and refresh tokens. In 2025 many clients implemented only parts, and adapters such as Cloudflare's mcp-remote bridged local-only clients to remote servers; that adapter's command-injection bug is one of the incidents in Part 8.",
 "The November 2025 revision added incremental consent, so a server can ask for more scope when a tool needs it, and OpenID Connect discovery. The pattern was the same throughout: the protocol adopted existing OAuth standards rather than inventing its own, and implementations caught up slowly."])
essay('Registering clients', 'REGIS|TRATION', [
 "OAuth assumes a client is registered with the authorization server in advance. MCP's model, any client connecting to any server, does not fit. The 2025 answer was dynamic client registration: the client registers itself on first contact. The maintainers' own " + a('analysis', DCR) + " in August 2025 listed the problems: a new registration every time a user connects a client, an unauthenticated registration endpoint open to abuse, clients impersonating others on consent screens, and no way to revoke a client identity.",
 "The November revision recommended client ID metadata documents instead: the client's identifier is a URL, and the server fetches a document at that URL describing the client. The URL is the identity, so registration needs no state and consent screens can show who is asking. It moves work to the server, which must fetch untrusted URLs safely, with limits on size and time and protection against requests to internal addresses.",
 "The 2026-07-28 revision " + a('deprecated', DEPRECATED) + " dynamic registration. Servers still accept it during the deprecation window, so production servers support both."])
essay('The enterprise', 'ENTER|PRISE', [
 "Inside companies, per-server consent screens are the wrong model: the organization, not each employee, decides which tools an agent may use. " + a('Enterprise-managed authorization', EMA) + ", an official extension declared stable in June 2026, lets a client exchange the identity assertion it received at single sign-on for an MCP access token, through the company's identity provider, with no consent screen.",
 "Okta's Cross App Access was the first identity provider to support it. The announcement listed Claude, Claude Code and VS Code among clients and Asana, Atlassian, Canva, Figma, Linear and Supabase among servers. The " + a('August 2026 roadmap', ROADMAP_AUG) + " lists agent identity, including proof-of-possession tokens and workload identity federation, as a priority.",
 "Server-to-server use, where no user is present, needed its own flow; the November 2025 revision's client-credentials extension provides it. Together these move MCP's authorization from a consumer model, a user clicking “allow”, toward the identity infrastructure enterprises already run."])
lines('Authorization pieces', [
 ('Resource server', 'The MCP server validates tokens; a separate authorization server issues them (June 2025).'),
 ('Protected resource metadata', 'RFC 9728 document that tells clients which authorization server to use.'),
 ('Resource indicators', 'RFC 8707: the client names the server a token is for, binding its audience.'),
 ('PKCE', 'Proof key for code exchange, mandatory in OAuth 2.1.'),
 ('DCR', 'Dynamic client registration; recommended against in 2025-11, deprecated in 2026-07.'),
 ('CIMD', 'Client ID metadata documents: the client ID is a URL to a description of the client.'),
 ('Incremental consent', 'Servers request additional scope when a tool needs it (2025-11).'),
 ('Enterprise-managed', 'Single sign-on assertion exchanged for an MCP token; no consent screen (2026).')])

exec(open(f'{ROOT}/scripts/gen31b.py').read())
exec(open(f'{ROOT}/scripts/gen31_end.py').read())
