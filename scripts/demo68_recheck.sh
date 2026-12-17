#!/bin/bash
# Re-checks sites that urllib could not confirm (308 redirects, TLS quirks) with curl; prints status, final URL, title.
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15"
while IFS='|' read -r name url; do
  out=$(curl -sL -m 30 -A "$UA" -H 'Accept-Language: en' -o /tmp/.d68 -w "%{http_code}|%{url_effective}" "$url" 2>/dev/null)
  t=$(python3 -c "import re,html,sys;s=open('/tmp/.d68',errors='ignore').read();m=re.search(r'<title[^>]*>(.*?)</title>',s,re.S|re.I);print(html.unescape(m.group(1)).strip()[:60] if m else '')" 2>/dev/null)
  echo "$name|$out|$t"; sleep 0.3
done
rm -f /tmp/.d68
