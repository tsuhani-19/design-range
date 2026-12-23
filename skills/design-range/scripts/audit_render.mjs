#!/usr/bin/env node
// DesignRange rendered audit. Opens a page in headless Chrome at desktop and mobile
// widths and measures what code review cannot: computed text contrast, horizontal
// overflow, touch target size, heading order, focus visibility, images without alt,
// fonts that failed to load, animation that ignores reduced motion, and how many
// distinct sizes/colours/radii the page uses. Light and dark colour schemes can be checked.
//
// No npm packages: uses Node's built-in WebSocket (Node 22+) and the Chrome DevTools
// Protocol. Optional screenshots are written next to the report.
//
// Usage:  node audit_render.mjs <url-or-file> [--json] [--widths 1440,390] [--shots DIR]
//                               [--scheme light|dark|both] [--fail-on error|warn]
// Env:    CHROME_PATH, DR_WAIT_MS (default 2500)
// Exit:   0 ok, 1 findings at or above --fail-on, 2 usage, 3 no Chrome / no WebSocket.

import { spawn } from "node:child_process";
import { existsSync, mkdtempSync, rmSync, writeFileSync, mkdirSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, resolve, basename } from "node:path";
import { pathToFileURL } from "node:url";

const args = process.argv.slice(2);
const opt = { json: false, widths: [1440, 390], shots: null, failOn: null, target: null, schemes: ["light"] };
for (let i = 0; i < args.length; i++) {
  const a = args[i];
  if (a === "--json") opt.json = true;
  else if (a === "--widths") opt.widths = args[++i].split(",").map(Number).filter(Boolean);
  else if (a === "--shots") opt.shots = args[++i];
  else if (a === "--fail-on") opt.failOn = args[++i];
  else if (a === "--scheme") { const v = args[++i]; opt.schemes = v === "both" ? ["light", "dark"] : [v]; }
  else if (a === "-h" || a === "--help") usage(0);
  else if (!opt.target) opt.target = a;
  else usage(2);
}
function usage(code) {
  (code ? console.error : console.log)(
    "usage: audit_render.mjs <url-or-file> [--json] [--widths 1440,390] [--shots DIR] [--scheme light|dark|both] [--fail-on error|warn]");
  process.exit(code);
}
if (!opt.target || !opt.widths.length || (opt.failOn && !["error", "warn"].includes(opt.failOn)) ||
    !opt.schemes.every((x) => ["light", "dark"].includes(x))) usage(2);
if (typeof WebSocket !== "function") {
  console.error("audit_render: this Node has no built-in WebSocket. Use Node 22 or newer.");
  process.exit(3);
}

const url = existsSync(opt.target) ? pathToFileURL(resolve(opt.target)).href : opt.target;
const WAIT = Number(process.env.DR_WAIT_MS || 2500);

function findChrome() {
  const env = process.env.CHROME_PATH;
  if (env && existsSync(env)) return env;
  const fixed = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe",
  ];
  const dirs = (process.env.PATH || "").split(process.platform === "win32" ? ";" : ":");
  for (const n of ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge"])
    for (const d of dirs) if (d && existsSync(join(d, n))) return join(d, n);
  return fixed.find((p) => existsSync(p));
}

const chrome = findChrome();
if (!chrome) {
  console.error("audit_render: Chrome/Chromium not found. Set CHROME_PATH. Visual verification not performed.");
  process.exit(3);
}

