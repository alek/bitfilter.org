# Article 2.07: building and deploying MCP servers in practice, 2025 to November 2026.
import sys, os, importlib, html as H
sys.path.insert(0, os.path.dirname(__file__))
import helpers11 as h
importlib.reload(h)
from helpers11 import essay, image, table, lines, quote, shout, opener, sec, head, tex, texd, math
ROOT = '/Users/alek/apps/bitfilter-zine'

def a(text, ref):
    if ref.startswith('http') or ref.startswith('/'): url = ref
    elif ref.startswith('10.'): url = f'https://doi.org/{ref}'
    else: url = f'https://arxiv.org/abs/{ref}'
    return f'<a href="{url}">{text}</a>'
def code(t, src, note=''):
    n = f'<p class="k-note k-quiet" style="max-width:60ch">{note}</p>' if note else ''
    sec(t, f'{head(t)}<pre class="k-data z-end" style="white-space:pre;overflow-x:auto;font-size:clamp(12px,1.6vw,17px);line-height:1.55;margin:0">{H.escape(src)}</pre>{n}')
MCP = 'https://modelcontextprotocol.io'
BLOG = 'https://blog.modelcontextprotocol.io/posts'
INTRO = 'https://www.anthropic.com/news/model-context-protocol'
CH_0325 = MCP + '/specification/2025-03-26/changelog'
CH_0618 = MCP + '/specification/2025-06-18/changelog'
CH_1125 = MCP + '/specification/2025-11-25/changelog'
CH_2607 = MCP + '/specification/2026-07-28/changelog'
DEPRECATED = MCP + '/specification/2026-07-28/deprecated'
VERSIONING = MCP + '/docs/2026-07-28/learn/versioning'
ANNIV = BLOG + '/2025-11-25-first-mcp-anniversary/'
REL2607 = BLOG + '/2026-07-28/'
CYCLE = BLOG + '/mcp-release-cycle/'
GOV = BLOG + '/2025-07-31-governance-for-mcp/'
AAIF = BLOG + '/2025-12-09-mcp-joins-agentic-ai-foundation/'
SUMMIT = 'https://aaif.io/blog/mcp-is-now-enterprise-infrastructure-everything-that-happened-at-mcp-dev-summit-north-america-2026'
REGISTRY = BLOG + '/2025-09-08-mcp-registry-preview/'
REG_ABOUT = MCP + '/registry/about'
ROADMAP26 = BLOG + '/2026-mcp-roadmap/'
TRANSPORT = BLOG + '/2025-12-19-mcp-transport-future/'
ROADMAP_AUG = BLOG + '/mcp-roadmap/'
APPS = BLOG + '/2026-01-26-mcp-apps/'
DCR = BLOG + '/client_registration/'
EMA = BLOG + '/enterprise-managed-auth/'
AWS_STATELESS = 'https://aws.amazon.com/blogs/architecture/mcp-went-stateless-is-your-aws-mcp-server-deployment-well-architected/'
GH_STATELESS = 'https://github.blog/changelog/2026-07-23-github-mcp-server-supports-the-next-mcp-specification/'
CF_REMOTE = 'https://blog.cloudflare.com/remote-model-context-protocol-servers-mcp/'
CF_AGENT = 'https://developers.cloudflare.com/agents/model-context-protocol/apis/agent-api/'
VERCEL = 'https://vercel.com/docs/mcp/deploy-mcp-servers-to-vercel'
AGENTCORE = 'https://aws.amazon.com/blogs/machine-learning/how-agentcore-gateway-supports-the-mcp-2026-07-28-spec/'
CODEEXEC = 'https://www.anthropic.com/research/code-execution-with-mcp'
ADVTOOL = 'https://www.anthropic.com/research/advanced-tool-use'
CODEMODE = 'https://blog.cloudflare.com/code-mode/'
CODEMODE_MCP = 'https://blog.cloudflare.com/code-mode-mcp/'
CURSOR40 = 'https://forum.cursor.com/t/tools-limited-to-40-total/67976'
CURSOR_DYN = 'https://cursor.com/blog/dynamic-context-discovery'
GH_TOOLSETS = 'https://github.com/github/github-mcp-server/issues/275'
GOOGLE_DEC = 'https://cloud.google.com/blog/products/ai-machine-learning/announcing-official-mcp-support-for-google-services'
GOOGLE_NEXT = 'https://cloud.google.com/blog/products/ai-machine-learning/google-managed-mcp-servers-are-available-for-everyone'
OTEL = 'https://github.com/open-telemetry/semantic-conventions/blob/v1.39.0/docs/gen-ai/mcp.md'
INSPECTOR_ERAS = MCP + '/docs/draft/tools/inspector/protocol-eras'
GLAMA = 'https://glama.ai/mcp/servers'
PULSE = 'https://www.pulsemcp.com/servers'
MCPSO = 'https://mcp.so/'
APIFY = 'https://github.com/apify/mcp-client-capabilities'
ATLAS_LB = 'https://labs.scale.com/leaderboard/mcp_atlas'
ART23 = '/issues/1/articles/11/'
ART24 = '/issues/1/articles/12/'

