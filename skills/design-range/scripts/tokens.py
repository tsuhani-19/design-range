#!/usr/bin/env python3
"""Turn the CSS custom properties of a chosen direction into other token formats.

Reads every `--name: value;` declaration inside `:root` (or the first rule that defines
custom properties) of a CSS, HTML or Markdown file, and writes one of:

  dtcg      W3C Design Tokens Community Group JSON (color, dimension, fontFamily, duration,
            cubicBezier, shadow kept as string), grouped by name prefix
  tailwind  a Tailwind CSS v4 `@theme inline { ... }` block that maps the tokens to theme namespaces
  scss      `$name: value;` variables
  check     a lint of the token set: unresolved var() references, duplicate values, and
            WCAG contrast for every text-like token against every surface-like token

Usage: tokens.py FILE [--format dtcg|tailwind|scss|check] [--selector ':root']
Exit codes: 0 ok, 1 check found problems, 2 usage or nothing found.
Standard library only.
"""
import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from contrast import ratio  # noqa: E402

DECL_RE = re.compile(r"(--[A-Za-z0-9_-]+)\s*:\s*([^;{}]+);")
HEX_RE = re.compile(r"^#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")
COLOR_FN_RE = re.compile(r"^(?:rgb|rgba|hsl|hsla|oklch|oklab|lab|lch|color)\(", re.I)
DIM_RE = re.compile(r"^-?\d*\.?\d+(px|rem|em|%|vw|vh|ch)$")
DUR_RE = re.compile(r"^\d*\.?\d+(ms|s)$")
BEZIER_RE = re.compile(r"^cubic-bezier\(([^)]+)\)$")
TEXT_HINT = re.compile(r"(^|-)(text|fg|foreground|on-)|^ink(-(muted|soft|subtle|2))?$", re.I)
# "--ink" alone is a text colour; "--ink-pink" or "--ink-blue" are print inks used as fills.
SURF_HINT = re.compile(r"(^|-)(surface|bg|background|paper|canvas|base)(-|$)", re.I)


def extract(text, selector=None):
    """Return an ordered dict of custom properties from the first matching rule block."""
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    blocks = re.finditer(r"([^{}]+)\{([^{}]*)\}", text)
    found = {}
    for m in blocks:
        sel = " ".join(m.group(1).split())
        if selector and sel.split(",")[-1].strip() != selector:
            continue
        decls = DECL_RE.findall(m.group(2))
        if not decls:
            continue
        for k, v in decls:
            found.setdefault(k, " ".join(v.split()))
        if selector or sel.endswith(":root"):
            break
    return found


def resolve(tokens, value, depth=0):
    if depth > 10:
        return value
    def sub(m):
        name, fallback = m.group(1), m.group(2)
        if name in tokens:
            return resolve(tokens, tokens[name], depth + 1)
        return fallback.strip() if fallback else m.group(0)
    return re.sub(r"var\((--[A-Za-z0-9_-]+)\s*(?:,\s*([^)]+))?\)", sub, value)


def kind(name, value):
    v = value.strip()
    if HEX_RE.match(v) or COLOR_FN_RE.match(v):
        return "color"
    if DUR_RE.match(v):
        return "duration"
    if BEZIER_RE.match(v):
        return "cubicBezier"
    if DIM_RE.match(v) or v == "0":
        return "dimension"
    if re.search(r"font|family|sans|serif|mono", name) and ("," in v or '"' in v):
        return "fontFamily"
    if re.search(r"weight", name) and re.match(r"^\d{3}$", v):
        return "fontWeight"
    return None


GROUPS = {"color": "color", "dimension": "size", "duration": "duration", "cubicBezier": "easing",
          "fontFamily": "font", "fontWeight": "font"}


def to_dtcg(tokens):
    out = {}
    for name, raw in tokens.items():
        value = resolve(tokens, raw)
        t = kind(name, value)
        group, key = GROUPS.get(t, "other"), name[2:]
        node = {"$value": value}
        if t == "dimension":
            m = re.match(r"^(-?\d*\.?\d+)(px|rem)$", value)
            node["$value"] = {"value": float(m.group(1)), "unit": m.group(2)} if m else value
            if not m:
                t = None
        elif t == "duration":
            m = re.match(r"^(\d*\.?\d+)(ms|s)$", value)
            node["$value"] = {"value": float(m.group(1)), "unit": m.group(2)}
        elif t == "cubicBezier":
            node["$value"] = [float(x) for x in BEZIER_RE.match(value).group(1).split(",")]
        elif t == "fontFamily":
            node["$value"] = [f.strip().strip('"\'') for f in value.split(",")]
        elif t == "fontWeight":
            node["$value"] = int(value)
        if t:
            node["$type"] = t
        if raw != value:
            node["$description"] = f"alias of {raw}"
        out.setdefault(group, {})[key] = node
    return out


