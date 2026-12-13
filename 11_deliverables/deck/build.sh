#!/usr/bin/env bash
# One command: re-takes the screenshots of the running pages, then writes both PDFs.
#   ./build.sh                       # screenshots from http://localhost:8765
#   SHOT_BASE=https://x.vercel.app ./build.sh
# The links printed in the deck come from the BASE variable at the top of deck.html.
set -u
cd "$(dirname "$0")"
HERE="$(pwd)"
OUT="$HERE/.."
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
SHOT_BASE="${SHOT_BASE:-http://localhost:8765}"

echo "== screenshots from $SHOT_BASE"
mkdir -p img
rm -f img/app_verdict.png
if node shoot.mjs "$SHOT_BASE" img; then
  echo "screenshots ok (landing + verdict state)"
else
  echo "WARNING: could not capture every state (is $SHOT_BASE up? did the check return an answer?)." >&2
  if [ ! -s img/app_verdict.png ] && [ -s img/app_landing.png ]; then
    cp img/app_landing.png img/app_verdict.png
    echo "WARNING: verdict screenshot missing, using the landing screenshot instead." >&2
  fi
fi

echo "== pdf"
"$CHROME" --headless=new --disable-gpu --no-pdf-header-footer \
  --print-to-pdf="$OUT/NL_UrbanCompany.pdf" "file://$HERE/deck.html" 2>/dev/null
"$CHROME" --headless=new --disable-gpu --no-pdf-header-footer \
  --print-to-pdf="$OUT/engine_explainer.pdf" "file://$HERE/deck.html?only=2" 2>/dev/null
mkdir -p "$HERE/../../web/deck" && cp "$OUT/NL_UrbanCompany.pdf" "$HERE/../../web/deck/NL_UrbanCompany.pdf"
ls -l "$OUT/NL_UrbanCompany.pdf" "$OUT/engine_explainer.pdf"
