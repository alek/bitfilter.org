#!/bin/bash
# One-time, run on the server as alek (no sudo): start the mailing-list service and keep it running.
# It adds one crontab line that restarts the service every five minutes if it has stopped, including after a reboot.
#   ssh alek@bitfilter.org bash bitfilter-list/setup-list-service.sh
set -euo pipefail
cd ~/bitfilter-list
pgrep -f "^/usr/local/bin/node list.js" > /dev/null || (nohup /usr/local/bin/node list.js >> list.log 2>&1 < /dev/null &)
LINE='*/5 * * * * pgrep -f "^/usr/local/bin/node list.js" > /dev/null || (cd ~/bitfilter-list && nohup /usr/local/bin/node list.js >> list.log 2>&1 < /dev/null &)'
( crontab -l 2>/dev/null | grep -v "bitfilter-list"; echo "$LINE" ) | crontab -
echo "List service running on 127.0.0.1:4191 and kept alive by cron."
