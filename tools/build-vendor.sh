#!/usr/bin/env bash
# Bangun ulang assets/vendor/ dari versi terpin (GSAP 3.15.1: core + ScrollTrigger + SplitText).
# Butuh Node + npm (hanya saat build; runtime situs tidak butuh Node). File dist GSAP disalin apa adanya.
set -euo pipefail
cd "$(dirname "$0")/.."

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
(
  cd "$TMP"
  npm init -y >/dev/null
  npm install --no-audit --no-fund --silent gsap@3.15.1
)

mkdir -p assets/vendor
cp "$TMP/node_modules/gsap/dist/gsap.min.js"          assets/vendor/gsap.min.js
cp "$TMP/node_modules/gsap/dist/ScrollTrigger.min.js" assets/vendor/ScrollTrigger.min.js
cp "$TMP/node_modules/gsap/dist/SplitText.min.js"     assets/vendor/SplitText.min.js
# GSAP tidak membawa file LICENSE di paket npm; assets/vendor/LICENSE-gsap.txt ditulis manual
# dari https://gsap.com/standard-license.

printf '%-28s %8s %8s\n' "berkas" "raw" "gzip"
for f in assets/vendor/*.js; do
  printf '%-28s %8d %8d\n' "$(basename "$f")" "$(wc -c <"$f")" "$(gzip -9 -c "$f" | wc -c)"
done
