#!/usr/bin/env python3
"""DesignRange anti-repetition scanner. Standard library only.

Counts heuristic signals of default, repetitive UI patterns in front-end source files
(HTML, CSS, SCSS, JS/TS, JSX/TSX, Vue, Svelte, Astro). The output is a list of things to
JUSTIFY or CHANGE, not errors: a gradient in a Retro-futurism page is fine; a gradient
nobody can explain is not.

Usage:
  scan_design.py <file-or-dir> [...]           # human-readable report
  scan_design.py src/ --json                   # machine-readable
  scan_design.py src/ --fail-on accessibility  # exit 1 if any signal in that group fires (reflex|consistency|accessibility|correctness|any)
  scan_design.py src/ --allow gradient,shadow  # treat these reflex signals as justified

Groups: reflex (justify or change), consistency (tokens, spacing, numerals), accessibility (floor),
correctness (CSS that is probably broken). A clean scan does NOT mean a correct page: layout bugs only show
up when the page is rendered (see audit_render.mjs, check_render.py and screenshot.sh).

Justifying a signal: write `dr-allow: gradient, shadow` in a comment in the file (for example in
the Design Brief's "Deliberate exceptions" line). A signal counts as justified only when every
file that contributes to it allows it. Justified signals are reported separately and never trip
--fail-on. Accessibility and correctness signals cannot be allowed: they are the floor.

Exit codes: 0 = scan completed, 1 = --fail-on group fired, 2 = usage error / nothing scanned.
"""
import argparse
import json
import os
import re
import sys

EXTS = {".html", ".htm", ".css", ".scss", ".sass", ".less", ".js", ".jsx", ".ts", ".tsx",
        ".vue", ".svelte", ".astro", ".mdx"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", ".nuxt", ".svelte-kit", "coverage",
             ".output", "vendor", ".turbo", ".vercel"}

OVERUSED_FONTS = ["Inter", "Poppins", "Roboto", "Montserrat", "Open Sans"]
DEFAULT_ACCENT_HEX = ["#6366f1", "#4f46e5", "#8b5cf6", "#7c3aed", "#a855f7", "#9333ea", "#6d28d9"]
EMOJI_RE = re.compile("[\U0001F300-\U0001FAFF☀-➿]")


def count(pattern, text, flags=re.IGNORECASE):
    return len(re.findall(pattern, text, flags))


# A colour that stops at N px and turns transparent at once (or within a pixel) draws a pattern
# (dots, lines, grids, split fills), which is a background technique rather than a gradient look.
HARD_STOP_RE = re.compile(r"\d+(?:\.\d+)?px\s*,\s*transparent\s+\d+(?:\.\d+)?px|transparent\s+(\d+(?:\.\d+)?)px\s*,|\b0\s+\d+%\s*,\s*[^,]+\s+\d+%\s+100%", re.I)
LEN_RE = re.compile(r"^-?\d*\.?\d+(?:px|rem|em)?$")


def soft_shadow_decls(text):
    """Count box-shadow declarations that contain at least one outer shadow with a blur radius.

    Hard offset shadows (blur 0, as in Neo-brutalist or Memphis buttons) and inset lines are a
    different technique from the soft elevation reflex, so they are not counted."""
    n = 0
    for m in re.finditer(r"box-shadow\s*:\s*([^;}]+)", text, re.I):
        value = re.sub(r"\([^()]*\)", "()", m.group(1))  # flatten rgba(...) and var(...)
        for layer in value.split(","):
            toks = layer.split()
            if not toks or toks[0] == "none" or "inset" in toks:
                continue
            lengths = [t for t in toks if LEN_RE.match(t)]
            if len(lengths) >= 3 and float(re.sub(r"[a-z]+$", "", lengths[2]) or 0) > 0:
                n += 1
                break
    return n


