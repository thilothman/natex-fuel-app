#!/bin/bash
# Mirror the live site exactly, then swap in the patched app.js. Deploy is a separate step.
set -e
BASE=https://natex-employee-fuel-2026.web.app
SITE=/tmp/natex/deploy/site
rm -rf /tmp/natex/deploy; mkdir -p "$SITE/ocr" "$SITE/.well-known"
FILES="index.html app.js style.css sw.js manifest.json splash3d.js icon-192.png icon-512.png icon-maskable.png apple-touch-icon.png natex-logo.png bg.webp .well-known/assetlinks.json ocr/worker.min.js ocr/eng.traineddata ocr/tesseract-core-simd-lstm.wasm.js ocr/tesseract-core-lstm.wasm.js ocr/tesseract-core-relaxedsimd-lstm.wasm.js"
for f in $FILES; do
  curl -sS -o "$SITE/$f" "$BASE/$f"
done
echo "downloaded files: $(find "$SITE" -type f | wc -l)"
find "$SITE" -type f -printf '%P %s\n' | sort
echo "--- live app.js md5: $(md5sum < "$SITE/app.js" | cut -d' ' -f1)"
cp /tmp/natex/web/app.js.new "$SITE/app.js"
echo "--- patched app.js md5: $(md5sum < "$SITE/app.js" | cut -d' ' -f1)"
cat > /tmp/natex/deploy/firebase.json <<'JSON'
{
  "hosting": {
    "public": "site",
    "ignore": ["firebase.json", "**/node_modules/**"],
    "headers": []
  }
}
JSON
echo "--- firebase.json"; cat /tmp/natex/deploy/firebase.json
