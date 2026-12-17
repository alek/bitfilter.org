#!/bin/bash
# One-time, needs sudo on the server: route https://bitfilter.org/api/ to the mailing-list service.
#   scp scripts/setup-list-nginx.sh alek@bitfilter.org:~ && ssh -t alek@bitfilter.org sudo bash setup-list-nginx.sh
set -euo pipefail
CONF=/etc/nginx/sites-enabled/bitfilter.org
if grep -q "location /api/" "$CONF"; then echo "Already set up."; exit 0; fi
cp "$CONF" "$CONF.bak.$(date +%s)"
python3 - "$CONF" <<'PY'
import sys
p = sys.argv[1]; s = open(p).read()
block = """    location /api/ {
        proxy_pass http://127.0.0.1:4191;
        proxy_set_header X-Real-IP $remote_addr;
        client_max_body_size 4k;
    }

    location / {"""
s = s.replace("    location / {", block, 1)
open(p, "w").write(s)
PY
nginx -t && service nginx reload && echo "nginx now sends /api/ to the list service."