def first_family_uses(name, text):
    """Occurrences of a font name used as a primary family, not as a fallback after a comma."""
    n = 0
    for m in re.finditer(r"[\"'\s(=+:]" + re.escape(name) + r"(?![\w-])", text):
        before = text[:m.start() + 1].rstrip(" \t\"'")
        if not before.endswith(","):
            n += 1
    return n


def gradient_calls(text):
    """Yield the argument text of each (non-repeating) linear/radial/conic-gradient( ... ) call."""
    for m in re.finditer(r"(?<!repeating-)(?:linear|radial|conic)-gradient\(", text, re.I):
        depth, i = 1, m.end()
        while i < len(text) and depth:
            depth += {"(": 1, ")": -1}.get(text[i], 0)
            i += 1
        yield text[m.end():i - 1]


HEX_RE = re.compile(r"#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})\b")
TOKEN_BLOCK_RE = re.compile(r"(?:^|})\s*(?::root|html|\.dark|\.light|\[data-theme[^\]]*\]|\[data-mode[^\]]*\])[^{}]*\{[^{}]*\}", re.I)
CUSTOM_PROP_RE = re.compile(r"--[\w-]+\s*:[^;}{]*[;}]?")


def style_text(text):
    """CSS inside <style> tags and style="" attributes for HTML; the whole text for CSS-like files."""
    if "<html" in text.lower() or "<style" in text.lower():
        blocks = re.findall(r"<style[^>]*>(.*?)</style>", text, re.I | re.S)
        blocks += re.findall(r"style\s*=\s*\"([^\"]*)\"", text, re.I)
        return "\n".join(blocks)
    return text


def raw_hex_in_components(text):
    """Hex colours used outside token declarations (:root / theme blocks / --custom-properties)."""
    css = re.sub(r"/\*.*?\*/", "", style_text(text), flags=re.S)
    css = TOKEN_BLOCK_RE.sub("}", css)
    css = CUSTOM_PROP_RE.sub("", css)
    return len(HEX_RE.findall(css))


