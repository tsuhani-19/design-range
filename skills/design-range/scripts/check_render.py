#!/usr/bin/env python3
"""DesignRange render check: loads a page in a real browser and reports layout problems a code scan cannot see.

What it checks, at each width (default 1440 and 390):
  overflow      horizontal scroll, and which elements poke past the viewport
  overlap       text blocks drawn on top of each other, text spilling out of its box, text squeezed into a sliver
                (the signatures of a collapsed grid/subgrid)
  touch         buttons/inputs/block links under 44x44 CSS px at narrow widths
  fonts         font families the page asks for that did not actually load (silent fallback)
  console       JavaScript errors and failed requests
  images        <img> without alt

Usage:
  check_render.py <file-or-url> [--widths 1440,390] [--json] [--shots DIR]
Exit codes: 0 = no errors, 1 = errors found (overflow, overlap, JS errors), 2 = usage error or no browser available.

Needs: python3 + `pip install playwright` and a Chromium/Chrome (playwright's own, or a system Chrome).
No browser? Use scripts/screenshot.sh and look at the pictures, then say "Visual verification: screenshots only".
Heuristics can misfire (a deliberate overlap, a decorative offset). Treat findings as "look here", then look.
"""
import argparse
import json
import os
import sys

JS = r"""
() => {
  const vw = window.innerWidth, out = {vw, sw: document.documentElement.scrollWidth};
  const vis = el => { const r = el.getBoundingClientRect(), cs = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none' && +cs.opacity > 0; };
  const label = el => (el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') +
    (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\s+/).slice(0, 2).join('.') : ''));
  const clipped = el => { for (let p = el.parentElement; p; p = p.parentElement) {
      const o = getComputedStyle(p); if (/(auto|scroll|hidden|clip)/.test(o.overflowX) && p !== document.documentElement && p !== document.body) return true; } return false; };
  // overflow offenders
  out.over = [];
  if (out.sw > vw + 1) {
    for (const el of document.body.querySelectorAll('*')) {
      if (!vis(el) || clipped(el)) continue;
      const r = el.getBoundingClientRect();
      if (r.right > vw + 1 && r.width < vw * 3) out.over.push({el: label(el), right: Math.round(r.right), width: Math.round(r.width)});
      if (out.over.length >= 6) break;
    }
  }
  // text blocks and overlap
  const blocks = [];
  for (const el of document.body.querySelectorAll('*')) {
    if (!vis(el)) continue;
    const cs = getComputedStyle(el);
    if (/(absolute|fixed|sticky)/.test(cs.position) || cs.display === 'inline' || cs.display === 'contents' || cs.writingMode.startsWith('vertical')) continue;
    let txt = ''; for (const n of el.childNodes) if (n.nodeType === 3) txt += n.textContent;
    txt = txt.trim(); if (txt.length < 2) continue;
    const r = el.getBoundingClientRect();
    if (r.height < 8 || r.width < 8) continue;
    blocks.push({el, r, txt: txt.slice(0, 28), label: label(el)});
  }
  // Measure the text itself, not scrollWidth: positioned pseudo-elements (an overprint, a badge) widen
  // scrollWidth without any text leaving the box.
  const textSpills = el => { const r = el.getBoundingClientRect(); for (const n of el.childNodes) { if (n.nodeType !== 3 || !n.textContent.trim()) continue;
      const rg = document.createRange(); rg.selectNodeContents(n); for (const q of rg.getClientRects()) if (q.width > 1 && (q.right > r.right + 2 || q.left < r.left - 2)) return true; } return false; };
  // text spilling out of its own box (long words in a column that is too narrow) and text squeezed into slivers
  out.spill = []; out.squeezed = [];
  for (const b of blocks) {
    const cs = getComputedStyle(b.el);
    if (cs.overflowX === 'visible' && cs.whiteSpace !== 'nowrap' && textSpills(b.el)) out.spill.push(b.label + ' "' + b.txt + '"');
    if (vw >= 900 && b.txt.length >= 24 && b.r.width < 110) out.squeezed.push(b.label + ' ' + Math.round(b.r.width) + 'px "' + b.txt + '"');
  }
  out.spill = out.spill.slice(0, 6); out.squeezed = out.squeezed.slice(0, 6);
  out.overlaps = []; out.blocks = blocks.length;
  for (let i = 0; i < blocks.length && out.overlaps.length < 8; i++) for (let j = i + 1; j < blocks.length; j++) {
    const a = blocks[i], b = blocks[j];
    if (a.el.contains(b.el) || b.el.contains(a.el)) continue;
    const w = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left);
    const h = Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top);
    if (w <= 4 || h <= 6) continue;
    const small = Math.min(a.r.width * a.r.height, b.r.width * b.r.height);
    if (w * h / small > 0.3) { out.overlaps.push([a.label + ' "' + a.txt + '"', b.label + ' "' + b.txt + '"']); if (out.overlaps.length >= 8) break; }
  }
  // touch targets
  out.small = [];
  for (const el of document.querySelectorAll('button, input:not([type=hidden]), select, textarea, [role=button], a')) {
    if (!vis(el)) continue;
    const cs = getComputedStyle(el);
    if (el.tagName === 'A' && cs.display === 'inline') continue;     // inline text links are exempt
    const lab = el.labels && el.labels[0];
    const r = (lab && lab.contains(el) ? lab : el).getBoundingClientRect();   // a control wrapped in its label: the label is the target
    if (r.right <= 0 || r.bottom <= 0 || r.left >= vw) continue;     // off-screen until focused (skip links)
    if (r.width < 44 || r.height < 44) out.small.push({el: label(el), w: Math.round(r.width), h: Math.round(r.height)});
  }
  // fonts actually used vs loaded
  const generic = new Set(['serif','sans-serif','monospace','cursive','fantasy','system-ui','ui-sans-serif','ui-serif','ui-monospace','ui-rounded','emoji','math','fangsong','-apple-system','blinkmacsystemfont']);
  const used = {}, variants = {};
  for (const el of document.body.querySelectorAll('*')) {
    if (!vis(el)) continue;
    let has = false; for (const n of el.childNodes) if (n.nodeType === 3 && n.textContent.trim()) { has = true; break; }
    if (!has) continue;
    const ecs = getComputedStyle(el);
    const fam = ecs.fontFamily.split(',')[0].trim().replace(/^["']|["']$/g, '');
    used[fam] = (used[fam] || 0) + 1;
    (variants[fam] = variants[fam] || new Set()).add(ecs.fontStyle + ' ' + ecs.fontWeight);
  }
  // A family is available if text measured with it differs from the bare fallback. (document.fonts.check() returns
  // true for families it has never heard of, so it cannot detect a web font that failed to load.)
  const ctx = document.createElement('canvas').getContext('2d'), probeText = 'mmmmmmmmmmlliWW@#0123';
  // Probe at the style and weight the page actually uses: a family loaded only at 600 measures as the
  // fallback at the default 400, which used to report a loaded font as missing.
  const width = (v, f) => { ctx.font = v + ' 72px ' + f; return ctx.measureText(probeText).width; };
  const available = f => [...(variants[f] || ['normal 400'])].some(v =>
    width(v, '"' + f + '", monospace') !== width(v, 'monospace') || width(v, '"' + f + '", sans-serif') !== width(v, 'sans-serif'));
  const system = new Set(['arial','helvetica','helvetica neue','georgia','times new roman','times','courier new','courier','menlo','monaco','consolas','segoe ui','sf pro','sf pro text','sf pro display','verdana','tahoma','trebuchet ms','impact']);
  out.fontsUsed = used;
  out.fontsMissing = Object.keys(used).filter(f => !generic.has(f.toLowerCase()) && !system.has(f.toLowerCase()) && !available(f));
  out.noAlt = document.querySelectorAll('img:not([alt])').length;
  return out;
}
"""