essay('A note before we start', 'A NOTE', [
 "The Model Context Protocol, MCP, is a standard way for an AI application to use outside tools and data. A server exposes tools, such as “create issue” or “query database”, and an application connects to it and lets its model call them. Anthropic released it in November 2024; within a year OpenAI, Google and Microsoft had adopted it, and in December 2025 it was given to a foundation under the Linux Foundation.",
 "Writing a basic MCP server takes an afternoon. Running one in production has turned out to be hard in ways that the first tutorials did not mention: sessions that fight load balancers, tool definitions that eat the model's context, authorization flows few clients implemented, models that call the wrong tools, and a security model in which any text can be an instruction.",
 "This article surveys those problems and what is known about them, from the protocol's revisions, engineering blogs of companies that run MCP at scale, and about fifty research papers from 2025 and 2026: protocol evolution, state and scaling, context cost, tool design and agent performance, authorization, the threat model, incidents, defenses, and operations."],
 "Papers checked against arXiv; specification facts from the official changelogs. Company figures are their own claims. No servers were run or attacked for this article. Current to November 16, 2026.")

# Part 1
opener(1, 'What MCP is', 'WHAT|MCP IS', 'Hosts, clients, servers and three primitives.')
lines('Since 2024', [
 ('Nov 2024', 'Anthropic releases MCP with local servers over standard input and output.'),
 ('Mar 2025', 'Streamable HTTP and OAuth 2.1 for remote servers; OpenAI adopts MCP in its Agents SDK.'),
 ('Jun 2025', 'Structured output, elicitation, servers as OAuth resource servers.'),
 ('Sep 2025', 'Official MCP Registry in preview.'),
 ('Nov 2025', 'Client ID metadata, URL elicitation, experimental tasks; code execution and tool search to cut context.'),
 ('Dec 2025', 'MCP moves to the Agentic AI Foundation under the Linux Foundation.'),
 ('Jan 2026', 'MCP Apps, the first official extension.'),
 ('Jul 2026', 'Revision 2026-07-28: no sessions, no handshake, a stateless protocol.'),
 ('Nov 2026', 'A fixed six-month release cycle; next revision due March 2027.')])
essay('Hosts, clients and servers', 'ARCHI|TECTURE', [
 "An MCP host is the application the user works in: a chat app, an IDE, an agent framework. It runs one MCP client per server it connects to. A server is a separate program, local or remote, that offers capabilities. Messages are JSON-RPC 2.0: requests with an id and a method, responses, and notifications.",
 "Two transports carry them. A local server is launched by the host as a subprocess and speaks over standard input and output, so it runs with the user's privileges on the user's machine. A remote server is an HTTP endpoint; since March 2025 the standard is Streamable HTTP, a single endpoint that takes POSTs and can answer with a plain JSON response or a stream of server-sent events.",
 "The separation is the point of the protocol. A tool written once as a server works in every compliant host, which is what turned an Anthropic project into an industry standard. It is also the source of most of the difficulties in this article: the host does not control the server's code or text, and the server does not control which other servers share its agent."])