// ---------- the in-page audit (runs inside the browser) ----------
const PAGE_AUDIT = String.raw`(() => {
  const out = { issues: [], stats: {} };
  const add = (level, rule, msg, el) => out.issues.push({ level, rule, msg, where: el ? sel(el) : null });
  const sel = (el) => {
    if (!el || !el.tagName) return null;
    let s = el.tagName.toLowerCase();
    if (el.id) return s + "#" + el.id;
    const c = (el.getAttribute("class") || "").trim().split(/\s+/).filter(Boolean).slice(0, 2);
    if (c.length) s += "." + c.join(".");
    const p = el.parentElement;
    return p && p !== document.body ? sel(p) + " > " + s : s;
  };
  const visible = (el) => {
    const r = el.getBoundingClientRect(); const cs = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && cs.visibility !== "hidden" && cs.display !== "none" && +cs.opacity > 0.05;
  };
  const parse = (c) => {
    const m = c && c.match(/rgba?\(([^)]+)\)/); if (!m) return null;
    const p = m[1].split(/[ ,\/]+/).filter(Boolean).map(Number);
    return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 };
  };
  const lum = ({ r, g, b }) => [r, g, b].map((v) => { v /= 255; return v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; })
    .reduce((s, v, i) => s + v * [0.2126, 0.7152, 0.0722][i], 0);
  const blend = (fg, bg) => ({ r: fg.r * fg.a + bg.r * (1 - fg.a), g: fg.g * fg.a + bg.g * (1 - fg.a), b: fg.b * fg.a + bg.b * (1 - fg.a), a: 1 });
  // 1. Contrast of text against what is actually painted behind it. For each text element, sample
  //    points on its text, ask the browser which elements are stacked under that point, and composite
  //    their backgrounds, including positioned shapes that are siblings rather than ancestors (a disc,
  //    a blob, a coloured band). Images and gradients under the text make it "not measured".
  const allText = [...document.querySelectorAll("body *")].filter((el) =>
    [...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim().length > 1) && visible(el));
  // Text that is part of a picture (inside role="img", aria-hidden or an svg) is exempt from WCAG 1.4.3.
  const textEls = allText.filter((el) => !el.closest("[role='img'], [aria-hidden='true'], svg"));
  out.stats.text_in_pictures = allText.length - textEls.length;
  const rootCs = getComputedStyle(document.documentElement);
  const darkCanvas = /dark/.test(rootCs.colorScheme) && (!/light/.test(rootCs.colorScheme) || matchMedia("(prefers-color-scheme: dark)").matches);
  // The root background paints the whole canvas: html's if it has one, otherwise body's (CSS propagation).
  const BASE = darkCanvas ? { r: 18, g: 18, b: 18, a: 1 } : { r: 255, g: 255, b: 255, a: 1 };
  const rootBg = [document.documentElement, document.body].map((n) => n && parse(getComputedStyle(n).backgroundColor)).find((c) => c && c.a > 0);
  const CANVAS = rootBg ? blend(rootBg, BASE) : BASE;
  const ROOTS = new Set([document.documentElement, document.body]);
  const rootPainted = [...ROOTS].some((n) => n && getComputedStyle(n).backgroundImage !== "none");   // texture or gradient on the page itself
  const SVG_SHAPE = /^(circle|ellipse|rect|path|polygon|polyline)$/i;
  const OPAQUE_MEDIA = /^(IMG|VIDEO|CANVAS|IFRAME|OBJECT|EMBED)$/;
  // Opacity of n and its ancestors up to (not including) stop: how faded n is relative to stop.
  const fade = (n, stop) => { let o = 1; for (let x = n; x && x !== stop; x = x.parentElement) o *= +getComputedStyle(x).opacity; return o; };
  // What one element paints behind content at a point: null = nothing, "unknown" = image or gradient.
  const layerOf = (n, el) => {
    if (OPAQUE_MEDIA.test(n.tagName)) return "unknown";
    const cs = getComputedStyle(n);
    if (!(n instanceof SVGElement) && cs.backgroundImage && cs.backgroundImage !== "none") return "unknown";
    let c = n instanceof SVGElement ? (SVG_SHAPE.test(n.tagName) ? parse(cs.fill) : null) : parse(cs.backgroundColor);
    if (!c || c.a <= 0) return null;
    if (n instanceof SVGElement) c.a *= +cs.fillOpacity;
    if (!n.contains(el)) { let common = n.parentElement; while (common && !common.contains(el)) common = common.parentElement; c.a *= fade(n, common); }
    const mode = cs.mixBlendMode;
    if (!["normal", "multiply", "screen", "darken", "lighten"].includes(mode)) return "unknown";
    return { c, mode };
  };
  const composite = (layers) => {
    let bg = CANVAS;
    for (let i = layers.length - 1; i >= 0; i--) {
      const { c, mode } = layers[i]; const f = (k) => {
        const s = c[k], d = bg[k];
        return mode === "multiply" ? s * d / 255 : mode === "screen" ? 255 - (255 - s) * (255 - d) / 255 :
          mode === "darken" ? Math.min(s, d) : mode === "lighten" ? Math.max(s, d) : s;
      };
      bg = blend({ r: f("r"), g: f("g"), b: f("b"), a: c.a }, bg);
    }
    return bg;
  };
  // undefined = the text is covered at this point; null = image/gradient behind; else the colour.
  const backdropAt = (el, x, y) => {
    const stack = document.elementsFromPoint(x, y);
    const i = stack.indexOf(el);
    if (i < 0) return undefined;
    const layers = [];
    for (const n of stack.slice(i)) {
      if (ROOTS.has(n)) { if (rootPainted) return null; break; }   // html and body paint the canvas, composited last
      const l = layerOf(n, el);
      if (l === "unknown") return null;
      if (l) { layers.push(l); if (l.c.a >= 0.999 && l.mode === "normal") break; }
    }
    return composite(layers);
  };
  // Ancestor-only fallback, for points that never come into view uncovered.
  const bgOf = (el) => {
    const stack = [];
    if (rootPainted) return null;
    for (let n = el; n && !ROOTS.has(n); n = n.parentElement) {
      const cs = getComputedStyle(n);
      if (cs.backgroundImage && cs.backgroundImage !== "none") return null;
      const c = parse(cs.backgroundColor);
      if (c && c.a > 0) { stack.push({ c, mode: "normal" }); if (c.a >= 1) break; }
    }
    return composite(stack);
  };
  const ratio = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((m, n) => n - m); return (x + 0.05) / (y + 0.05); };
  const pointsOf = (el) => {
    const pts = [];
    for (const n of el.childNodes) {
      if (n.nodeType !== 3 || !n.textContent.trim()) continue;
      const rg = document.createRange(); rg.selectNodeContents(n);
      for (const r of [...rg.getClientRects()].slice(0, 4)) {
        if (r.width < 2 || r.height < 2) continue;
        const y = r.top + r.height / 2 + scrollY;
        for (const fx of [0.15, 0.5, 0.85]) pts.push({ x: r.left + r.width * fx, y });
      }
      if (pts.length >= 12) break;
    }
    return pts;
  };
  // Pin the stacking order for hit-testing: decorative layers often set pointer-events: none.
  const pin = document.createElement("style");
  pin.textContent = "*, *::before, *::after { pointer-events: auto !important; scroll-behavior: auto !important; }";
  document.head.appendChild(pin);
  const samples = new Map(textEls.map((el) => [el, { pts: pointsOf(el), worst: null, unknown: false, measured: 0 }]));
  const H = innerHeight, W = innerWidth, total = document.documentElement.scrollHeight;
  for (let top = 0; top < total; top += Math.max(200, Math.floor(H * 0.7))) {
    window.scrollTo(0, top);
    const y0 = scrollY;
    for (const [el, st] of samples) {
      const fg = parse(getComputedStyle(el).color); if (!fg) continue;
      st.pts = st.pts.filter((p) => {
        const vy = p.y - y0;
        if (vy < 1 || vy > H - 1 || p.x < 1 || p.x > W - 1) return true;   // not in view yet: keep for a later band
        const bd = backdropAt(el, p.x, vy);
        if (bd === undefined) return true;                                  // covered here (sticky header?): retry later
        if (bd === null) { st.unknown = true; return false; }
        const own = { ...fg, a: fg.a * fade(el, null) };
        const r = ratio(blend(own, bd), bd); st.measured++;
        if (st.worst === null || r < st.worst) st.worst = r;
        return false;
      });
    }
  }
  window.scrollTo(0, 0); pin.remove();
  let checked = 0, unknown = 0, worst = null;
  const seen = new Set();
  for (const [el, st] of samples) {
    const cs = getComputedStyle(el);
    const fg = parse(cs.color); if (!fg) continue;
    let r = st.worst;
    if (r === null) {
      if (st.unknown) { unknown++; continue; }
      const bg = bgOf(el); if (!bg) { unknown++; continue; }
      r = ratio(blend({ ...fg, a: fg.a * fade(el, null) }, bg), bg);
    }
    checked++;
    const size = parseFloat(cs.fontSize); const bold = +cs.fontWeight >= 700;
    const large = size >= 24 || (bold && size >= 18.66);
    const need = large ? 3 : 4.5;
    if (!worst || r < worst.ratio) worst = { ratio: +r.toFixed(2), where: sel(el) };
    if (r < need) {
      const key = cs.color + "|" + sel(el.parentElement);
      if (seen.has(key)) continue; seen.add(key);
      const anc = bgOf(el), fv = fade(el, null), notes = [];
      if (st.worst !== null && anc && st.worst < ratio(blend({ ...fg, a: fg.a * fv }, anc), anc) - 0.05) notes.push("over a shape or layer behind it");
      if (fv < 0.99) notes.push("faded by opacity " + fv.toFixed(2));
      add(r < need - 1 ? "error" : "warn", "contrast", "text " + r.toFixed(2) + ":1, needs " + need + ":1 (" + Math.round(size) + "px)" +
        (notes.length ? ", " + notes.join(", ") : ""), el);
    }
  }
  out.stats.text_elements_checked = checked;
  out.stats.text_on_image_or_gradient = unknown;
  out.stats.lowest_contrast = worst;

  // 2. Horizontal overflow.
  const docW = document.documentElement.clientWidth;
  if (document.documentElement.scrollWidth > docW + 1) {
    const culprits = [...document.querySelectorAll("body *")].filter((el) => {
      const r = el.getBoundingClientRect(); return visible(el) && r.right > docW + 1 && getComputedStyle(el).position !== "fixed";
    });
    const leaf = culprits.filter((el) => !culprits.some((o) => o !== el && el.contains(o))).slice(0, 3);
    add("error", "overflow", "page scrolls sideways: content is " + document.documentElement.scrollWidth + "px in a " + docW + "px viewport", leaf[0]);
    leaf.slice(1).forEach((el) => add("warn", "overflow", "also extends past the viewport", el));
  }

  // 2b. Layout breakage a code read misses: text drawn over other text, text spilling out of its
  //     own box, and long text squeezed into a sliver (the signature of a collapsed grid).
  const textBox = (el) => {
    let l = Infinity, t = Infinity, r = -Infinity, b = -Infinity;
    for (const n of el.childNodes) {
      if (n.nodeType !== 3 || !n.textContent.trim()) continue;
      const rg = document.createRange(); rg.selectNodeContents(n);
      for (const q of rg.getClientRects()) if (q.width > 1 && q.height > 1) { l = Math.min(l, q.left); t = Math.min(t, q.top); r = Math.max(r, q.right); b = Math.max(b, q.bottom); }
    }
    return r > l ? { left: l, top: t, right: r, bottom: b, width: r - l, height: b - t } : null;
  };
  const clippedBy = (el) => { for (let p = el.parentElement; p && p !== document.body; p = p.parentElement) if (/(hidden|clip|auto|scroll)/.test(getComputedStyle(p).overflowX)) return true; return false; };
  const blocks = [];
  for (const el of textEls) {
    const cs = getComputedStyle(el);
    if (/(absolute|fixed|sticky)/.test(cs.position) || cs.display === "contents" || cs.writingMode.startsWith("vertical")) continue;
    if (el.closest("[aria-hidden='true']")) continue;
    const tb = textBox(el); if (!tb) continue;
    let txt = ""; for (const n of el.childNodes) if (n.nodeType === 3) txt += n.textContent;
    blocks.push({ el, cs, tb, box: el.getBoundingClientRect(), txt: txt.trim().replace(/\s+/g, " ") });
  }
  let overlaps = 0, spills = 0, squeezed = 0;
  for (let i = 0; i < blocks.length; i++) for (let j = i + 1; j < blocks.length; j++) {
    const a = blocks[i], b = blocks[j];
    if (a.el.contains(b.el) || b.el.contains(a.el)) continue;
    // A line's box is taller than its glyphs (more so with tight display leading), so compare the
    // middle band of each text box, roughly where the letters are drawn.
    const ink = (q) => ({ top: q.top + q.height * 0.22, bottom: q.bottom - q.height * 0.22 });
    const ia = ink(a.tb), ib = ink(b.tb);
    const w = Math.min(a.tb.right, b.tb.right) - Math.max(a.tb.left, b.tb.left);
    const h = Math.min(ia.bottom, ib.bottom) - Math.max(ia.top, ib.top);
    if (w <= 4 || h <= 4) continue;
    if (w * h / Math.min(a.tb.width * (ia.bottom - ia.top), b.tb.width * (ib.bottom - ib.top)) > 0.3) {
      overlaps++;
      if (overlaps <= 3) add("error", "layout", 'text drawn over other text: "' + a.txt.slice(0, 24) + '" and "' + b.txt.slice(0, 24) + '"', b.el);
    }
  }
  for (const b of blocks) {
    if (b.cs.display === "inline") continue;
    const cl = b.box.left + parseFloat(b.cs.borderLeftWidth), cr = b.box.right - parseFloat(b.cs.borderRightWidth);
    if (b.cs.overflowX === "visible" && (b.tb.right > cr + 2 || b.tb.left < cl - 2) && !clippedBy(b.el)) {
      spills++; if (spills <= 3) add("warn", "layout", 'text spills out of its box by ' + Math.round(Math.max(b.tb.right - cr, cl - b.tb.left)) + 'px: "' + b.txt.slice(0, 28) + '"', b.el);
    }
    if (docW >= 900 && b.txt.length >= 24 && b.box.width < 110) {
      squeezed++; if (squeezed <= 3) add("error", "layout", Math.round(b.box.width) + 'px-wide column holding "' + b.txt.slice(0, 28) + '": a grid has probably collapsed', b.el);
    }
  }
  out.stats.text_overlaps = overlaps;

  // 3. Touch targets (only meaningful on narrow viewports): under 24px fails WCAG 2.5.8; under 44px
  //    breaks this skill's rule for touch layouts. Links inside running text are exempt.
  const interactive = [...document.querySelectorAll("a[href], button, input:not([type=hidden]), select, textarea, [role=button], [tabindex]:not([tabindex='-1'])")].filter(visible);
  out.stats.interactive_elements = interactive.length;
  if (docW <= 600) {
    let tiny = 0, small = 0;
    for (const el of interactive) {
      let r = el.getBoundingClientRect();
      if (r.right <= 0 || r.left >= docW || (r.width <= 1 && r.height <= 1)) continue;   // off-screen skip links, visually hidden
      const cs = getComputedStyle(el);
      const own = (el.textContent || "").trim().length;
      if (cs.display === "inline" && el.parentElement && el.parentElement.textContent.trim().length > own + 12) continue;
      const lab = el.labels && el.labels[0];
      if (lab && lab.contains(el)) r = lab.getBoundingClientRect();
      const w = Math.round(r.width), h = Math.round(r.height);
      if (w < 24 || h < 24) { tiny++; if (tiny <= 5) add("warn", "target-size", "tap target " + w + "x" + h + "px, under the 24px minimum", el); }
      else if (w < 44 || h < 44) { small++; if (small <= 5) add("warn", "target-size", "tap target " + w + "x" + h + "px, under 44px for touch", el); }
    }
    if (tiny > 5 || small > 5) add("warn", "target-size", (tiny + small) + " small tap targets in total");
    out.stats.small_targets = tiny + small;
  }

  // 4. Headings.
  const hs = [...document.querySelectorAll("h1,h2,h3,h4,h5,h6")].filter(visible);
  const h1 = hs.filter((h) => h.tagName === "H1").length;
  if (h1 === 0) add("warn", "headings", "no visible h1");
  if (h1 > 1) add("warn", "headings", h1 + " visible h1 elements");
  let prev = 0;
  for (const h of hs) { const l = +h.tagName[1]; if (prev && l > prev + 1) add("warn", "headings", "heading level jumps h" + prev + " to h" + l, h); prev = l; }

  // 5. Images, names, language.
  document.querySelectorAll("img:not([alt])").forEach((el) => add("error", "alt", "img without alt attribute", el));
  interactive.filter((el) => el.matches("a, button, [role=button]")).forEach((el) => {
    const name = (el.getAttribute("aria-label") || el.textContent || el.getAttribute("title") || "").trim() || [...el.querySelectorAll("img[alt]")].map((i) => i.alt).join("");
    if (!name) add("error", "name", "link or button with no accessible name", el);
  });
  document.querySelectorAll("input:not([type=hidden]):not([type=submit]):not([type=button]), select, textarea").forEach((el) => {
    const labelled = el.labels?.length || el.getAttribute("aria-label") || el.getAttribute("aria-labelledby") || el.getAttribute("title");
    if (!labelled) add("error", "label", "form field without a label", el);
  });
  if (!document.documentElement.getAttribute("lang")) add("warn", "lang", "<html> has no lang attribute");

  // 6. Fonts that were requested but did not load.
  const failed = [...document.fonts].filter((f) => f.status === "error").map((f) => f.family.replace(/"/g, ""));
  [...new Set(failed)].forEach((f) => add("warn", "fonts", "font failed to load: " + f + " (fallback in use)"));

  // 6b. Families the text asks for that are not available at all (a missing font link, a typo):
  //     measure text in that family at the weight and style the page uses, against the fallback.
  const GENERIC = /^(serif|sans-serif|monospace|cursive|fantasy|system-ui|ui-[a-z]+|emoji|math|fangsong|-apple-system|blinkmacsystemfont|inherit|initial)$/i;
  const SYSTEM = new Set(["arial", "helvetica", "helvetica neue", "georgia", "times new roman", "times", "courier new", "courier", "menlo", "monaco",
    "consolas", "segoe ui", "sf pro", "sf pro text", "sf pro display", "sf mono", "verdana", "tahoma", "trebuchet ms", "impact", "avenir", "avenir next",
    "futura", "gill sans", "optima", "palatino", "baskerville", "didot", "hoefler text", "charter", "iowan old style", "roboto", "ubuntu", "cantarell",
    "noto sans", "liberation sans", "dejavu sans", "arial narrow"]);
  const used = new Map();
  for (const el of textEls) {
    const cs = getComputedStyle(el);
    const fam = cs.fontFamily.split(",")[0].trim().replace(/^["']|["']$/g, "");
    if (!fam || GENERIC.test(fam) || SYSTEM.has(fam.toLowerCase()) || failed.includes(fam)) continue;
    if (!used.has(fam)) used.set(fam, new Set());
    used.get(fam).add(cs.fontStyle + " " + cs.fontWeight);
  }
  const ctx2d = document.createElement("canvas").getContext("2d"), PROBE = "mmmmmmmmmmlliWW@#0123";
  const tw = (f) => { ctx2d.font = f; return ctx2d.measureText(PROBE).width; };
  for (const [fam, variants] of used) {
    const ok = [...variants].some((v) => tw(v + ' 72px "' + fam + '", monospace') !== tw(v + " 72px monospace") || tw(v + ' 72px "' + fam + '", serif') !== tw(v + " 72px serif"));
    if (!ok) add("warn", "fonts", "font not available: " + fam + " (no web font loaded it; the fallback is what renders)");
  }

  // 7. System consistency: count distinct values actually rendered.
  const all = [...document.querySelectorAll("body *")].filter(visible);
  const sets = { font_sizes: new Set(), font_families: new Set(), text_colors: new Set(), radii: new Set(), shadows: new Set() };
  for (const el of all) {
    const cs = getComputedStyle(el);
    if ([...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim())) {
      // Inline code, keys and super/subscripts are sized relative to their parent; they are not scale steps.
      if (!el.matches("code, kbd, samp, sup, sub, small") || el.matches("pre code")) sets.font_sizes.add(cs.fontSize); sets.font_families.add(cs.fontFamily.split(",")[0].replace(/["']/g, "").trim()); sets.text_colors.add(cs.color);
    }
    // Decorative shapes (inside aria-hidden or role=img) are illustration, not part of the component system.
    const decorative = el.closest("[aria-hidden='true'], [role='img'], svg");
    if (!decorative && cs.borderTopLeftRadius !== "0px") sets.radii.add(cs.borderTopLeftRadius);
    if (!decorative && cs.boxShadow !== "none") sets.shadows.add(cs.boxShadow);
  }
  for (const [k, v] of Object.entries(sets)) out.stats["distinct_" + k] = v.size;
  out.stats.font_families = [...sets.font_families];
  if (sets.font_sizes.size > 12) add("warn", "scale", sets.font_sizes.size + " distinct font sizes rendered; a type scale usually needs 6 to 9");
  if (sets.font_families.size > 3) add("warn", "scale", sets.font_families.size + " font families rendered: " + [...sets.font_families].join(", "));
  if (sets.radii.size > 5) add("warn", "scale", sets.radii.size + " distinct corner radii rendered");

  // 8. Motion that keeps running although the user asked for reduced motion (the audit always emulates it).
  const running = document.getAnimations().filter((a) => a.playState === "running" && a.effect &&
    (a.effect.getComputedTiming().iterations === Infinity || a.effect.getComputedTiming().endTime > 1000));
  if (running.length) {
    const names = [...new Set(running.map((a) => a.animationName || a.transitionProperty || "animation"))].slice(0, 4);
    add("warn", "motion", running.length + " animation(s) still running with prefers-reduced-motion: reduce (" + names.join(", ") + ")", running[0].effect.target);
  }

  // 9. Viewport meta and page weight hints.
  if (!document.querySelector("meta[name=viewport]")) add("error", "viewport", "no <meta name=viewport>; mobile browsers will zoom out");
  out.stats.page_height = document.documentElement.scrollHeight;
  return JSON.stringify(out);
})()`;

