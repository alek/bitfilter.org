#!/bin/bash
# One-time setup for bitfilter.org, in the style of the other deploy scripts on this server.
# Run as root: sudo bash setup-bitfilter-org.sh
set -euo pipefail
ROOT=/usr/share/nginx/bitfilter.org
AVAIL=/etc/nginx/sites-available/bitfilter.org
ENABLED=/etc/nginx/sites-enabled/bitfilter.org

if [ -e "$AVAIL" ] || [ -e "$ENABLED" ]; then
  echo "!! $AVAIL or $ENABLED already exists. Stopping so nothing is overwritten."
  exit 1
fi

echo "==> files"
mkdir -p "$ROOT"
rsync -a --delete /home/alek/bitfilter.org/ "$ROOT/"
chown -R alek:alek "$ROOT"

echo "==> nginx config"
cat > "$AVAIL" <<'CONF'
server {
    listen 80;
    listen [::]:80;
    server_name bitfilter.org www.bitfilter.org;

    root /usr/share/nginx/bitfilter.org;
    index index.html;

    gzip on;
    gzip_types text/css application/javascript application/json;
    gzip_min_length 1024;

    location / {
        try_files $uri $uri/ =404;
    }
}
CONF
ln -sfn "$AVAIL" "$ENABLED"

echo "==> test + reload"
if ! nginx -t; then
  rm -f "$ENABLED"
  echo "!! nginx config failed the test, so the site was disabled again. Other sites are unaffected."
  exit 1
fi
service nginx reload

echo "==> certificate"
certbot --nginx -d bitfilter.org -d www.bitfilter.org --non-interactive --agree-tos \
        --register-unsafely-without-email --redirect || {
  echo "!! certbot failed - site is live over HTTP only; see /var/log/letsencrypt/"
  exit 0
}
nginx -t && service nginx reload
echo "==> done: https://bitfilter.org"
