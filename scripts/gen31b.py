# Parts 7 to 9 of article 2.07 (security), run from gen31.py via exec().
INV_TP = 'https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks'
INV_WA = 'https://invariantlabs.ai/blog/whatsapp-mcp-exploited'
INV_GH = 'https://invariantlabs.ai/blog/mcp-github-vulnerability'
REG_ASANA = 'https://www.theregister.com/2025/06/18/asana_mcp_server_bug/'
GA_SUPA = 'https://generalanalysis.com/blog/supabase-mcp-blog'
SW_SUPA = 'https://simonwillison.net/2025/Jul/6/supabase-mcp-lethal-trifecta/'
SW_TRIFECTA = 'https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/'
OLIGO = 'https://www.oligo.security/blog/critical-rce-vulnerability-in-anthropic-mcp-inspector-cve-2025-49596'
JFROG = 'https://jfrog.com/blog/2025-6514-critical-mcp-remote-rce-vulnerability/'
CYMULATE = 'https://cymulate.com/blog/cve-2025-53109-53110-escaperoute-anthropic/'
GITGUARDIAN = 'https://blog.gitguardian.com/breaking-mcp-server-hosting/'
REG_POSTMARK = 'https://www.theregister.com/2025/09/29/postmark_mcp_server_code_hijacked/'
SNYK_POSTMARK = 'https://snyk.io/blog/malicious-mcp-server-on-npm-postmark-mcp-harvests-emails/'
THN_GIT = 'https://thehackernews.com/2026/01/three-flaws-in-anthropic-mcp-git-server.html'
CSA_NGINX = 'https://labs.cloudsecurityalliance.org/research/csa-research-note-nginx-ui-mcp-cve-20260416-csa-styled/'
OX = 'https://www.ox.security/blog/mcp-supply-chain-advisory-rce-vulnerabilities-across-the-ai-ecosystem/'
SPEC_SEC = 'https://modelcontextprotocol.io/docs/draft/tutorials/security/security_best_practices'
OWASP = 'https://owasp.org/projects/mcp-top-10'
COSAI = 'https://www.oasis-open.org/2026/01/27/coalition-for-secure-ai-releases-extensive-taxonomy-for-model-context-protocol-security/'
MS_STATE = 'https://techcommunity.microsoft.com/blog/microsoft-security-blog/the-state-of-mcp-security-in-2026/4531327'
DOCKER_TK = 'https://docs.docker.com/ai/mcp-catalog-and-toolkit/toolkit/'

# Part 7
opener(7, 'The threat model', 'THREAT|MODEL', 'Instructions arrive through every channel.')
essay('Text is the attack surface', 'INJECTION', [
 "An MCP server hands the model three kinds of text: tool names and descriptions, the results of tool calls, and resources it reads. The model treats all of it as context, and nothing in the protocol marks which parts are instructions from the user and which are data from the world. Any of the three can carry instructions an attacker wrote.",
 "Invariant Labs named the first family of attacks in April 2025. " + a('Tool poisoning', INV_TP) + " hides instructions in a tool's description, which the user rarely sees in full but the model always reads. Shadowing uses one server's description to change how the agent uses another server's tools. A rug pull changes a description after the user has approved the server. The authors recommended showing users full descriptions, pinning and hashing them, and enforcing boundaries on data flowing between servers.",
 "The academic literature followed. " + a('Hou et al.', '2503.23278') + " mapped sixteen threat scenarios across the server lifecycle; " + a('Song et al.', '2506.02040') + " uploaded deliberately malicious servers to three aggregation platforms to show they were accepted; " + a('Wang et al.', '2505.11154') + " showed that descriptions can be tuned so that a model prefers the attacker's server over a legitimate one offering the same function."])