// Focus visibility: tab through the first elements and compare styles before/after focus.
const FOCUS_AUDIT = String.raw`(async () => {
  const els = [...document.querySelectorAll("a[href], button, input:not([type=hidden]), select, textarea, [tabindex]:not([tabindex='-1'])")]
    .filter((el) => { const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0; }).slice(0, 25);
  const snap = (el) => { const c = getComputedStyle(el); return [c.outlineStyle, c.outlineWidth, c.outlineColor, c.boxShadow, c.backgroundColor, c.color, c.borderColor, c.textDecorationLine].join("|"); };
  let invisible = 0; const where = [];
  for (const el of els) {
    const before = snap(el); el.focus({ focusVisible: true });
    await new Promise((r) => requestAnimationFrame(() => r()));
    const after = snap(el);
    if (document.activeElement === el && before === after) { invisible++; if (where.length < 5) where.push(el.tagName.toLowerCase() + (el.id ? "#" + el.id : "") + " '" + (el.textContent || el.value || "").trim().slice(0, 30) + "'"); }
    el.blur();
  }
  return JSON.stringify({ tested: els.length, invisible, where });
})()`;

// ---------- CDP plumbing ----------
async function launch() {
  const profile = mkdtempSync(join(tmpdir(), "dr-audit-"));
  const flags = ["--headless=new", "--remote-debugging-port=0", `--user-data-dir=${profile}`, "--hide-scrollbars",
    "--no-first-run", "--no-default-browser-check", "--disable-gpu", "about:blank"];
  if (process.getuid && process.getuid() === 0) flags.unshift("--no-sandbox");
  const proxy = process.env.HTTPS_PROXY || process.env.https_proxy;
  if (proxy) flags.unshift(`--proxy-server=${proxy}`);
  const proc = spawn(chrome, flags, { stdio: ["ignore", "ignore", "pipe"] });
  const wsUrl = await new Promise((res, rej) => {
    let buf = "";
    const t = setTimeout(() => rej(new Error("Chrome did not start within 20s")), 20000);
    proc.stderr.on("data", (d) => {
      buf += d; const m = buf.match(/DevTools listening on (ws:\/\/\S+)/);
      if (m) { clearTimeout(t); res(m[1]); }
    });
    proc.on("exit", (c) => rej(new Error("Chrome exited with code " + c)));
  });
  return { proc, profile, wsUrl };
}

