#!/bin/bash
# Publishes bitfilter.org. Production (since December 17, 2026) is a git clone of
# github.com/alek/bitfilter.org at claw@45.55.206.69:~/bitfilter.org, served by the systemd unit
# `bitfilter` (node scripts/serve.js on 127.0.0.1:4190) behind nginx with TLS.
# So deploying = build, commit, push to GitHub, then fast-forward the server's clone.
# Only commit finished articles: drafts in progress must stay out of the commit.
set -euo pipefail
cd "$(dirname "$0")/.."
HOST=${BITFILTER_HOST:-claw@45.55.206.69}
[ -d node_modules/esbuild ] || npm install --silent
node scripts/build.mjs
# Untracked files (drafts being written) are fine; changes to tracked files must be committed first.
if [ -n "$(git status --porcelain --untracked-files=no)" ]; then
  echo "Uncommitted changes to tracked files; commit them before deploying:" >&2
  git status --short --untracked-files=no >&2
  exit 1
fi
git push -q origin main
# The PDF edition (pdf/src/build.py) is too big for git, so it is copied straight to the server, when it changed.
if [ -f pdf/bitfilter.pdf ]; then
  ssh "$HOST" 'mkdir -p ~/bitfilter.org/pdf'
  rsync -t pdf/bitfilter.pdf "$HOST:bitfilter.org/pdf/bitfilter.pdf"
fi
before=$(ssh "$HOST" 'cd ~/bitfilter.org && git rev-parse HEAD')
ssh "$HOST" 'cd ~/bitfilter.org && git pull -q --ff-only origin main'
# The search index is generated, not committed: rebuild it on the server (the model downloads once, then is reused).
ssh "$HOST" 'cd ~/bitfilter.org && node scripts/search-model.mjs && node --input-type=module -e "import { buildSearchIndex } from \"./scripts/search.mjs\"; console.log(\"search index:\", buildSearchIndex(process.cwd()))"'
# Pages and the search index are read from disk; only a change to the server or search code needs a restart.
# systemd (Restart=always) brings the service back within a few seconds.
if ! ssh "$HOST" "cd ~/bitfilter.org && git diff --quiet $before HEAD -- scripts/serve.js scripts/search.mjs"; then
  ssh "$HOST" 'pkill -u "$USER" -f "^/usr/bin/node scripts/serve.js" || true'
  sleep 5
fi
curl -fsS -o /dev/null https://bitfilter.org/ && echo "Published to https://bitfilter.org"