def scan_text(text):
    s = {}
    # Hard-stop gradients that draw patterns (grid lines, split fills) are a background technique, not a gradient look.
    # Gradients inside mask-image are masks (fading a pattern or an image edge), not a gradient look.
    unmasked = re.sub(r"(?:-webkit-)?mask(?:-image)?\s*:[^;}]*", "", text, flags=re.I)
    gradients = sum(1 for args in gradient_calls(unmasked) if not HARD_STOP_RE.search(args))
    s["gradient"] = gradients + count(r"\bbg-gradient-to-[a-z]+\b", text) + count(r"\bbg-(?:linear|radial|conic)-", text)
    s["gradient_text"] = count(r"background-clip\s*:\s*text", text) + count(r"\bbg-clip-text\b", text)
    s["glass"] = count(r"backdrop-filter\s*:", text) + count(r"\bbackdrop-blur(?:-[a-z0-9]+)?\b", text)
    radius_px = [float(v) for v in re.findall(r"border-radius\s*:\s*(\d+(?:\.\d+)?)px", text, re.I)]
    radius_rem = [float(v) * 16 for v in re.findall(r"border-radius\s*:\s*(\d+(?:\.\d+)?)rem", text, re.I)]
    s["large_radius"] = sum(1 for v in radius_px + radius_rem if v >= 16) + count(r"\brounded-(?:2xl|3xl)\b", text)
    s["shadow"] = soft_shadow_decls(text) + count(r"\bshadow-(?:sm|md|lg|xl|2xl)\b", text) + count(r"\bshadow\b(?=[\s\"'])", text, 0)
    s["blur_decoration"] = count(r"filter\s*:\s*blur\(\s*(?:[3-9]\d|\d{3,})px", text) + count(r"\bblur-(?:2xl|3xl)\b", text)
    s["card_class"] = count(r"class(?:Name)?\s*=\s*[\"'{`][^\"'`]*\bcard\b", text)
    fonts = {}
    for f in OVERUSED_FONTS:
        n = first_family_uses(f, text) + count(r"family=" + f.replace(" ", r"\+") + r"\b", text)
        if n:
            fonts[f] = n
    s["overused_font"] = sum(fonts.values())
    s["default_accent"] = count(r"\b(?:bg|text|from|to|via|border|ring)-(?:indigo|violet|purple)-\d{2,3}\b", text) + \
        sum(count(re.escape(h), text) for h in DEFAULT_ACCENT_HEX)
    s["generic_cta_pair"] = 1 if (re.search(r">\s*Get started\s*<", text, re.I) and re.search(r">\s*Learn more\s*<", text, re.I)) else 0
    headings = re.findall(r"<h[1-6][^>]*>(.*?)</h[1-6]>", text, re.I | re.S)
    s["emoji_heading"] = sum(1 for h in headings if EMOJI_RE.search(h))
    s["arbitrary_spacing"] = count(r"\b(?:p|px|py|pt|pb|pl|pr|m|mx|my|mt|mb|ml|mr|gap)-\[\d+(?:\.\d+)?px\]", text)
    spacing_vals = re.findall(r"(?:padding|margin|gap)(?:-[a-z]+)?\s*:\s*([^;}{]+)", text, re.I)
    px = set()
    for v in spacing_vals:
        px.update(re.findall(r"(\d+(?:\.\d+)?)px", v))
    s["_spacing_px_values"] = sorted(px, key=float)
    # Colour/opacity-only transitions are fine under reduced motion; flag movement: keyframes, animations,
    # and transitions that involve transform/position/size or "all".
    moving_transition = re.search(r"transition(?:-property)?\s*:[^;}]*\b(?:all|transform|translate|scale|rotate|top|left|right|bottom|width|height|margin)\b", text, re.I)
    has_motion = bool(moving_transition or re.search(r"animation\s*:|@keyframes|\banimate-(?!none)[a-z]|\btransition-(?:all|transform)\b", text, re.I))
    has_reduced = bool(re.search(r"prefers-reduced-motion|motion-safe:|motion-reduce:", text, re.I))
    s["motion_without_reduced_motion"] = 1 if (has_motion and not has_reduced) else 0
    outline_none = count(r"outline\s*:\s*(?:none|0)\b", text) + count(r"\boutline-none\b", text)
    has_focus_visible = bool(re.search(r":focus-visible|focus-visible:", text, re.I))
    s["outline_removed_without_focus_visible"] = outline_none if (outline_none and not has_focus_visible) else 0
    # Correctness: CSS that is probably silently broken.
    # `font: 600 17px/1 inherit` is invalid (inherit is only legal as the sole value), so the browser drops the whole rule.
    s["invalid_font_shorthand"] = sum(
        1 for v in re.findall(r"(?<![-\w])font\s*:\s*([^;}{\"']*)", text, re.I)
        if re.search(r"\binherit\b", v, re.I) and re.sub(r"!important", "", v, flags=re.I).strip().lower() != "inherit")
    # subgrid needs a real grid parent; a display:contents wrapper in between collapses the layout.
    s["subgrid_with_display_contents"] = 1 if (re.search(r"\bsubgrid\b", text, re.I) and re.search(r"display\s*:\s*contents", text, re.I)) else 0
    is_html = bool(re.search(r"<html[\s>]", text, re.I))
    s["missing_viewport_meta"] = 1 if (is_html and not re.search(r"<meta[^>]+name\s*=\s*[\"']viewport", text, re.I)) else 0
    s["missing_lang"] = 1 if (is_html and not re.search(r"<html[^>]*\blang\s*=", text, re.I)) else 0
    # Consistency: raw hex in component rules instead of semantic tokens.
    s["raw_hex_in_components"] = raw_hex_in_components(text)
    # Accessibility / consistency flags decided across the whole scan (see main): file-level facts only.
    s["_interactive"] = bool(re.search(r"<(?:button|a\s|input|select|textarea)\b|\bonClick\b|@click", text, re.I))
    s["_focus_style"] = bool(re.search(r":focus-visible|:focus\b|focus-visible:|focus:", text, re.I))
    s["_table"] = bool(re.search(r"<table\b|<Table\b", text))
    s["_tabular"] = bool(re.search(r"tabular-nums|\btnum\b", text, re.I))
    s["_fonts"] = fonts
    return s