def launch(p):
    errs = []
    for kw in ({}, {"channel": "chrome"}):
        try:
            return p.chromium.launch(args=["--no-sandbox"], **kw)
        except Exception as e:  # noqa: BLE001
            errs.append(str(e).splitlines()[0])
    for path in (os.environ.get("CHROME_PATH"), "/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser",
                 "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"):
        if path and os.path.exists(path):
            try:
                return p.chromium.launch(executable_path=path, args=["--no-sandbox"])
            except Exception as e:  # noqa: BLE001
                errs.append(str(e).splitlines()[0])
    raise RuntimeError("no usable browser: " + " | ".join(errs[:2]))


def check(target, widths, shots=None):
    from playwright.sync_api import sync_playwright
    url = target if "://" in target else "file://" + os.path.abspath(target)
    results = []
    with sync_playwright() as p:
        browser = launch(p)
        for w in widths:
            ctx = browser.new_context(viewport={"width": w, "height": 900})
            page = ctx.new_page()
            console, failed = [], []
            page.on("pageerror", lambda e: console.append(str(e)[:160]))
            page.on("console", lambda m: console.append(m.text[:160]) if m.type == "error" else None)
            page.on("requestfailed", lambda r: failed.append(r.url[:100]))
            try:
                page.goto(url, wait_until="load", timeout=20000)
            except Exception as e:  # noqa: BLE001
                console.append("load: " + str(e).splitlines()[0])
            page.wait_for_timeout(900)
            d = page.evaluate(JS)
            if shots:
                os.makedirs(shots, exist_ok=True)
                stem = os.path.splitext(os.path.basename(target.rstrip("/")))[0] or "page"
                page.screenshot(path=os.path.join(shots, f"{stem}-{w}.png"), full_page=True)
            d.update({"width": w, "console": console[:5], "failed": failed[:5]})
            results.append(d)
            ctx.close()
        browser.close()
    return results