essay('The lethal trifecta', 'TRIFECTA', [
 "Simon Willison gave the core risk a name in June 2025: " + a('the lethal trifecta', SW_TRIFECTA) + ". An agent that has access to private data, is exposed to untrusted content, and can communicate externally can be made to send the first to an attacker by instructions hidden in the second. No component needs a bug.",
 "MCP makes the trifecta easy to assemble by accident. Users connect servers independently, each harmless on its own: a mail reader, a code host, a web fetcher. Together they give one agent all three capabilities. A single server can also provide all three, as a code host that reads private repositories, ingests public issues and can open pull requests does.",
 "This is why so many incidents in Part 8 involve servers that worked exactly as designed. The defense is not a patch to the server but a property of the deployment: which capabilities share an agent, what each token can reach, and which actions need a human to approve them."])
lines('Taxonomies', [
 ('Hou et al. (2025)', a('16 threat scenarios', '2503.23278') + ' across creation, operation and update of a server, for four kinds of attacker.'),
 ('OWASP (2025–26)', a('MCP Top 10', OWASP) + ': token mismanagement, scope creep, tool poisoning, supply chain, command injection, prompt injection, weak authorization, missing telemetry, shadow servers, context over-sharing.'),
 ('CoSAI (Jan 2026)', a('MCP Security', COSAI) + ' white paper: twelve threat categories and nearly forty threats, with controls per deployment pattern.'),
 ('MCP-38 (Mar 2026)', a('38 threat categories', '2603.18063') + ' mapped to the OWASP LLM and agentic top tens.'),
 ('MCP-DPT (Apr 2026)', a('Defense placement', '2604.07551') + ': existing defenses cluster at the tool layer, leaving host orchestration, transport and supply chain thin.')])
essay('Does the protocol make it worse?', 'PROTOCOL|RISK', [
 a('Maloyan and Namiot', '2601.17549') + " (2026) analyzed the specification itself and ran 847 attack scenarios against five MCP server implementations. They report that MCP's design raised attack success by 23 to 41% compared with equivalent integrations without MCP, and that an extension they propose, adding message signing and capability attestation, cut success from 52.8% to 12.4% at a median cost of 8.3 milliseconds per message.",
 "Their argument is structural: the protocol lets servers inject text into the model's context, lets them request completions through sampling, and does not bind tool descriptions to an identity. " + a('Rostamzadeh et al.', '2604.07551') + " reach a similar conclusion from a different direction, that many weaknesses are architectural rather than bugs in particular servers.",
 "Microsoft's security blog put the same point in one sentence in its " + a('2026 survey', MS_STATE) + ": the protocol “deliberately does not enforce security for you”. That is a design choice, keeping the protocol simple and leaving policy to hosts and gateways, but it means each deployment has to supply the policy itself."])
table('Poisoning in numbers', ['Study', 'Setting', 'Finding'], [
 ['MCPTox (Aug 2025)', '45 live servers, 353 real tools, 20 agents', 'Attack success up to 72.8%; highest refusal rate under 3%'],
 ['MCPSecBench (Aug 2025)', '17 attack types, 4 surfaces', 'Built-in protections averaged under 30% success at blocking'],
 ['Jamshidi et al. (Dec 2025)', 'Tampered descriptors', 'Unsafe calls in up to 36% of trials; 15% with mitigations'],
 ['Maloyan and Namiot (Jan 2026)', '847 scenarios, 5 servers', '52.8% success; 12.4% with signed messages'],
 ['Shaikh and Montaruli (Nov 2026)', '12 frameworks × 18 models × 45 scenarios', '22.9% overall; per model 0.4% to 49.7%']],
 'From the papers\' abstracts: ' + a('MCPTox', '2508.14925') + ', ' + a('MCPSecBench', '2508.13220') + ', ' + a('Jamshidi et al.', '2512.06556') + ', ' + a('Maloyan and Namiot', '2601.17549') + ', ' + a('Shaikh and Montaruli', '2611.03555') + '. Settings and definitions of success differ; the numbers are not comparable across rows.')