SIGNALS = [
    # key, group, threshold (fires when count >= threshold), message
    ("gradient", "reflex", 2, "Gradients: justify as material, light, data or scrim; otherwise use solid/tonal surfaces."),
    ("gradient_text", "reflex", 1, "Gradient text: justify (brand/direction) or use solid colour and scale."),
    ("glass", "reflex", 1, "Glassmorphism/backdrop-filter: justify (controls over variable imagery) and check contrast and paint cost."),
    ("large_radius", "reflex", 5, "Many large radii (>=16px): confirm the direction is soft; otherwise use a smaller radius scale."),
    ("shadow", "reflex", 4, "Many shadows: reserve elevation for floating elements; use borders/tone elsewhere."),
    ("blur_decoration", "reflex", 1, "Large blur filters (orbs/glows): justify meaning or remove."),
    ("card_class", "reflex", 6, "Many card containers: are items independent units? Consider lists, tables, storytelling."),
    ("overused_font", "reflex", 1, "Overused default font: fine if the project already uses it or neutrality is the point; otherwise choose for the direction."),
    ("default_accent", "reflex", 3, "Default indigo/violet/purple accent: justify as brand or choose an accent from the product's subject."),
    ("generic_cta_pair", "reflex", 1, "'Get started' + 'Learn more' pair: write specific action labels; reconsider the generic hero."),
    ("emoji_heading", "reflex", 1, "Emoji in headings: usually decoration; remove unless part of the brand voice."),
    ("arbitrary_spacing", "consistency", 3, "Arbitrary spacing values: map to the spacing scale."),
    ("motion_without_reduced_motion", "accessibility", 1, "Motion present but no prefers-reduced-motion handling."),
    ("outline_removed_without_focus_visible", "accessibility", 1, "Focus outline removed without a :focus-visible replacement."),
    ("no_focus_style", "accessibility", 1, "Interactive elements but no :focus-visible/:focus style anywhere in the scan: define a visible focus ring."),
    ("missing_lang", "accessibility", 1, "<html> has no lang attribute (screen readers and hyphenation need it)."),
    ("no_tabular_numerals", "consistency", 1, "A table but no tabular-nums anywhere: numeric columns will not align."),
    ("raw_hex_in_components", "consistency", 8, "Many raw hex colours outside token blocks: reference semantic tokens (var(--accent)) instead."),
    ("invalid_font_shorthand", "correctness", 1, "font: shorthand containing `inherit` among other values is invalid and the whole declaration is dropped. Use font-family/size/weight separately."),
    ("subgrid_with_display_contents", "correctness", 1, "subgrid together with display:contents: a contents wrapper is not a grid parent, so subgrid children collapse. Make the wrapper a grid or place children directly."),
    ("missing_viewport_meta", "correctness", 1, "No <meta name=\"viewport\">: mobile browsers will render at desktop width."),
]


ALLOW_RE = re.compile(r"dr-allow\s*:\s*([a-z_]+(?:\s*,\s*[a-z_]+)*)", re.I)
GROUP_OF = {k: g for k, g, *_ in SIGNALS}
GROUP_OF["spacing_variety"] = "consistency"


def allowed_in(text):
    """Signals a file declares as deliberate, via `dr-allow: a, b`. Accessibility and correctness signals are ignored."""
    out = set()
    for m in ALLOW_RE.finditer(text):
        out.update(x.strip().lower() for x in m.group(1).split(","))
    return {x for x in out if GROUP_OF.get(x) in ("reflex", "consistency")}