image('One host, many servers', 'arch', 480, 'Schematic. A large box on the left, the host, contains a model and several small client boxes. Each client connects by a line to a separate server box on the right: two local servers drawn close, and three remote servers further away across a dashed boundary.', 'threshold')
essay('Primitives', 'PRIMITIVES', [
 "Servers offer three primitives. Tools are functions the model may call, each with a name, a natural-language description and a JSON Schema for its arguments; since June 2025 they may also declare an output schema and return structured results. Resources are data the application can read, identified by URI. Prompts are templates the user can invoke.",
 "Clients originally offered three in return. Sampling let a server ask the host's model for a completion; roots told a server which directories or URIs it may work in; elicitation, added in June 2025, let a server ask the user for input mid-call. In practice tools dominated. A capability survey of 40 clients found " + a('sampling supported by only six', APIFY) + ", and the 2026-07-28 revision " + a('deprecated', DEPRECATED) + " sampling, roots and logging.",
 "Tool annotations, added in March 2025, let a server mark a tool as read-only or destructive. They are hints, not guarantees, and the specification says clients must not trust them from untrusted servers; but hosts use them to decide what needs confirmation."])
code('A tool call', '''→ {"jsonrpc": "2.0", "id": 1, "method": "tools/call",
   "params": {"name": "get_weather",
              "arguments": {"location": "New York"}}}

← {"jsonrpc": "2.0", "id": 1,
   "result": {"content": [{"type": "text",
                            "text": "Current weather in New York: 72°F, partly cloudy"}],
              "isError": false}}''', 'The shape of a call in the 2025 revisions of the specification. Since 2026-07-28 every request also carries its protocol version and client capabilities in params._meta, and every result has a resultType field, because there is no longer a handshake to establish them.')
essay('Why it spread', 'ADOPTION', [
 "Anthropic " + a('introduced MCP', INTRO) + " on November 25, 2024. OpenAI added it to its Agents SDK in March 2025, and Google and Microsoft followed: Google announced " + a('managed MCP servers', GOOGLE_DEC) + " for its cloud services in December 2025 and by " + a('April 2026', GOOGLE_NEXT) + " claimed more than 50, with every Google Cloud service “MCP-enabled by default”. Windows added native MCP support with a system registry of servers.",
 "On December 9, 2025 Anthropic " + a('donated MCP', AAIF) + " to the Agentic AI Foundation, a directed fund of the Linux Foundation co-founded with Block and OpenAI. The announcement claimed more than 97 million monthly SDK downloads and 10,000 active servers. At the foundation's " + a('North American summit', SUMMIT) + " in April 2026 the lead maintainer, David Soria Parra, put downloads above 110 million a month; Uber described more than 10,000 internal services exposed to agents.",
 "The reasons were practical. Every AI application needed integrations, and every integration was being written once per application. A shared protocol let tool vendors write one server, and let applications get the whole catalog. The costs of that bargain are the rest of this article."])

# Part 2
opener(2, 'A protocol in motion', 'MOVING|TARGET', 'Five revisions in twenty months.')
table('The revisions', ['Revision', 'Main changes'], [
 ['2024-11-05', 'Initial release: stdio and HTTP with server-sent events; tools, resources, prompts, sampling, roots'],
 ['2025-03-26', 'Streamable HTTP; OAuth 2.1 authorization; JSON-RPC batching; tool annotations; audio'],
 ['2025-06-18', 'Batching removed; structured tool output; elicitation; servers as OAuth resource servers; resource indicators required'],
 ['2025-11-25', 'Client ID metadata documents; URL elicitation; sampling with tools; experimental tasks; icons; extensions; OIDC discovery'],
 ['2026-07-28', 'Sessions and initialize handshake removed; server/discover; multi-round-trip requests; tasks as an extension; roots, sampling, logging and DCR deprecated']],
 'From the official changelogs: ' + a('2025-03-26', CH_0325) + ', ' + a('2025-06-18', CH_0618) + ', ' + a('2025-11-25', CH_1125) + ', ' + a('2026-07-28', CH_2607) + '. A revision\'s name is the date of its last backwards-incompatible change.')
