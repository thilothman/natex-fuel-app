#!/bin/bash
# Deploy the prepared site (patched app.js) to Firebase Hosting, then verify from the live site.
set -e
SA=/tmp/natex/deploy/sa.json
cd /tmp/natex/deploy
if [ ! -f "$SA" ]; then echo "missing $SA"; exit 1; fi
chmod 600 "$SA"
echo "=== deploy"
GOOGLE_APPLICATION_CREDENTIALS="$SA" npx --yes firebase-tools@13 deploy --only hosting \
  --project natex-employee-fuel-2026 --non-interactive 2>&1 | tail -15
echo "=== verify from the live site"
BASE=https://natex-employee-fuel-2026.web.app
Q="?v=$(date +%s)"
echo "app.js md5: $(curl -sS "$BASE/app.js$Q" | md5sum | cut -d' ' -f1)  (patched build = 8679595413f4cf56a268129c091c05ac)"
echo "card present: $(curl -sS "$BASE/app.js$Q" | grep -c 'GPS distance today')"
echo "ETag app.js: $(curl -sSI "$BASE/app.js$Q" | grep -i '^etag' | tr -d '\r')"
echo "last-modified: $(curl -sSI "$BASE/app.js$Q" | grep -i '^last-modified' | tr -d '\r')"
for p in "" style.css sw.js splash3d.js ocr/worker.min.js .well-known/assetlinks.json natex-logo.png; do
  echo "  /$p -> $(curl -s -o /dev/null -w '%{http_code} %{size_download}' "$BASE/$p")"
done