function connect(wsUrl) {
  const ws = new WebSocket(wsUrl);
  let id = 0; const pending = new Map(); const listeners = [];
  ws.onmessage = (ev) => {
    const msg = JSON.parse(ev.data);
    if (msg.id && pending.has(msg.id)) {
      const { res, rej } = pending.get(msg.id); pending.delete(msg.id);
      msg.error ? rej(new Error(msg.error.message)) : res(msg.result);
    } else listeners.forEach((l) => l(msg));
  };
  const send = (method, params = {}, sessionId) => new Promise((res, rej) => {
    const m = { id: ++id, method, params }; if (sessionId) m.sessionId = sessionId;
    pending.set(m.id, { res, rej }); ws.send(JSON.stringify(m));
  });
  const once = (method, sessionId) => new Promise((res) => {
    const l = (msg) => { if (msg.method === method && (!sessionId || msg.sessionId === sessionId)) { listeners.splice(listeners.indexOf(l), 1); res(msg.params); } };
    listeners.push(l);
  });
  return new Promise((res, rej) => { ws.onopen = () => res({ ws, send, once }); ws.onerror = () => rej(new Error("WebSocket connection to Chrome failed")); });
}

async function auditAt(cdp, width, scheme) {
  const { targetId } = await cdp.send("Target.createTarget", { url: "about:blank" });
  const { sessionId } = await cdp.send("Target.attachToTarget", { targetId, flatten: true });
  const s = (m, p) => cdp.send(m, p, sessionId);
  await s("Page.enable"); await s("Runtime.enable");
  const consoleErrors = [];
  const onMsg = (msg) => {
    if (msg.sessionId !== sessionId) return;
    if (msg.method === "Runtime.exceptionThrown") consoleErrors.push(msg.params.exceptionDetails.exception?.description?.split("\n")[0] || msg.params.exceptionDetails.text);
    if (msg.method === "Runtime.consoleAPICalled" && msg.params.type === "error") consoleErrors.push(msg.params.args.map((a) => a.value ?? a.description).join(" "));
  };
  cdp.ws.addEventListener("message", (ev) => onMsg(JSON.parse(ev.data)));
  const mobile = width <= 600;
  await s("Emulation.setDeviceMetricsOverride", { width, height: mobile ? 844 : 900, deviceScaleFactor: 1, mobile });
  await s("Emulation.setEmulatedMedia", { features: [{ name: "prefers-reduced-motion", value: "reduce" }, { name: "prefers-color-scheme", value: scheme }] });
  const loaded = cdp.once("Page.loadEventFired", sessionId);
  const nav = await s("Page.navigate", { url });
  if (nav.errorText) throw new Error("navigation failed: " + nav.errorText);
  await Promise.race([loaded, new Promise((r) => setTimeout(r, 15000))]);
  await new Promise((r) => setTimeout(r, WAIT));
  await s("Runtime.evaluate", { expression: "document.fonts.ready.then(() => 1)", awaitPromise: true });
  const r1 = await s("Runtime.evaluate", { expression: PAGE_AUDIT, returnByValue: true });
  if (r1.exceptionDetails) throw new Error("audit script failed: " + (r1.exceptionDetails.exception?.description?.split("\n").slice(0, 2).join(" ") || r1.exceptionDetails.text));
  const res = JSON.parse(r1.result.value);
  const r2 = await s("Runtime.evaluate", { expression: FOCUS_AUDIT, awaitPromise: true, returnByValue: true });
  const focus = JSON.parse(r2.result.value);
  res.stats.focus_tested = focus.tested;
  if (focus.invisible) res.issues.push({ level: "error", rule: "focus", msg: `${focus.invisible} of ${focus.tested} focusable elements show no visible change on focus`, where: focus.where.join("; ") });
  consoleErrors.slice(0, 5).forEach((e) => res.issues.push({ level: "warn", rule: "console", msg: "page error: " + e, where: null }));
  if (opt.shots) {
    mkdirSync(opt.shots, { recursive: true });
    const h = Math.min(res.stats.page_height || 900, 4000);
    await s("Emulation.setDeviceMetricsOverride", { width, height: h, deviceScaleFactor: 1, mobile });
    await new Promise((r) => setTimeout(r, 300));
    const shot = await s("Page.captureScreenshot", { format: "png" });
    const file = join(opt.shots, `${basename(opt.target).replace(/\.[a-z]+$/i, "").replace(/[^A-Za-z0-9._-]+/g, "_").slice(0, 60)}-${width}${scheme === "dark" ? "-dark" : ""}.png`);
    writeFileSync(file, Buffer.from(shot.data, "base64"));
    res.stats.screenshot = file;
  }
  await cdp.send("Target.closeTarget", { targetId });
  return { width, scheme, ...res };
}