essay('2025: going remote', 'REMOTE', [
 "The first release assumed local servers. Remote servers used two HTTP endpoints, one for a long-lived event stream and one for posting messages, an awkward fit for ordinary web infrastructure. The " + a('March 2025 revision', CH_0325) + " replaced it with Streamable HTTP and added an authorization framework based on OAuth 2.1.",
 "Churn followed. JSON-RPC batching, added in March, was " + a('removed in June', CH_0618) + " after one revision. The June revision reclassified MCP servers as OAuth resource servers, required clients to send resource indicators so tokens are bound to one server, added a protocol-version header on every HTTP request, and introduced structured output and elicitation.",
 "Server authors had to track a moving target, and clients lagged. A server that used elicitation or structured output had to degrade gracefully for clients that did not support them, and many hosts implemented authorization only partly or late."])
essay('November 2025', 'ANNIVER|SARY', [
 "The " + a('anniversary revision', ANNIV) + " of November 25, 2025 was backward compatible but broad. It recommended client ID metadata documents over dynamic client registration, added URL-mode elicitation so servers could send users to a web page for sensitive steps such as payment or OAuth to a third party, allowed sampling requests to include tools, and introduced experimental tasks for long-running operations.",
 "It also formalized governance: a " + a('maintainer structure', GOV) + " announced in July, specification enhancement proposals (SEPs) modeled on Python's PEPs, working groups, and tiers for SDKs. And it introduced extensions, a way to add capabilities outside the core. The first official one, " + a('MCP Apps', APPS) + ", let servers return interactive interfaces rendered by the host, in January 2026.",
 "Input validation errors became tool execution errors returned to the model rather than protocol errors, so that a model passing a bad argument sees the error and can correct itself. Small changes like this one were driven by experience with real agents."])
essay('Going stateless', 'STATELESS', [
 "The " + a('2026-07-28 revision', REL2607) + " was the largest break. It removed protocol-level sessions and the Mcp-Session-Id header, and removed the initialize handshake: each request now carries its protocol version, capabilities and client information in its own metadata, and servers must implement a new server/discover method. The long-lived GET stream was replaced by a single subscriptions/listen stream, and resumable streams were dropped; a client whose stream breaks simply reissues the request.",
 "Server-initiated requests went too. Instead of a server sending an elicitation or sampling request back to the client mid-call, a multi-round-trip request returns a result marked “input required”, and the client retries the call with the user's answers attached. Tasks moved out of the core into an extension. Roots, sampling, logging and dynamic client registration were " + a('deprecated', DEPRECATED) + ", with at least twelve months before removal.",
 "Application state did not disappear; it moved. Where a server needs continuity, it mints an explicit handle and returns it, and the model passes the handle back as a tool argument. That makes state visible and portable across server instances, at the cost of migration for every server that relied on the session."])
essay('Governance and cadence', 'CADENCE', [
 "The protocol's governance has changed as much as its content. SEPs moved into pull requests in November 2025; the " + a('2026 roadmap', ROADMAP26) + " of March delegated acceptance of proposals to working groups and named four priorities: transport scalability, agent communication, governance and enterprise readiness. The first two largely shipped in July.",
 "In November 2026 the maintainers " + a('fixed a release cycle', CYCLE) + ": a new revision every six months, on the last Tuesday of March and September, with a soft freeze two and a half months before and a hard freeze one month before. The next is due on March 30, 2027.",
 "A " + a('versioning rule', VERSIONING) + " and a deprecation policy of at least twelve months give server authors something to plan against. Before them, a server written in spring 2025 had seen batching come and go, its transport replaced, its authorization model reclassified and its session removed within sixteen months."])

# Part 3
opener(3, 'State and scale', 'STATE AND|SCALE', 'Sessions, load balancers and serverless.')
essay('Sessions against load balancers', 'STICKY', [
 "Under Streamable HTTP in 2025, a server issued an Mcp-Session-Id at initialization, and later requests carried it. The session usually lived in one server instance's memory, so every request from a client had to reach the same instance. The maintainers' " + a('transport post', TRANSPORT) + " of December 2025 named the result: “Stateful connections force ‘sticky’ routing”, and load balancers and gateways “must parse full JSON-RPC payloads to route traffic”.",
 "Teams worked around it with sticky sessions, which concentrate load and break when an instance dies, or by moving session state into a shared store such as Redis or DynamoDB, which adds a write at initialization and a read on every call. Long-lived event streams held connections open, which fits poorly with platforms that bill or time out by request.",
 "The " + a('2026 roadmap', ROADMAP26) + " put it in one line: “Stateful sessions fight with load balancers.” The July revision's removal of sessions was the answer."])
