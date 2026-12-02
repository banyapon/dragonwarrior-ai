#!/bin/sh
# Insert Open Graph / Twitter Card tags into a Godot web export's index.html
# and copy web/og-image.jpg next to it. Safe to re-run.
# usage: sh tools/inject_og.sh build/web/index.html https://absolute-base-url
set -eu
HTML=${1:?usage: inject_og.sh path/to/index.html https://absolute-base-url}
BASE=${2:?}
BASE=${BASE%/}
ROOT=$(CDPATH= cd -- "$(dirname "$0")/.." && pwd)
TITLE="Dragon Warrior II : Betrayal"
DESC="Branded a traitor. Ten abominations. One name to reclaim. A gothic side-scrolling shooter of flesh and bone."
ALT="Dragon Warrior II : Betrayal — a long-haired knight riding an armoured blue dragon"
IMAGE="$BASE/og-image.jpg"

BLOCK=$(printf '%s\n' \
  '<!-- dw2-og -->' \
  "<meta name=\"description\" content=\"$DESC\">" \
  "<meta property=\"og:title\" content=\"$TITLE\">" \
  "<meta property=\"og:description\" content=\"$DESC\">" \
  "<meta property=\"og:type\" content=\"website\">" \
  "<meta property=\"og:url\" content=\"$BASE/\">" \
  "<meta property=\"og:image\" content=\"$IMAGE\">" \
  '<meta property="og:image:width" content="1200">' \
  '<meta property="og:image:height" content="630">' \
  "<meta property=\"og:image:alt\" content=\"$ALT\">" \
  '<meta name="twitter:card" content="summary_large_image">' \
  "<meta name=\"twitter:title\" content=\"$TITLE\">" \
  "<meta name=\"twitter:description\" content=\"$DESC\">" \
  "<meta name=\"twitter:image\" content=\"$IMAGE\">" \
  '<!-- /dw2-og -->')

TMP=$(mktemp)
# drop a previous block, then insert the new one just before <title>
awk -v block="$BLOCK" '
  BEGIN { skip=0 }
  /<!-- dw2-og -->/ { skip=1; next }
  /<!-- \/dw2-og -->/ { skip=0; next }
  skip { next }
  /<title>/ && !done {
    print block
    done=1
  }
  { print }
' "$HTML" > "$TMP"
mv "$TMP" "$HTML"
cp "$ROOT/web/og-image.jpg" "$(dirname "$HTML")/og-image.jpg"
echo "og tags -> $HTML  (url=$BASE/)"
echo "og image -> $(dirname "$HTML")/og-image.jpg"