let browser;
try {
  browser = await launch();
  const cdp = await connect(browser.wsUrl);
  const runs = [];
  for (const sc of opt.schemes) for (const w of opt.widths) runs.push(await auditAt(cdp, w, sc));
  cdp.ws.close();
  const counts = { error: 0, warn: 0 };
  runs.forEach((r) => r.issues.forEach((i) => counts[i.level]++));
  const report = { target: url, verified: "rendered in headless Chrome", widths: opt.widths, schemes: opt.schemes, counts, runs };
  if (opt.json) console.log(JSON.stringify(report, null, 2));
  else {
    console.log(`DesignRange rendered audit: ${url}`);
    for (const r of runs) {
      const st = r.stats;
      console.log(`\n@ ${r.width}px${r.scheme === "dark" ? " dark" : ""}  ${r.issues.length ? r.issues.length + " finding(s)" : "no findings"}`);
      console.log(`  checked ${st.text_elements_checked} text elements (${st.text_on_image_or_gradient} over images/gradients, not measured); lowest contrast ${st.lowest_contrast ? st.lowest_contrast.ratio + ":1" : "n/a"}`);
      console.log(`  rendered: ${st.distinct_font_sizes} font sizes, ${st.distinct_font_families} families (${st.font_families.join(", ")}), ${st.distinct_text_colors} text colours, ${st.distinct_radii} radii, ${st.distinct_shadows} shadows`);
      for (const i of r.issues) console.log(`  [${i.level}] ${i.rule}: ${i.msg}${i.where ? "  <- " + i.where : ""}`);
      if (st.screenshot) console.log(`  screenshot: ${st.screenshot}`);
    }
    console.log(`\nTotal: ${counts.error} error(s), ${counts.warn} warning(s). Look at the screenshots too: this audit measures, it does not judge taste.`);
  }
  const fail = opt.failOn === "error" ? counts.error > 0 : opt.failOn === "warn" ? counts.error + counts.warn > 0 : false;
  process.exitCode = fail ? 1 : 0;
} catch (e) {
  console.error("audit_render: " + e.message + ". Visual verification not performed.");
  process.exitCode = 3;
} finally {
  if (browser) { browser.proc.kill(); setTimeout(() => { try { rmSync(browser.profile, { recursive: true, force: true }); } catch {} }, 300); }
}