def iter_files(paths):
    for p in paths:
        if os.path.isfile(p):
            yield p
        elif os.path.isdir(p):
            for root, dirs, files in os.walk(p):
                dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
                for f in files:
                    if os.path.splitext(f)[1].lower() in EXTS:
                        yield os.path.join(root, f)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Heuristic scan for repetitive/default UI signals.")
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--fail-on", choices=["reflex", "consistency", "accessibility", "correctness", "any"],
                    help="exit 1 if a signal in this group fires (for CI)")
    ap.add_argument("--allow", default="", help="comma-separated reflex/consistency signals to treat as justified")
    a = ap.parse_args(argv)

    totals = {k: 0 for k, *_ in SIGNALS}
    any_interactive = any_focus = any_table = any_tabular = False
    per_file = {}
    fonts = {}
    spacing = set()
    allow_cli = {x.strip().lower() for x in a.allow.split(",") if x.strip()}
    bad = sorted(x for x in allow_cli if GROUP_OF.get(x) not in ("reflex", "consistency"))
    if bad:
        print(f"--allow accepts reflex and consistency signals only (not: {', '.join(bad)})", file=sys.stderr)
        return 2
    file_allows = {}
    spacing_files = []
    files = list(iter_files(a.paths))
    if not files:
        print("No front-end files found to scan.", file=sys.stderr)
        return 2
    for f in files:
        try:
            with open(f, encoding="utf-8", errors="replace") as fh:
                text = fh.read()
        except OSError:
            continue
        r = scan_text(text)
        any_interactive |= r["_interactive"]; any_focus |= r["_focus_style"]
        any_table |= r["_table"]; any_tabular |= r["_tabular"]
        for k in totals:
            if k in r:
                totals[k] += r[k]
        for name, n in r["_fonts"].items():
            fonts[name] = fonts.get(name, 0) + n
        spacing.update(r["_spacing_px_values"])
        if r["_spacing_px_values"]:
            spacing_files.append(f)
        file_allows[f] = allowed_in(text) | allow_cli
        hits = {k: r[k] for k in totals if r.get(k)}
        if hits:
            per_file[f] = hits

    totals["no_focus_style"] = 1 if (any_interactive and not any_focus) else 0
    totals["no_tabular_numerals"] = 1 if (any_table and not any_tabular) else 0
    fired = []
    for key, group, threshold, msg in SIGNALS:
        if totals[key] >= threshold:
            fired.append({"signal": key, "group": group, "count": totals[key], "threshold": threshold, "message": msg})
    if len(spacing) > 14:
        fired.append({"signal": "spacing_variety", "group": "consistency", "count": len(spacing), "threshold": 15,
                      "message": f"{len(spacing)} distinct px spacing values; consolidate into a scale."})

    def justified(sig):
        contributors = spacing_files if sig == "spacing_variety" else [f for f, h in per_file.items() if h.get(sig)]
        return bool(contributors) and all(sig in file_allows.get(f, set()) for f in contributors)

    justified_list = [x for x in fired if justified(x["signal"])]
    fired = [x for x in fired if not justified(x["signal"])]

    report = {"files_scanned": len(files), "signals": fired, "justified": justified_list, "totals": totals, "fonts": fonts,
              "distinct_spacing_px": sorted(spacing, key=float), "per_file": per_file}

    if a.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"DesignRange scan: {len(files)} file(s)")
        if not fired:
            print("No unjustified signals above threshold. (Still review the rendered page.)")
        for s in fired:
            print(f"  [{s['group']}] {s['signal']}: {s['count']} (threshold {s['threshold']})\n      {s['message']}")
        for s in justified_list:
            print(f"  [justified] {s['signal']}: {s['count']} (declared with dr-allow)")
        if fonts:
            print("  fonts seen: " + ", ".join(f"{k}×{v}" for k, v in sorted(fonts.items())))
        print("Signals are prompts to justify or change, not verdicts.")

    if a.fail_on:
        if any(s["group"] == a.fail_on or a.fail_on == "any" for s in fired):
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
