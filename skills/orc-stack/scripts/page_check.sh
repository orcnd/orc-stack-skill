#!/usr/bin/env bash
# Check one element at mobile, tablet and desktop widths with agent-browser and save screenshots.
# Usage: page_check.sh URL SELECTOR [OUTDIR]
#   SELECTOR: CSS selector (e.g. "#signup", "button.primary"). Playwright-style text= is not supported.
set -u
URL="${1:?usage: page_check.sh URL SELECTOR [OUTDIR]}"
SEL="${2:?usage: page_check.sh URL SELECTOR [OUTDIR]}"
OUT="${3:-.}"
SESSION="pagecheck-$$"
mkdir -p "$OUT"
command -v agent-browser >/dev/null || { echo "agent-browser not found: npm i -g agent-browser && agent-browser install" >&2; exit 2; }
ab() { agent-browser --session "$SESSION" "$@"; }
# first open of a new session starts a daemon; retry briefly if it is not ready yet
opened=0
for i in 1 2 3; do ab open "$URL" >/dev/null 2>&1 && { opened=1; break; }; sleep 2; done
[ $opened = 1 ] || { echo "could not open $URL" >&2; exit 1; }
echo "url=$URL selector=$SEL"
fail=0
for vp in "mobile 390 844" "tablet 768 1024" "desktop 1440 900"; do
  set -- $vp
  name=$1; w=$2; h=$3
  ab set viewport "$w" "$h" >/dev/null
  vis=$(ab is visible "$SEL" 2>&1 | tail -1)
  box=$(ab get box "$SEL" 2>/dev/null | tr '\n' ' ' | tr -s ' ')
  y=$(echo "$box" | sed -n 's/.*y: *\([0-9.]*\).*/\1/p')
  hh=$(echo "$box" | sed -n 's/.*height: *\([0-9.]*\).*/\1/p')
  fold="unknown"
  if [ -n "$y" ] && [ -n "$hh" ]; then
    fold=$(awk -v y="$y" -v hh="$hh" -v vh="$h" 'BEGIN{print (y+hh<=vh)?"yes":"no"}')
  fi
  [ "$vis" = "true" ] || fold="no"
  shot="$OUT/${name}-${w}x${h}.png"
  ab screenshot "$shot" >/dev/null
  [ "$vis" = "true" ] || fail=1
  echo "$name ${w}x${h}: visible=$vis above_fold=$fold box=[${box:-none}] screenshot=$shot"
done
ab close >/dev/null
exit $fail
