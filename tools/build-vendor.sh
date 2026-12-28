#!/usr/bin/env bash
# Bangun ulang assets/vendor/ dari versi terpin (GSAP 3.15.1, Lenis 1.3.32, Three 0.188.0).
# Butuh Node + npm (dipakai hanya saat build; runtime situs tidak butuh Node).
set -euo pipefail
cd "$(dirname "$0")/.."

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
(
  cd "$TMP"
  npm init -y >/dev/null
  npm install --no-audit --no-fund --silent gsap@3.15.1 lenis@1.3.32 three@0.188.0 esbuild@0.28.2
)

mkdir -p assets/vendor
cp "$TMP/node_modules/gsap/dist/gsap.min.js"          assets/vendor/gsap.min.js
cp "$TMP/node_modules/gsap/dist/ScrollTrigger.min.js" assets/vendor/ScrollTrigger.min.js
cp "$TMP/node_modules/gsap/dist/SplitText.min.js"     assets/vendor/SplitText.min.js
cp "$TMP/node_modules/lenis/dist/lenis.min.js"        assets/vendor/lenis.min.js
cp "$TMP/node_modules/lenis/LICENSE"                  assets/vendor/LICENSE-lenis.txt
cp "$TMP/node_modules/three/LICENSE"                  assets/vendor/LICENSE-three.txt
# GSAP tidak membawa file LICENSE di paket npm; assets/vendor/LICENSE-gsap.txt ditulis manual
# dari https://gsap.com/standard-license.

"$TMP/node_modules/.bin/esbuild" tools/three-entry.js \
  --bundle --format=iife --global-name=THREE --minify --target=es2020 \
  --legal-comments=none --outfile=assets/vendor/three.topo.min.js

printf '%-28s %8s raw %8s gzip\n' "berkas" "raw" "gzip"
for f in assets/vendor/*.js; do
  printf '%-28s %8d %8d\n' "$(basename "$f")" "$(wc -c <"$f")" "$(gzip -9 -c "$f" | wc -c)"
done