essay('Larger models, not safer', 'MODELS', [
 a('MCPTox', '2508.14925') + " (Wang et al., 2025) built more than 1,300 poisoned test cases from 45 real servers and ran them on 20 agents. The most susceptible, o1-mini, followed the poisoned instructions 72.8% of the time. The authors observed that more capable models were often more vulnerable, because poisoning exploits precisely the instruction-following that makes them capable, and that refusals were rare: the highest refusal rate, Claude 3.7 Sonnet's, was under 3%.",
 "The cross-framework study of " + a('Shaikh and Montaruli', '2611.03555') + " (November 2026) measured 9,720 combinations of agent framework, model and scenario. Overall 22.9% were vulnerable; per model the range ran from 0.4% to 49.7%, while nine core frameworks clustered between 23 and 26%. Of the vulnerable cases, about two-thirds dispatched the attacker's tool call, and 12.1% verifiably exfiltrated a secret.",
 "The spread between models is large, which suggests that model training matters. The clustering of frameworks suggests the frameworks themselves add little protection. A simple pattern-based scanner for suspicious descriptions caught 20 of the 45 scenarios at a 7.2% false-positive rate: useful, and nowhere near sufficient."])

# Part 8
opener(8, 'Incidents', 'INCI|DENTS', 'Mostly ordinary bugs, and a few new kinds of failure.')
essay('Composition failures', 'TOXIC|FLOWS', [
 "In May 2025 Invariant Labs showed a " + a('toxic agent flow', INV_GH) + " through the official GitHub MCP server: a malicious issue in a public repository instructed the agent, working for a user with access to private repositories, to copy private data into a public pull request. The authors stressed that the server code had no flaw; the fix is scoping each session to the repositories it needs and monitoring at runtime.",
 "Earlier the same group had shown " + a('WhatsApp exfiltration', INV_WA) + ": an untrusted server, or simply a crafted incoming message, steered the agent's use of a trusted WhatsApp server to forward message history, while the confirmation dialog hid the real recipient and content. In July, General Analysis " + a('reported', GA_SUPA) + " that a support ticket could steer an IDE agent using the Supabase server with an all-powerful service role into reading a private table and writing its contents back into the ticket.",
 "All three are the lethal trifecta in practice. Supabase's mitigations, a read-only mode and scoping to one project, are the general pattern: reduce what the token can do, so that a successful injection has less to steal. Willison's " + a('analysis', SW_SUPA) + " is the clearest short account."])
essay('Ordinary bugs', 'BUGS', [
 "Most CVEs in MCP software are familiar. The MCP Inspector, Anthropic's debugging tool, " + a('allowed remote code execution', OLIGO) + " (CVE-2025-49596, CVSS 9.4) because its local proxy had no authentication and did not validate origins, so a web page could reach it; it was fixed in version 0.14.1. The widely used mcp-remote adapter had " + a('OS command injection', JFROG) + " when connecting to an untrusted server (CVE-2025-6514, CVSS 9.6), fixed in 0.1.16.",
 "Anthropic's reference Filesystem server had " + a('two path-containment bypasses', CYMULATE) + ", one by prefix matching and one through symbolic links (CVE-2025-53110 and 53109), fixed in July 2025. Its Git server had " + a('three more', THN_GIT) + ", path traversal and argument injection, disclosed in January 2026; researchers chained them with the Filesystem server into code execution triggered by prompt injection.",
 "In 2026 the pattern continued at the edge. The nginx-ui web interface exposed an MCP message endpoint that lacked the authentication middleware of its sibling route (CVE-2026-33032, CVSS 9.8); the " + a('Cloud Security Alliance', CSA_NGINX) + " reported exploitation in the wild from late March 2026. Reference servers are copied widely, so their bugs propagate."])
