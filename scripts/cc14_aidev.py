# Article 0.14, our test: Claude Code pull requests in AIDev v5 (hao-li/AIDev on Hugging Face, cutoff March 31, 2026).
# Run with a Python that has duckdb, from a folder holding data/: all_light.parquet (light columns of
# all_pull_request), pull_request.parquet, pr_commits.parquet, pr_reviews.parquet, files_by_pr.parquet
# (per-PR aggregate of pr_commit_details). Writes scripts/cc_aidev.json.
import duckdb, json, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else 'cc_aidev.json'
c = duckdb.connect()
c.sql("create view A as select * from 'data/all_light.parquet'")
c.sql("create view P as select * from 'data/pull_request.parquet'")
c.sql("create view C as select * from 'data/pr_commits.parquet'")
c.sql("create view R as select * from 'data/pr_reviews.parquet'")
c.sql("create view F as select * from 'data/files_by_pr.parquet'")
q = lambda s: c.sql(s).fetchall()
out = {}

out['all'] = {a: dict(n=n, merged=m, open=o) for a, n, m, o in q(
    "select agent, count(*), avg((merged_at is not null)::int), avg((state='open')::int) from A group by 1")}
out['all_total'] = q("select count(*), count(distinct repo_url) from A")[0]
out['months'] = [dict(mo=mo, cc=cc, codex=cx, copilot=cp, other=ot) for mo, cc, cx, cp, ot in q("""
 select substr(created_at,1,7) mo, count(*) filter (where agent='Claude_Code'), count(*) filter (where agent='OpenAI_Codex'),
 count(*) filter (where agent='Copilot'), count(*) filter (where agent not in ('Claude_Code','OpenAI_Codex','Copilot'))
 from A where created_at >= '2025-01' group by 1 order by 1""")]
out['cc_merge_by_month'] = q("""select substr(created_at,1,7), count(*), avg((merged_at is not null)::int) from A
 where agent='Claude_Code' and created_at >= '2025-03' group by 1 order by 1""")

# Curated subset: repositories with more than 100 stars.
c.sql("""create view PX as select P.*, coalesce(r.h,0) h, coalesce(r.ch,0) ch, coalesce(r.b,0) b, coalesce(r.cb,0) cb,
 F.files, F.adds, F.dels, F.tests, F.ctx, F.dotclaude, F.docs, k.k commits
 from P left join (select pr_id, count(*) filter (where user_type='User') h, count(*) filter (where state='CHANGES_REQUESTED') ch,
   count(*) filter (where user_type='Bot') b, count(*) filter (where "user"='claude[bot]') cb from R group by 1) r on r.pr_id=P.id
 left join F on F.pr_id=P.id left join (select pr_id, count(*) k from C group by 1) k on k.pr_id=P.id""")
cur = {}
for row in q("""select agent, count(*), avg((merged_at is not null)::int), avg((state='closed' and merged_at is null)::int),
  median(date_diff('minute', created_at::timestamp, merged_at::timestamp)) filter (where merged_at is not null),
  avg((h>0)::int), avg((ch>0)::int), avg((b>0)::int), median(commits), median(files), median(adds), median(dels),
  avg(tests), avg(ctx), avg(dotclaude), avg(docs), count(files),
  avg((body ilike '%Generated with [Claude Code]%')::int), avg((body ilike '%## Summary%')::int), avg((body ilike '%Test plan%')::int),
  median(length(body)), avg((cb>0)::int)
  from PX group by 1"""):
    k = ['n', 'merged', 'rejected', 'merge_min', 'human_rev', 'changes_req', 'bot_rev', 'commits', 'files', 'adds', 'dels',
         'tests', 'ctx', 'dotclaude', 'docs', 'with_files', 'sig', 'summary', 'testplan', 'body_len', 'claude_bot']
    cur[row[0]] = dict(zip(k, row[1:]))
out['curated'] = cur
out['curated_repos'] = q("select count(distinct repo_url) from P")[0][0]

# Merge rate by size (lines added + deleted), Claude Code vs the rest.
out['by_size'] = q("""select case when adds+dels <= 10 then 'a ≤10' when adds+dels <= 100 then 'b 11–100' when adds+dels <= 1000 then 'c 101–1,000'
  else 'd >1,000' end s, agent='Claude_Code' cc, count(*), avg((merged_at is not null)::int) from PX where adds is not null group by 1,2 order by 1,2""")
# Tests touched vs merged, Claude Code only.
out['cc_tests_merge'] = q("select tests, count(*), avg((merged_at is not null)::int) from PX where agent='Claude_Code' and tests is not null group by 1")
out['cc_human_merge'] = q("select h>0, count(*), avg((merged_at is not null)::int) from PX where agent='Claude_Code' group by 1")

# Which model co-signs the commits: the Co-Authored-By trailer, by month of the PR.
c.sql("""create view M as select substr(P.created_at,1,7) mo, regexp_extract(C.message, 'Co-Authored-By: (Claude[^<]*)<', 1) m
 from C join P on C.pr_id=P.id where P.agent='Claude_Code'""")
fam = """case when m='' or m is null then 'none' when m ilike '%opus%' then 'Opus' when m ilike '%sonnet%' then 'Sonnet'
 when m ilike '%haiku%' then 'Haiku' else 'Claude' end"""
out['models_by_month'] = q(f"select mo, {fam} f, count(*) from M group by 1,2 order by 1,2")
out['models_top'] = q("select m, count(*) n from M where m<>'' group by 1 order by n desc limit 15")
out['commits_cc'] = q("select count(*), avg((message ilike '%Co-Authored-By: Claude%')::int), avg((message ilike '%Generated with [Claude Code]%')::int) from C join P on C.pr_id=P.id where P.agent='Claude_Code'")[0]
json.dump(out, open(OUT, 'w'), indent=1, default=str)
print(json.dumps(out, indent=1, default=str)[:6000])
