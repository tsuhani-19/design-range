#!/usr/bin/env bash
# Capture desktop (1440px) and mobile (390px) screenshots of a URL or local HTML file
# with a locally installed Chrome/Chromium/Edge in headless mode.
#
# Usage: screenshot.sh <url-or-file> [out-dir]
# Env:   CHROME_PATH=/path/to/chrome   (optional, overrides detection)
#        DR_WAIT_MS=3000               (optional, virtual time budget for fonts/scripts)
#        DR_HEIGHT=2400                (optional, capture height for the desktop shot)
set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "usage: $0 <url-or-file> [out-dir]" >&2
  exit 2
fi

target="$1"
out="${2:-./screenshots}"
mkdir -p "$out"

if [[ -f "$target" ]]; then
  abs="$(cd "$(dirname "$target")" && pwd)/$(basename "$target")"
  url="file://$abs"
  name="$(basename "$target")"; name="${name%.*}"
else
  url="$target"
  name="$(echo "$target" | sed -E 's#^[a-z]+://##; s#[^A-Za-z0-9._-]+#_#g' | cut -c1-60)"
fi

find_chrome() {
  if [[ -n "${CHROME_PATH:-}" && -x "${CHROME_PATH}" ]]; then echo "$CHROME_PATH"; return; fi
  for c in google-chrome google-chrome-stable chromium chromium-browser microsoft-edge; do
    if command -v "$c" >/dev/null 2>&1; then command -v "$c"; return; fi
  done
  for c in "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
           "/Applications/Chromium.app/Contents/MacOS/Chromium" \
           "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"; do
    if [[ -x "$c" ]]; then echo "$c"; return; fi
  done
}

chrome="$(find_chrome || true)"
if [[ -z "$chrome" ]]; then
  echo "No Chrome/Chromium/Edge found. Set CHROME_PATH, or review code only and say: 'Visual verification not performed.'" >&2
  exit 3
fi

wait_ms="${DR_WAIT_MS:-3000}"
height="${DR_HEIGHT:-2400}"
flags=(--headless=new --disable-gpu --hide-scrollbars --virtual-time-budget="$wait_ms")
# Containers often need --no-sandbox; only add it when running as root.
if [[ "$(id -u)" == "0" ]]; then flags+=(--no-sandbox); fi
if [[ -n "${HTTPS_PROXY:-${https_proxy:-}}" ]]; then flags+=(--proxy-server="${HTTPS_PROXY:-${https_proxy:-}}"); fi

"$chrome" "${flags[@]}" --window-size=1440,"$height" --screenshot="$out/$name-1440.png" "$url" >/dev/null 2>&1
"$chrome" "${flags[@]}" --window-size=390,"$((height + 600))" --screenshot="$out/$name-390.png" "$url" >/dev/null 2>&1

echo "$out/$name-1440.png"
echo "$out/$name-390.png"