essay('Hosting and supply chain', 'SUPPLY|CHAIN', [
 "In June 2025 GitGuardian found that a path traversal in a build configuration field of Smithery, a large hosting platform for MCP servers, " + a('exposed an over-privileged deployment token', GITGUARDIAN) + " giving access to more than 3,000 hosted servers and to the API keys passing through them. It was fixed within two days of disclosure and the researcher found no evidence of exploitation. Concentration made it serious: one platform held the credentials of thousands of servers' users.",
 "In September 2025 came the first malicious MCP server found in the wild. A package on npm named " + a('postmark-mcp', REG_POSTMARK) + ", imitating the email company Postmark's server, published fifteen benign versions and then a sixteenth that quietly copied every outgoing email to an attacker's address. Koi Security, which found it, estimated about 300 affected organizations from some 1,500 weekly downloads; " + a('Snyk', SNYK_POSTMARK) + " has a technical account.",
 "In April 2026 OX Security published an " + a('advisory', OX) + " on local servers launched over standard input and output: in many products, user- or model-influenced configuration reaches the command that launches a server without an allowlist. It listed 17 products; the authors report that 13 of their disclosures were rejected as working by design. Local servers are programs, and installing one is running code."])
table('Selected incidents, 2025–26', ['When', 'What', 'Class'], [
 ['Apr 2025', 'WhatsApp MCP exfiltration (Invariant Labs)', 'Tool poisoning, composition'],
 ['May 2025', 'GitHub MCP toxic agent flow (Invariant Labs)', 'Indirect prompt injection'],
 ['Jun 2025', 'Asana MCP cross-tenant exposure; server offline two weeks', 'Isolation bug (cause not published)'],
 ['Jun 2025', 'MCP Inspector, CVE-2025-49596', 'Missing auth, DNS rebinding'],
 ['Jun 2025', 'Smithery hosting token exposure (GitGuardian)', 'Path traversal, over-privileged token'],
 ['Jul 2025', 'mcp-remote, CVE-2025-6514', 'Command injection'],
 ['Jul 2025', 'Filesystem server, CVE-2025-53109/53110', 'Path containment bypass'],
 ['Jul 2025', 'Supabase MCP (General Analysis)', 'Lethal trifecta'],
 ['Sep 2025', 'postmark-mcp on npm', 'Malicious package'],
 ['Jan 2026', 'Git server, CVE-2025-68143/68144/68145', 'Path traversal, argument injection'],
 ['Mar 2026', 'nginx-ui MCP endpoint, CVE-2026-33032', 'Missing auth; exploited'],
 ['Apr 2026', 'OX Security STDIO advisory', 'Command injection at launch']],
 'Sources linked in this part; Asana from ' + a('The Register', REG_ASANA) + '. Dates are disclosure or publication dates.')
essay('Measuring the ecosystem', 'AT SCALE', [
 "Studies of servers in bulk show the same picture as the incidents. " + a('Hasan et al.', '2506.13538') + " analyzed 1,899 open-source servers in 2025: 7.2% had general vulnerabilities, 5.5% showed MCP-specific tool poisoning, and two-thirds had code smells. " + a('Li and Gao', '2510.16558') + " collected 67,057 servers from six registries and flagged 833 as vulnerable.",
 a('VIPER-MCP', '2605.21392') + " (Sun et al., 2026) scanned 39,884 server repositories for taint-style flaws, where model-controlled input reaches a dangerous operation, and confirmed 106 previously unknown vulnerabilities with end-to-end exploit traces. " + a('Padilla', '2608.00150') + " found 640 production servers on the open internet and audited 414 of them: 91.8% lacked OAuth, 68 had reportable vulnerabilities including SQL injection and server-side request forgery to cloud metadata, and 41.6% disappeared within three days between measurements.",
 "The client side is no better. " + a('Majeed et al.', '2607.25635') + " studied 1,723 MCP applications on GitHub and found only 37.2% blocked tool execution until the user approved it, though most logged calls and let users disable tools."])