image('Sticky and stateless', 'scale', 480, 'Schematic. Left: clients connected through a load balancer to server instances, each client pinned by a bright line to one instance holding its session, with a shared store beneath. Right: the same clients and instances with requests spread evenly and no store, each request self-contained.', 'threshold')
essay('Serverless limits', 'SERVER|LESS', [
 "Serverless platforms were natural homes for MCP servers, and early versions fought them. Cloudflare's " + a('2025 launch', CF_REMOTE) + " gave each client session its own Durable Object, a stateful actor with its own storage; its documentation now marks that " + a('McpAgent class deprecated', CF_AGENT) + " in favor of a stateless handler. Vercel's " + a('handler', VERCEL) + " needed Redis for event streams in its first version and dropped both in its second.",
 "Time limits remain. A tool call that runs inside a function is capped by the function's maximum duration, 300 seconds by default on Vercel and up to 800 on paid plans. Long work has to become a task: return a handle at once, and let the client poll a status tool or the tasks extension. Platforms that buffer responses, such as functions behind some API gateways, cannot stream partial results at all.",
 "Statelessness fits these platforms well. AWS's " + a('architecture guidance', AWS_STATELESS) + " after the July revision calls Lambda “a natural fit” and recommends round-robin load balancing, idempotent tools, because a broken stream now means a retry, and logging the protocol version of every request."])
essay('Migrating', 'MIGRATION', [
 "GitHub moved its remote server to the new revision before it was final. Its " + a('changelog', GH_STATELESS) + " reports that it “removed its Redis sessions, eliminating database writes on initialize and reads on every call”, and that “the new stateless core means MCP deployments are now easy to scale.”",
 "Most operators cannot switch at once. Older clients still send the handshake and expect sessions, so AWS advises keeping stickiness and the session store until no pre-July clients remain. Amazon's " + a('AgentCore Gateway', AGENTCORE) + " serves several protocol versions side by side and defaults requests without a version header to 2025-03-26.",
 "Tooling had to adapt too. The MCP Inspector, the reference debugging tool, now treats the " + a('protocol era', INSPECTOR_ERAS) + " as a per-server setting and defaults to the legacy one, because a discovery probe stalls against older local servers that do not answer it."])
table('Before and after 2026-07-28', ['Concern', '2025 revisions', '2026-07-28'], [
 ['Connection setup', 'initialize / initialized handshake', 'None; version and capabilities in each request'],
 ['State', 'Mcp-Session-Id, held by one instance', 'Explicit handles passed as tool arguments'],
 ['Routing', 'Sticky sessions or shared store', 'Any instance; headers name method and tool'],
 ['Server → client', 'Elicitation, sampling, roots requests', 'Multi-round-trip: result says input required'],
 ['Broken stream', 'Resume with Last-Event-ID', 'Client reissues the request'],
 ['Long work', 'Experimental tasks in core', 'Tasks extension; poll with tasks/get'],
 ['Discovery', 'From the handshake', 'server/discover; caching hints on lists']],
 'From the 2025-11-25 and 2026-07-28 changelogs and the AWS and GitHub posts cited in this part.')

# Part 4
opener(4, 'Context cost', 'CONTEXT|COST', 'Tool definitions are paid for on every turn.')
essay('Tools eat the context window', 'TOKENS', [
 "Hosts traditionally list every connected tool's name, description and schema in the model's context before the conversation starts. With a few servers that is thousands of tokens; with many it is a large fraction of the window. Anthropic's " + a('advanced tool use', ADVTOOL) + " post measured a typical set: GitHub's 35 tools at about 26,000 tokens, Slack's 11 at about 21,000, and a total of “58 tools consuming approximately 55K tokens before the conversation even starts”. It reported seeing 134,000 tokens of definitions before optimization.",
 "Clients imposed limits. Cursor " + a('sent only the first 40 tools', CURSOR40) + " to its agent in 2025; VS Code capped a request at 128 tools. Server authors responded by splitting servers into toolsets the user enables, which pushes the problem onto configuration. PayPal reported in " + a('2026', '2608.23992') + " that tool schemas in its enterprise gateway took 140,000 tokens, 70% of the window, before it changed approach.",
 "Context cost is not only money. Large tool lists degrade selection: models pick the wrong tool more often when many similar ones are listed, which ties this part to the next."])