def findings(results):
    errors, warns = [], []
    for d in results:
        w = d["width"]
        if d["sw"] > d["vw"] + 1:
            culprits = ", ".join(f"{o['el']} (right edge {o['right']}px)" for o in d["over"][:3]) or "unknown element"
            errors.append(f"{w}px: horizontal overflow, page is {d['sw']}px wide. Likely: {culprits}")
        if len(d["overlaps"]) >= 2:
            ex = "; ".join(f"{a} over {b}" for a, b in d["overlaps"][:2])
            errors.append(f"{w}px: {len(d['overlaps'])}+ overlapping text blocks, which usually means a collapsed grid. e.g. {ex}")
        elif d["overlaps"]:
            warns.append(f"{w}px: one possible text overlap: {d['overlaps'][0][0]} over {d['overlaps'][0][1]}. Look at it.")
        bad = len(d["spill"]) + len(d["squeezed"])
        if bad >= 2:
            ex = (d["squeezed"] or d["spill"])[0]
            errors.append(f"{w}px: {bad} text blocks spill out of their box or sit in a sliver of a column, which usually means a collapsed grid or subgrid. e.g. {ex}")
        elif bad:
            warns.append(f"{w}px: text spills out of its box or is squeezed: {(d['squeezed'] or d['spill'])[0]}")
        if d["console"]:
            errors.append(f"{w}px: JavaScript/console errors: {d['console'][0]}")
        if w <= 480 and d["small"]:
            warns.append(f"{w}px: {len(d['small'])} touch targets under 44x44px, e.g. " + ", ".join(f"{s['el']} {s['w']}x{s['h']}" for s in d["small"][:3]))
        if d["fontsMissing"]:
            warns.append(f"{w}px: fonts requested but not loaded (fallback in use): {', '.join(d['fontsMissing'])}. "
                         "If the browser has no network this is expected; otherwise fix the font links or say the review used fallbacks.")
        if d["noAlt"]:
            warns.append(f"{w}px: {d['noAlt']} <img> without alt")
    # de-duplicate identical messages across widths for font/alt noise
    seen, out_w = set(), []
    for m in warns:
        k = m.split(": ", 1)[1]
        if k in seen:
            continue
        seen.add(k)
        out_w.append(m)
    return errors, out_w


def main(argv=None):
    ap = argparse.ArgumentParser(description="Render a page and report layout problems.")
    ap.add_argument("target", help="HTML file path or URL")
    ap.add_argument("--widths", default="1440,390")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--shots", help="directory to save full-page screenshots")
    a = ap.parse_args(argv)
    try:
        widths = [int(x) for x in a.widths.split(",") if x.strip()]
        if not widths:
            raise ValueError
    except ValueError:
        print("--widths must be a comma list of integers", file=sys.stderr)
        return 2
    if "://" not in a.target and not os.path.exists(a.target):
        print(f"not found: {a.target}", file=sys.stderr)
        return 2
    try:
        import playwright  # noqa: F401
    except ImportError:
        print("playwright is not installed (pip install playwright). Fallback: scripts/screenshot.sh, then review the images.", file=sys.stderr)
        return 2
    try:
        results = check(a.target, widths, a.shots)
    except RuntimeError as e:
        print(f"{e}. Fallback: scripts/screenshot.sh, then review the images.", file=sys.stderr)
        return 2
    errors, warns = findings(results)
    if a.json:
        print(json.dumps({"errors": errors, "warnings": warns, "results": results}, indent=2))
    else:
        print(f"DesignRange render check: {a.target} at {', '.join(map(str, widths))}px")
        for m in errors:
            print(f"  [error] {m}")
        for m in warns:
            print(f"  [warn]  {m}")
        if not errors and not warns:
            print("  No overflow, overlap, touch-target, font or console problems found.")
        print("Heuristic. A clean result is not a design review: still look at the screenshots.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