TW_NS = [
    (re.compile(r"font|sans|serif|mono"), "font"),
    (re.compile(r"radius|round"), "radius"),
    (re.compile(r"shadow|elev"), "shadow"),
    (re.compile(r"ease"), "ease"),
    (re.compile(r"space|gap|pad|gutter"), "spacing"),
    (re.compile(r"text-(xs|sm|base|lg|xl|\d)|size|step"), "text"),
]


def to_tailwind(tokens):
    lines = ["@theme inline {"]
    for name, raw in tokens.items():
        value = resolve(tokens, raw)
        bare = name[2:]
        t = kind(name, value)
        if t == "color":
            ns = "color"
        elif t == "fontFamily":
            ns = "font"
        else:
            ns = next((n for rx, n in TW_NS if rx.search(bare)), None)
        if not ns:
            lines.append(f"  /* skipped {name}: no Tailwind theme namespace fits; keep it as a plain CSS variable */")
            continue
        key = bare if ns == "color" else (re.sub(rf"^(?:{ns}|font|radius|shadow|ease|space|text)-", "", bare) or bare)
        target = f"--{ns}-{key}"
        # A token already named like a theme variable would reference itself; inline its value instead.
        lines.append(f"  {target}: {value if target == name else f'var({name})'};")
    lines.append("}")
    lines.append("/* Keep your :root block as the source of truth; @theme only exposes the tokens as utilities. */")
    return "\n".join(lines)


def to_scss(tokens):
    return "\n".join(f"${n[2:]}: {resolve(tokens, v)};" for n, v in tokens.items())


def check(tokens):
    problems, notes = [], []
    for n, v in tokens.items():
        for ref in re.findall(r"var\((--[A-Za-z0-9_-]+)\s*\)", v):
            if ref not in tokens:
                problems.append(f"{n} references undefined {ref}")
    colors = {n: resolve(tokens, v) for n, v in tokens.items() if HEX_RE.match(resolve(tokens, v).strip())}
    by_val = {}
    for n, v in colors.items():
        by_val.setdefault(v.lower(), []).append(n)
    for v, ns in by_val.items():
        if len(ns) > 1:
            notes.append(f"{', '.join(ns)} share {v} (fine for aliases; make it explicit with var())")
    texts = [n for n in colors if TEXT_HINT.search(n[2:])]
    surfaces = [n for n in colors if SURF_HINT.search(n[2:])]
    # Text and surfaces pair by "mode" words: "--on-deep" / "--invert-text" belong on "--surface-deep" /
    # "--invert-surface"; plain "--text" belongs on plain surfaces. Unrelated pairs are not checked.
    modes = {"deep", "dark", "light", "invert", "inverse", "inverted", "accent", "brand", "contrast", "night"}
    def mode(n):
        return frozenset(w for w in n[2:].split("-") if w in modes)
    pairs = []
    for t in texts:
        for s in surfaces:
            if mode(t) != mode(s):
                continue
            r = ratio(colors[t].strip(), colors[s].strip())
            need = 4.5
            ok = r >= need
            pairs.append((t, s, r, ok))
            if not ok and "muted" not in t and "subtle" not in t:
                problems.append(f"{t} on {s} is {r:.2f}:1 (body text needs 4.5:1)")
            elif not ok:
                notes.append(f"{t} on {s} is {r:.2f}:1: use only for large or non-essential text")
    for sf in surfaces:
        if mode(sf) and not any(mode(t) == mode(sf) for t in texts):
            notes.append(f"{sf} has no matching text token (for example --on-{'-'.join(sorted(mode(sf)))}); its text contrast was not checked")
    return problems, notes, pairs


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("file")
    ap.add_argument("--format", default="dtcg", choices=["dtcg", "tailwind", "scss", "check"])
    ap.add_argument("--selector", default=None, help="rule to read, e.g. ':root' or '[data-theme=dark]'")
    a = ap.parse_args(argv)
    if not os.path.isfile(a.file):
        print(f"tokens.py: no such file: {a.file}", file=sys.stderr)
        return 2
    with open(a.file, encoding="utf-8") as fh:
        tokens = extract(fh.read(), a.selector)
    if not tokens:
        print("tokens.py: no custom properties found", file=sys.stderr)
        return 2
    if a.format == "dtcg":
        print(json.dumps(to_dtcg(tokens), indent=2))
    elif a.format == "tailwind":
        print(to_tailwind(tokens))
    elif a.format == "scss":
        print(to_scss(tokens))
    else:
        problems, notes, pairs = check(tokens)
        print(f"{len(tokens)} tokens, {len(pairs)} text/surface pairs checked")
        for t, s, r, ok in pairs:
            print(f"  {'ok  ' if ok else 'LOW '} {r:5.2f}:1  {t} on {s}")
        for n in notes:
            print(f"  note: {n}")
        for p in problems:
            print(f"  PROBLEM: {p}")
        return 1 if problems else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
