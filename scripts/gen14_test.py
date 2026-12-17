# Part 9 of article 1.02, executed inside gen14.py (uses AD and the helpers there).
cc = CUR['Claude_Code']; cx = CUR['OpenAI_Codex']; cp = CUR['Copilot']
mo = {m['mo']: m for m in AD['months']}
tot = lambda m: m['cc'] + m['codex'] + m['copilot'] + m['other']
mar, feb, jun = mo['2026-03'], mo['2026-02'], mo['2025-06']
mm = {}
for m_, f, n in AD['models_by_month']: mm.setdefault(m_, {})[f] = n
def share(m_, f): return mm[m_].get(f, 0) / sum(mm[m_].values())
named = lambda m_: 1 - share(m_, 'none')
hr = {bool(k): (n, r) for k, n, r in AD['cc_human_merge']}
ts = {k: (n, r) for k, n, r in AD['cc_tests_merge']}
bs = {}
for s, c, n, r in AD['by_size']: bs.setdefault(s, {})[c] = r
OTH = ['Copilot', 'Cursor', 'Devin', 'Google_Jules']
opener(9, 'Our test', 'OUR|TEST', '7.7 million agent pull requests, counted.')
essay('What we did', 'METHOD', [
 'The papers in Part 7 mostly used early, small versions of the AIDev dataset. We wanted the latest one and some questions they did not ask: when Claude Code overtook the others, which models its users actually run, and whether its pull requests look different. ' + a('AIDev', AIDEV) + ' version 5, released by Hao Li, Haoxiang Zhang and Ahmed Hassan at Queen\'s University under a CC BY license, lists ' + n0(AD['all_total'][0]) + ' pull requests opened by six agents in ' + n0(AD['all_total'][1]) + ' repositories up to March 31, 2026. Claude Code pull requests are identified by the signature it adds to their descriptions.',
 'For detail it offers a curated subset: ' + n0(sum(v['n'] for v in CUR.values())) + ' pull requests in ' + n0(AD['curated_repos']) + ' repositories with more than 100 stars, with their commits, reviews and changed files. We read the light columns of the full table and the curated tables with DuckDB on a laptop, without downloading all 22 GB, and aggregated the 12 million changed-file records by pull request. The script is published with the article. All numbers below are ours unless a paper is named.'])
image('Pull requests per month', 'months', 300, f'Agent pull requests opened per month in AIDev v5, February 2025 to March 2026, stacked: Claude Code (bright, bottom), Codex, Copilot, and the other three agents (dimmer, top). Dashed lines every 250,000. In March 2026 Claude Code opened {n0(mar["cc"])} of {n0(tot(mar))}.', 'bayer4')
essay('The overtaking', 'OVER|TAKE', [
 f'Codex dominated the dataset from its launch in May 2025, because its cloud version is built around opening pull requests. In June 2025 Claude Code accounted for {n0(jun["cc"])} of {n0(tot(jun))} agent pull requests, {pc(jun["cc"] / tot(jun))}. Its growth was slow through the autumn and then steep: it nearly doubled every month from December to March, and in March 2026 opened {n0(mar["cc"])}, {pc(mar["cc"] / tot(mar))} of the month, overtaking Codex ({n0(mar["codex"])}) for the first time.',
 'Remember what this measures. Pull requests are only the visible part of Claude Code\'s output: the census in Part 1 estimated that most of its users never open one. The curve says at least as much about how people use it, increasingly as a pull-request author in GitHub Actions and the cloud, as about how many use it.'])
table('Pull requests by agent', ['Agent', 'All PRs', 'Merged', 'Starred repos', 'Merged there', 'Closed unmerged'],
 [[k.replace('_', ' ').replace('OpenAI ', ''), n0(ALL[k]['n']), pc(ALL[k]['merged']), n0(CUR[k]['n']), pc(CUR[k]['merged']), pc(CUR[k]['rejected'])] for k in ['Claude_Code', 'OpenAI_Codex'] + OTH],
 'All PRs: AIDev v5, everything to March 31, 2026. Starred repos: the curated subset, repositories with more than 100 stars. Still-open pull requests are counted in neither merged nor closed.')
essay('Who merges', 'MERGE', [
 f'Across all repositories {pc(ALL["Claude_Code"]["merged"])} of Claude Code pull requests were merged, the highest rate of any agent. In repositories with more than 100 stars the rate falls to {pc(cc["merged"])}. The gap is the self-merge effect: in a personal project the same person asks for the change and accepts it. Codex shows it most sharply: its median pull request in starred repositories is merged {cx["merge_min"]:.0f} minutes after it is opened, against {cc["merge_min"]:.0f} for Claude Code and {cp["merge_min"]:.0f} for Copilot.',
 f'Review tells the same story. Only {pc(cc["human_rev"])} of Claude Code pull requests in starred repositories received a review from a human account, and {pc1(cc["changes_req"])} a request for changes. Copilot\'s were reviewed by humans {pc(cp["human_rev"])} of the time, because Copilot opens pull requests for someone else to accept; Codex\'s only {pc(cx["human_rev"])}. Claude Code pull requests that did get a human review were merged more often, {pc(hr[True][1])} against {pc(hr[False][1])}, which says more about which pull requests get attention than about the effect of review.',
 f'Bots review almost as much as people. {pc(cc["bot_rev"])} of Claude Code pull requests had a review from a bot account, most often Copilot\'s reviewer or CodeRabbit; Anthropic\'s own claude[bot] reviewed {pc1(cc["claude_bot"])}.'])