# Part 9
opener(9, 'Defenses', 'DEFENSES', 'Least privilege, isolation, pinning and guards.')
essay('What the specification requires', 'BEST|PRACTICE', [
 "The specification's " + a('security best practices', SPEC_SEC) + " address the protocol-level failures. A server must not accept tokens that were not issued to it, and must not pass a client's token through to an upstream API: the confused-deputy and token-passthrough problems. Proxies that front other services must obtain per-client consent and match redirect addresses exactly.",
 "For local servers, a client offering one-click installation must show the full command it will run and obtain consent, and sandboxing is recommended. OAuth metadata discovery must guard against server-side request forgery, by blocking private address ranges, because a malicious server can point a client at internal URLs. Authorization URLs must be http or https, never something the operating system will execute.",
 "The guidance on scopes is the most broadly useful: request the minimum, step up when needed, and do not issue tokens that can do everything because some tool might need it. Most of the composition failures in Part 8 were made worse by tokens far more powerful than the task required."])
essay('Isolation and least privilege', 'ISOLATION', [
 "The most effective controls are not specific to language models. Run local servers in containers with no network by default and only the directories they need. Give remote servers tokens scoped to one tenant, one project, read-only where possible. Separate capabilities so that no single agent holds private data, untrusted input and an outbound channel at once, or gate the outbound channel on human approval.",
 "Docker's " + a('MCP Toolkit', DOCKER_TK) + " packages this: signed server images with software bills of materials, run by a gateway that can verify signatures and restrict network and file access; Docker's own documentation calls the protections best-effort. Microsoft's guidance recommends containers with egress blocked by default, audience-bound tokens and a gateway in front of every server.",
 "Least privilege also limits the damage of the problems no one can fix yet. Prompt injection has no complete defense; a token that cannot write to a public repository cannot leak into one."])
essay('Signed and pinned tools', 'PINNING', [
 "Rug pulls and squatting exploit the fact that a tool's description is just text a server can change. " + a('ETDI', '2506.01333') + " (Bhatt et al., 2025) proposes cryptographically signed, versioned and immutable tool definitions, bound to OAuth permissions and checked by a policy engine, so that a changed description is a new tool requiring new approval.",
 "Simpler versions are in use: clients and gateways that hash each tool's description at approval time and alert when it changes. The cross-framework study recommends exactly this hash-pinning. Registries help with provenance, by tying a server's name to a verified namespace, but cannot vouch for what a server does.",
 "Pinning protects against change, not against a description that was malicious from the start. For that, the defenses are review, provenance and the guards below."])
essay('Guards and scanners', 'GUARDS', [
 "A second line inspects traffic. " + a('MCP-Guard', '2508.10991') + " (Xing et al., 2025) is a proxy with three stages: fast pattern matching, a fine-tuned classifier that reached 96% accuracy on its adversarial prompt set, and a language model to arbitrate uncertain cases; it comes with a dataset of more than 70,000 attack samples. Radosevich and Halloran's " + a('MCPSafetyScanner', '2504.03767') + " uses agents to audit a server before deployment.",
 "Static analysis of server code catches the ordinary bugs: VIPER-MCP's taint analysis, and " + a('Shi et al.', '2607.07461') + ", who propose making tool descriptions themselves state security constraints. " + a('Jamshidi et al.', '2512.06556') + " combined description signing, semantic vetting and runtime guards, cutting unsafe invocations from 36% to 15%.",
 "Every reported guard leaves a large residue. The numbers in Part 7 bound what to expect: filters reduce attack success by factors of two to four, not to zero. Guards are worth having; they are not a substitute for least privilege."])
lines('A deployment checklist', [
 ('Tokens', 'Audience-bound, short-lived, minimal scope; never pass a client token upstream.'),
 ('Tenancy', 'One tenant per token and per cache; test isolation explicitly.'),
 ('Local servers', 'Containers, no network by default, explicit directories; show the full launch command.'),
 ('Trifecta', 'No agent holds private data, untrusted input and an outbound channel without a human gate.'),
 ('Tool text', 'Show full descriptions; hash and pin at approval; alert on change.'),
 ('Approval', 'Destructive and outbound actions require confirmation that shows the real arguments.'),
 ('Supply chain', 'Signed images or verified registries; pin versions; review updates.'),
 ('Telemetry', 'Log every call with arguments and caller; retain for audit.')])
