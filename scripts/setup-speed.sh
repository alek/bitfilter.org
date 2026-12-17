#!/bin/bash
# Speeds up bitfilter.org: compresses scripts and SVG too, and lets browsers keep files instead of re-checking them.
#   dist/       bundles named by content hash, so they never change: kept for a year
#   bft/fonts/  kept for 30 days
#   images      kept for a day
# Pages themselves are still checked on every visit, so new articles show at once.
# Only touches the bitfilter.org site. Run on the server as root:  sudo bash setup-speed.sh
# Safe to run again. If nginx rejects the result, the old config is put back and nothing changes.
set -euo pipefail
CONF=/etc/nginx/sites-available/bitfilter.org
if grep -q "bitfilter-speed" "$CONF"; then echo "Already set up."; exit 0; fi
cp "$CONF" "$CONF.before-speed"
python3 - "$CONF" <<'PY'
import sys
path = sys.argv[1]
s = open(path).read()
s = s.replace("    gzip_types text/css application/javascript application/json;",
              "    gzip_types text/css application/javascript application/x-javascript text/javascript application/json image/svg+xml;\n    gzip_vary on;", 1)
block = """    location / {
        try_files $uri $uri/ =404;
    }
"""
extra = """
    # bitfilter-speed: browser caching (scripts/setup-speed.sh)
    location /dist/ {
        add_header Cache-Control "public, max-age=31536000, immutable";
    }
    location /bft/fonts/ {
        add_header Cache-Control "public, max-age=2592000";
    }
    location ~* \\.(png|jpg|jpeg|gif|webp|svg|ico)$ {
        add_header Cache-Control "public, max-age=86400";
    }
"""
assert block in s, "unexpected config layout; nothing changed"
s = s.replace(block, block + extra, 1)
open(path, "w").write(s)
PY
if nginx -t; then
  service nginx reload
  echo "Done. The old config is saved as $CONF.before-speed"
else
  cp "$CONF.before-speed" "$CONF"
  echo "nginx rejected the change, so the old config was put back. Nothing changed."
  exit 1
fi