image('Tokens before the first message', 'tokens', 480, 'Bars for the token cost of tool definitions of five popular servers as measured by Anthropic in November 2025, from left: GitHub (about 26,000 tokens), Slack (21,000), Sentry (3,000), Grafana (3,000) and Splunk (2,000). The two largest dwarf the rest.', 'threshold')
essay('Search instead of listing', 'TOOL|SEARCH', [
 "The first remedy is to retrieve tools rather than list them. " + a('RAG-MCP', '2505.03275') + " (Gan and Sun, 2025) embedded tool descriptions and retrieved the relevant ones per query, cutting prompt tokens by more than half and raising selection accuracy from 13.62% to 43.13% on its benchmark. " + a('MCP-Zero', '2506.01056') + " let the model request tools actively, with a 98% token reduction on one benchmark; " + a('ScaleMCP', '2505.06416') + " tested retrieval over 5,000 servers.",
 "Anthropic's Tool Search tool, in its " + a('advanced tool use', ADVTOOL) + " release of November 2025, defers definitions until the model searches for them. Anthropic reports about 8,700 tokens instead of 77,000, and higher accuracy on its MCP evaluations: Claude Opus 4 from 49% to 74%, Opus 4.5 from 79.5% to 88.1%. Cursor's " + a('dynamic context discovery', CURSOR_DYN) + " sends only tool names and reports 46.9% fewer agent tokens in runs using MCP tools.",
 "Search moved discovery into clients and model APIs, and servers adjusted. GitHub's maintainers " + a('removed dynamic toolsets', GH_TOOLSETS) + " from their server in May 2026 because discovery had moved elsewhere. The specification's July revision made tool lists deterministic, to help prompt caching, and added cache lifetimes."])
essay('Code instead of calls', 'CODE|MODE', [
 "The second remedy is to let the model write code against the tools. Cloudflare's " + a('Code Mode', CODEMODE) + " (September 2025) converts MCP tools into a TypeScript API and runs the model's code in an isolated sandbox. Anthropic's " + a('code execution with MCP', CODEEXEC) + " (November 2025) presents servers as files the model explores on demand, and reports one workflow falling from 150,000 tokens to 2,000, a saving of 98.7%.",
 "Code helps twice. Definitions are loaded only when needed, and intermediate results stay in the sandbox instead of passing through the model: a long transcript copied from one service to another need never enter the context. Cloudflare later served its whole API, more than 2,500 endpoints, through " + a('two tools', CODEMODE_MCP) + ", search and execute, in about 1,000 tokens.",
 "The cost is a sandbox. Running model-written code needs isolation, resource limits and monitoring, which Anthropic's post lists as the trade-off. It also changes the security picture: an injected instruction can now produce code rather than a single tool call."])
table('Approaches to context cost', ['Approach', 'Where', 'Reported effect'], [
 ['Toolsets', 'Server configuration', 'Fewer tools; user must choose'],
 ['Retrieval (RAG-MCP)', 'Client or gateway', 'Over 50% fewer prompt tokens; better selection'],
 ['Tool Search (Anthropic)', 'Model API', '~77K → ~8.7K tokens; higher accuracy'],
 ['Names only (Cursor)', 'Client', '46.9% fewer agent tokens'],
 ['Code execution (Anthropic)', 'Sandbox', '150K → 2K tokens on one workflow'],
 ['Search + execute (Cloudflare)', 'Server design', '2,500+ endpoints in ~1K tokens'],
 ['Meta-tool gateway (PayPal)', 'Gateway', '140K → 1.3K tokens of schemas']],
 'Figures are from the cited papers and company posts and are not comparable across rows.')

exec(open(f'{ROOT}/scripts/gen31c.py').read())
