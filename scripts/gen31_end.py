# Parts 10 and 11, assessment and colophon of article 2.07, run from gen31.py via exec().

# Part 10
opener(10, 'Operations', 'OPERA|TIONS', 'Gateways, telemetry, registries and clients.')
essay('Gateways', 'GATEWAYS', [
 "Most organizations running MCP at scale put a gateway in front of their servers. A gateway is a single endpoint that holds credentials, acts as the OAuth resource server, keeps allow-lists of servers and tools, logs every call, enforces rate limits and translates between protocol versions. Docker's open-source MCP Gateway, Amazon's AgentCore Gateway, Azure API Management, Kong and Cloudflare all offer one; several also turn existing REST APIs into MCP tools.",
 "The stateless revision made gateways simpler. Since July 2026 every HTTP request carries headers naming the method and tool, so a gateway or firewall can route, authorize and rate-limit without parsing the JSON body. Amazon's gateway " + a('rejects requests', AGENTCORE) + " whose headers disagree with their body, a check that closes a class of smuggling attacks.",
 "Gateways are also where context cost is managed in enterprises: " + a('Li et al.', '2607.15593') + " describe a cloud gateway that retrieves about 98% of the relevant tools in its top fifteen across more than 3,000, and PayPal's " + a('meta-tool gateway', '2608.23992') + " cut schema tokens from 140,000 to 1,300. A gateway is a natural place for security policy too, which is why Part 9's defenses mostly live there."])
essay('Telemetry and versions', 'TELEMETRY', [
 "Observability arrived through OpenTelemetry. Its " + a('semantic conventions for MCP', OTEL) + ", still marked as in development, name spans by method and target and define duration metrics for client and server operations. The July 2026 revision lets requests carry W3C trace context in their metadata and deprecated the protocol's own logging in favor of OpenTelemetry.",
 "Versioning is now an operational concern. During the transition a server sees clients speaking several revisions; AWS recommends logging the protocol version of every request so that the old paths can be retired when traffic stops. The deprecation policy guarantees at least twelve months' notice.",
 "Testing remains thin. The MCP Inspector is the standard interactive tool; conformance suites exist for the SDKs. There is little tooling for the behaviors that matter most in production: whether a model uses a server's tools correctly, and whether descriptions change between versions."])
essay('Registries and directories', 'REGISTRIES', [
 "Finding servers is its own problem. The " + a('official MCP Registry', REGISTRY) + " launched in preview in September 2025: a catalog of metadata, with namespaces verified through GitHub, DNS or HTTP, intended to be consumed by downstream directories rather than directly by hosts. It does not host code or scan it, and its " + a('documentation', REG_ABOUT) + " still warns that breaking changes or data resets may occur before general availability. It held about 2,000 entries in November 2025.",
 "Commercial directories count far more, and count differently. On November 16, 2026 " + a('Glama', GLAMA) + " listed 122,052 servers, " + a('PulseMCP', PULSE) + " 21,538 and " + a('mcp.so', MCPSO) + " 20,645. These overlap heavily and include abandoned and duplicate entries; the internet-wide scan of " + a('Padilla', '2608.00150') + " found 41.6% of servers vanishing within three days.",
 "The " + a('transport post', TRANSPORT) + " of December 2025 proposed server cards, metadata at a well-known address describing a server before connecting. As of the August 2026 roadmap the working group was still developing them."])
table('Counting servers', ['Source', 'Count', 'Date'], [
 ['Official registry', 'About 2,000', 'Nov 2025'], ['Agentic AI Foundation', '10,000 active servers (claim)', 'Dec 2025'],
 ['mcp.so', '20,645', 'Nov 16, 2026'], ['PulseMCP', '21,538', 'Nov 16, 2026'], ['Glama', '122,052', 'Nov 16, 2026'],
 ['Li and Gao (research)', '67,057 from six registries', 'Oct 2025'], ['VIPER-MCP (research)', '39,884 repositories', 'May 2026']],
 'Directories overlap and include duplicates; do not add the rows.')
essay('Clients lag servers', 'CLIENTS', [
 "The protocol is only as capable as its clients. A survey of 40 clients maintained by Apify found " + a('uneven support', APIFY) + ": resources in 11, prompts and elicitation in 10, roots in 9, sampling in 6, with VS Code the only client supporting all of them. Server authors who used the richer features had to provide fallbacks or lose most users.",
 "That gap shaped the protocol. Features little implemented by clients were the ones deprecated in July 2026, and the features that survived are those that work without client cooperation. Extensions are the new mechanism for optional features, with a published matrix of which clients support which.",
 "For server authors the lesson is to design for the least capable client that matters: tools first, plain results, and anything richer as an enhancement."])

# Part 11
opener(11, 'Open problems', 'OPEN|PROBLEMS', 'What remains unsolved in November 2026.')
lines('Open problems', [
 ('Injection', 'No protocol-level way to separate instructions from data in descriptions, results and resources.'),
 ('Identity', 'Binding tool descriptions to a verified publisher, and agents to a verified principal.'),
 ('Composition', 'Policies that span servers: which capabilities may share an agent.'),
 ('Approval', 'Confirmation that users read, showing real arguments, without fatigue.'),
 ('Selection', 'Reliable tool choice among thousands, without loading their definitions.'),
 ('Long work', 'Tasks, events and webhooks for jobs that outlive a request.'),
 ('Migration', 'Running mixed protocol versions through a twelve-month deprecation window.'),
 ('Evaluation', 'Benchmarks that reflect production workloads and measure reliability, not single success.'),
 ('Supply chain', 'Provenance and review for servers that are, in the end, code running with user privileges.')])

