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

# Headless Chrome enforces a minimum window width (500px on macOS), so
# --window-size=390 renders a 500px layout and crops it. To get a true viewport,
# drive Chrome over the DevTools protocol (--remote-debugging-pipe) and set the
# exact width with Emulation.setDeviceMetricsOverride. Needs only Python 3 stdlib.
cdp_shot() { # <width> <height> <outfile>
  python3 -I - "$chrome" "$url" "$1" "$2" "$3" "$wait_ms" "${flags[@]}" <<'PY'
import base64, json, os, subprocess, sys, time
chrome, url, w, h, outfile, wait_ms, *flags = sys.argv[1:]
w, h, wait_ms = int(w), int(h), int(wait_ms)
cmd_r, cmd_w = os.pipe(); res_r, res_w = os.pipe()
def child_fds():  # Chrome reads commands on fd 3, writes replies on fd 4
    a, b = os.dup(cmd_r), os.dup(res_w)  # dup first: the pipe may already sit on fd 3/4
    os.dup2(a, 3); os.dup2(b, 4)         # dup2 targets are inheritable across exec
flags = [f for f in flags if not f.startswith("--virtual-time-budget")]
proc = subprocess.Popen([chrome, *flags, "--remote-debugging-pipe", f"--window-size={max(w, 500)},{h}", "about:blank"],
                        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, preexec_fn=child_fds, close_fds=False)
os.close(cmd_r); os.close(res_w)
reader = os.fdopen(res_r, "rb"); buf = b""; msg_id = 0
def recv():
    global buf
    while b"\0" not in buf:
        chunk = reader.read1(65536)
        if not chunk: raise SystemExit("Chrome closed the DevTools pipe")
        buf += chunk
    raw, buf = buf.split(b"\0", 1)
    return json.loads(raw)
def send(method, params=None, session=None, wait_event=None):
    global msg_id
    msg_id += 1; mine = msg_id
    m = {"id": mine, "method": method, "params": params or {}}
    if session: m["sessionId"] = session
    os.write(cmd_w, json.dumps(m).encode() + b"\0")
    result = None; seen_event = wait_event is None
    while result is None or not seen_event:
        r = recv()
        if r.get("id") == mine:
            if "error" in r: raise SystemExit(f"{method}: {r['error']}")
            result = r["result"]
        elif wait_event and r.get("method") == wait_event:
            seen_event = True
    return result
try:
    target = send("Target.createTarget", {"url": "about:blank"})["targetId"]
    sid = send("Target.attachToTarget", {"targetId": target, "flatten": True})["sessionId"]
    send("Page.enable", session=sid)
    send("Emulation.setDeviceMetricsOverride",
         {"width": w, "height": h, "deviceScaleFactor": 1, "mobile": w < 768}, session=sid)
    send("Page.navigate", {"url": url}, session=sid, wait_event="Page.loadEventFired")
    time.sleep(wait_ms / 1000)  # fonts, late scripts
    data = send("Page.captureScreenshot", {"format": "png"}, session=sid)["data"]
    with open(outfile, "wb") as f: f.write(base64.b64decode(data))
finally:
    proc.kill()
PY
}

if command -v python3 >/dev/null 2>&1; then
  cdp_shot 1440 "$height" "$out/$name-1440.png"
  cdp_shot 390 "$((height + 600))" "$out/$name-390.png"
else
  echo "warning: python3 not found; falling back to --window-size. Chrome's minimum window width" >&2
  echo "         (500px on macOS) means the 390px shot may be a wider layout cropped to 390px." >&2
  "$chrome" "${flags[@]}" --window-size=1440,"$height" --screenshot="$out/$name-1440.png" "$url" >/dev/null 2>&1
  "$chrome" "${flags[@]}" --window-size=390,"$((height + 600))" --screenshot="$out/$name-390.png" "$url" >/dev/null 2>&1
fi

echo "$out/$name-1440.png"
echo "$out/$name-390.png"
