#!/bin/bash
# Publishes this folder to bitfilter.org. Needs scripts/setup-server.sh to have run once on the server.
set -euo pipefail
cd "$(dirname "$0")/.."
[ -d node_modules/esbuild ] || npm install --silent
node scripts/build.mjs
rsync -az --delete --exclude _blank --exclude scripts --exclude README.md --exclude package.json --exclude package-lock.json --exclude node_modules --exclude server --exclude '*.mp4' \
  --exclude bft/CLAUDE.md --exclude bft/index.html --exclude bft/STYLE.md \
  ./ alek@bitfilter.org:/usr/share/nginx/bitfilter.org/
# The mailing-list service lives outside the web root; its data folder is never overwritten.
rsync -az --exclude data server/ alek@bitfilter.org:bitfilter-list/
# Restart the list service if it is running, so it picks up new code. scripts/setup-list-service.sh starts it the first time.
ssh alek@bitfilter.org 'pgrep -f "^/usr/local/bin/node list.js" > /dev/null && pkill -f "^/usr/local/bin/node list.js" && cd ~/bitfilter-list && (nohup /usr/local/bin/node list.js >> list.log 2>&1 < /dev/null &) ; true'
echo "Published to https://bitfilter.org"