essay('Assessment', 'ASSESSMENT', [
 "MCP solved the problem it was built for. Writing one integration that works in every AI application is now routine, the protocol is governed by a foundation rather than one company, and the largest platforms run it in production. The engineering problems of 2025, sessions behind load balancers, half-implemented authorization, tool lists that filled the context, have answers: a stateless protocol, standard OAuth profiles and enterprise identity, tool search and code execution.",
 "Two kinds of problem remain. One is ordinary software security at a new scale: tens of thousands of small servers written quickly, often copying reference code, with path traversal, command injection and missing authentication; the incidents and scans show these dominate. The other is new: a protocol whose job is to put outside text into a model's context, where any text may be an instruction. The second has mitigations, least privilege, isolation, pinning, guards and human approval, but no solution.",
 "For a team building a server in late 2026 the practice is clear: target the stateless revision, keep tools few and well described, return compact results and actionable errors, make operations idempotent, bind tokens tightly, put a gateway in front, and assume every string that passes through the server may be read by a model as a command."])
shout('Closing', 'MCP|SERVERS')
lines('Glossary', [
 ('Host', 'The AI application the user works in; runs one client per server.'), ('Server', 'A program offering tools, resources and prompts over MCP.'),
 ('Tool', 'A function the model may call, described by name, text and JSON Schema.'), ('stdio', 'Local transport: the host launches the server and talks over standard input and output.'),
 ('Streamable HTTP', 'Remote transport: one HTTP endpoint answering with JSON or an event stream.'), ('Session', 'Per-connection state identified by Mcp-Session-Id; removed in 2026-07-28.'),
 ('MRTR', 'Multi-round-trip request: a result asks for input and the client retries with it.'), ('CIMD', 'Client ID metadata document: a URL that identifies and describes a client.'),
 ('Tool poisoning', 'Malicious instructions hidden in a tool\'s description.'), ('Lethal trifecta', 'Private data, untrusted content and an outbound channel in one agent.')])
lines('Reading list', [
 ('Protocol', a('2026-07-28 changelog', CH_2607) + '. ' + a('Deprecations', DEPRECATED) + '. ' + a('Transport future', TRANSPORT) + '. ' + a('Roadmap', ROADMAP_AUG)),
 ('Engineering', a('Code execution with MCP', CODEEXEC) + '. ' + a('Advanced tool use', ADVTOOL) + '. ' + a('AWS on statelessness', AWS_STATELESS) + '. ' + a('Client registration', DCR)),
 ('Security', a('Tool poisoning', INV_TP) + '. ' + a('Lethal trifecta', SW_TRIFECTA) + '. ' + a('Best practices', SPEC_SEC) + '. ' + a('OWASP MCP Top 10', OWASP)),
 ('Research', a('Landscape', '2503.23278') + '. ' + a('MCPTox', '2508.14925') + '. ' + a('MCP-Universe', '2508.14704') + '. ' + a('Smelly descriptions', '2602.14878'))])
h.part = None
sec('Colophon', '''<h2 class="k-note k-quiet">Colophon</h2>
  <dl class="k-dl z-end" style="max-width:720px">
    <dt>Article</dt><dd>bitfilter 2.07, November 16, 2026.</dd>
    <dt>Editors</dt><dd>Aleksandar Bradic</dd>
    <dt>Research</dt><dd>Written for this article from the MCP specification and its changelogs, the maintainers' blog, company engineering posts, vulnerability disclosures and research papers linked throughout. arXiv identifiers were checked against arXiv and figures against the papers' abstracts. Company and vendor figures are their claims. Incidents are described by class only. No servers were run or tested for this article.</dd>
    <dt>Next</dt><dd><a href="/">All articles</a></dd>
  </dl>''', ' data-unlisted')

body = '\n\n'.join(h.P)
html = h.page('2.07', 'November 16, 2026', 'MCP server engineering: transport state, context budgets and tool-surface security', 'Technical, scaling and security challenges of Model Context Protocol servers from 2025 to November 2026: protocol revisions, sessions and the stateless revision, context cost of tool definitions, tool design and benchmarks, OAuth and enterprise authorization, tool poisoning and the lethal trifecta, incidents, defenses, gateways and registries',
 'Article 2.07 of bitfilter: the challenges of building and deploying MCP servers in practice, from Streamable HTTP, OAuth 2.1 and the stateless 2026-07-28 revision to tool search and code execution, MCP benchmarks, tool poisoning, CVEs and supply-chain incidents, guards, gateways, OpenTelemetry and registries, based on research since 2025.',
 'MCP|SERVERS', 'A host box on the left with several thin lines running out to a column of server boxes on the right; one line is bright.', body)
os.makedirs(f'{ROOT}/issues/2/articles/07', exist_ok=True)
open(f'{ROOT}/issues/2/articles/07/index.html', 'w').write(html)
print('pages', len(h.P) + 2)