table('What the pull requests contain', ['', 'Claude Code', 'Codex', 'Copilot', 'Other three'], [
 ['Median commits', f'{cc["commits"]:.0f}', f'{cx["commits"]:.0f}', f'{cp["commits"]:.0f}', '1–2'],
 ['Median files changed', f'{cc["files"]:.0f}', f'{cx["files"]:.0f}', f'{cp["files"]:.0f}', '3–4'],
 ['Median lines added', f'{cc["adds"]:.0f}', f'{cx["adds"]:.0f}', f'{cp["adds"]:.0f}', '85–128'],
 ['Touch a test file', pc(cc['tests']), pc(cx['tests']), pc(cp['tests']), '34–35%'],
 ['Touch CLAUDE.md or AGENTS.md', pc1(cc['ctx']), pc1(cx['ctx']), pc1(cp['ctx']), '1.0–4.7%'],
 ['Touch .claude/', pc1(cc['dotclaude']), pc1(cx['dotclaude']), pc1(cp['dotclaude']), '0.1–1.0%'],
 ['Description has a Summary heading', pc(cc['summary']), pc(cx['summary']), pc(cp['summary']), '1–36%'],
 ['Description has a Test plan', pc(cc['testplan']), pc1(cx['testplan']), pc1(cp['testplan']), '0–15%']],
 'Curated subset, repositories with more than 100 stars. Files and lines from the commit details, summed per pull request. Test files: names in test or spec directories, or with test or spec in the file name.')
essay('A house style', 'STYLE', [
 f'Claude Code pull requests are larger than the others\' (median {cc["adds"]:.0f} lines added, against {cx["adds"]:.0f} for Codex) and touch a test file in {pc(cc["tests"])} of cases, about as often as Copilot\'s and less than Codex\'s ({pc(cx["tests"])}). They also have a recognizable shape: {pc(cc["summary"])} have a Summary heading and {pc(cc["testplan"])} a Test plan, the template Claude Code\'s pull-request instructions ask for. A fingerprinting study told the six agents apart with an F1 score of 97%, though for Claude Code it leaned on the code rather than the description.',
 f'They edit their own instructions more than other agents do. {pc1(cc["ctx"])} of Claude Code pull requests change a CLAUDE.md or AGENTS.md file and {pc1(cc["dotclaude"])} something in a .claude directory, well above any other agent. That fits the studies in Part 3 of instruction files that grow commit by commit, often by the agent\'s own hand.',
 f'Larger changes are merged less often for every agent, but Claude Code holds up better as they grow. For changes of 11 to 100 lines its merge rate is {pc(bs["b 11–100"][True])} against {pc(bs["b 11–100"][False])} for the other agents together; for 101 to 1,000 lines, {pc(bs["c 101–1,000"][True])} against {pc(bs["c 101–1,000"][False])}. Pull requests that touch tests were merged slightly less often, {pc(ts[1][1])} against {pc(ts[0][1])}, probably because they are larger.'])
image('Merge rate by size', 'size', 300, f'Share merged in repositories with over 100 stars, by lines added plus deleted: up to 10, 11 to 100, 101 to 1,000, over 1,000 (left to right). Outline: the other five agents together. Bright: Claude Code. Dashed lines every 20%.', 'bayer4')
image('Which model wrote it', 'models', 300, f'Commits in Claude Code pull requests in starred repositories, by month, by what their Co-Authored-By line names. Bottom to top: no Claude trailer (dark), the generic “Claude” (outline), Opus (bright), Sonnet, Haiku. The trailer began naming the model in December 2025.', 'bayer4')
essay('Which model', 'MODEL', [
 f'Claude Code adds a Co-Authored-By line to the commits it makes. Until late 2025 it said only “Claude”; in December 2025 it began naming the model. That makes the commits an unusual record of which models people actually use. Of {n0(AD["commits_cc"][0])} commits in Claude Code pull requests in starred repositories, {pc(AD["commits_cc"][1])} carry the trailer; the rest were made by people, by other tools, or by users who turned it off.',
 f'Once the model is named, Opus dominates. In March 2026 {pc(share("2026-03", "Opus") / named("2026-03"))} of commits with a trailer named an Opus model, {pc(share("2026-03", "Sonnet") / named("2026-03"))} a Sonnet and under 1% Haiku, the cheapest. The most common single name is Opus 4.6, released in February 2026, followed by Opus 4.5. About 88,000 name a one-million-token context variant.',
 'This is a selection of a selection: commits by users who kept the default trailer, in pull requests in popular repositories. It may not represent all users. But it is direct evidence of what wrote the code, which surveys and press releases are not.'])
table('Most common trailers', ['Co-Authored-By', 'Commits'], [[H.escape(m.strip()), n0(n)] for m, n in AD['models_top'][:10]],
 'Commits in Claude Code pull requests in AIDev v5\'s curated subset. “Claude” alone is the format before December 2025.')
essay('What we saw', 'WHAT|WE|SAW', [
 'Three things stand out. First, Claude Code\'s pull requests are a growing, recognizable genre: a summary, a test plan, a signature, larger than other agents\' changes, and more often touching the agent\'s own instruction files. Second, most of them are never looked at by another person: in popular repositories, under a third get a human review, and the high merge rates in the full dataset are mostly people accepting their own agent\'s work. Third, the users who leave a trace mostly run the largest, most expensive model.',
 'What the data cannot say is whether any of this code is good. Merge is a decision by one person, often the person who asked for the change. The studies of churn, complexity and later fixes in Part 7 disagree with each other. And everything here is filtered by a signature that anyone can remove.'])
