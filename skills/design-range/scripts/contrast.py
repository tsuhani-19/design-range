#!/usr/bin/env python3
"""WCAG 2.x contrast ratio checker. Standard library only.

Usage:
  contrast.py "#5f5a52" "#fbf8f3"          # one pair
  contrast.py --tokens tokens.css          # check common text/surface pairs in a CSS file
  contrast.py --tokens tokens.css --json

Exit code: 0 when all checked pairs pass AA for normal text (4.5:1), 1 otherwise, 2 on usage error.
"""
import argparse
import json
import re
import sys

HEX_RE = re.compile(r"^#?([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")
TOKEN_RE = re.compile(r"(--[a-zA-Z0-9-]+)\s*:\s*(#[0-9a-fA-F]{3,6})\b")

TEXT_TOKENS = ["--text", "--text-muted", "--ink", "--link", "--accent", "--accent-contrast"]
SURFACE_TOKENS = ["--surface", "--surface-alt", "--surface-raised", "--panel", "--pane"]


def parse_hex(value):
    m = HEX_RE.match(value.strip())
    if not m:
        raise ValueError(f"not a hex colour: {value!r}")
    h = m.group(1)
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def luminance(rgb):
    def lin(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(fg, bg):
    l1, l2 = luminance(parse_hex(fg)), luminance(parse_hex(bg))
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def grade(r):
    if r >= 7:
        return "AAA"
    if r >= 4.5:
        return "AA"
    if r >= 3:
        return "AA-large"
    return "FAIL"


def check_tokens(path):
    text = open(path, encoding="utf-8").read()
    tokens = {}
    # First definition wins (usually the light :root block).
    for name, value in TOKEN_RE.findall(text):
        tokens.setdefault(name, value)
    results = []
    for t in TEXT_TOKENS:
        for s in SURFACE_TOKENS:
            if t in tokens and s in tokens:
                if t == "--accent-contrast" and s != "--surface":
                    continue
                r = ratio(tokens[t], tokens[s])
                results.append({"fg": t, "fg_value": tokens[t], "bg": s, "bg_value": tokens[s],
                                "ratio": round(r, 2), "grade": grade(r)})
    if "--accent-contrast" in tokens and "--accent" in tokens:
        r = ratio(tokens["--accent-contrast"], tokens["--accent"])
        results.append({"fg": "--accent-contrast", "fg_value": tokens["--accent-contrast"], "bg": "--accent",
                        "bg_value": tokens["--accent"], "ratio": round(r, 2), "grade": grade(r)})
    return results


def main(argv=None):
    p = argparse.ArgumentParser(description="WCAG contrast checker")
    p.add_argument("colors", nargs="*", help="foreground and background hex colours")
    p.add_argument("--tokens", help="CSS file with custom properties to check")
    p.add_argument("--json", action="store_true", help="JSON output")
    a = p.parse_args(argv)
    try:
        if a.tokens:
            results = check_tokens(a.tokens)
            if not results:
                print("No recognised text/surface token pairs found.", file=sys.stderr)
                return 2
        elif len(a.colors) == 2:
            r = ratio(a.colors[0], a.colors[1])
            results = [{"fg": a.colors[0], "bg": a.colors[1], "ratio": round(r, 2), "grade": grade(r)}]
        else:
            p.print_usage(sys.stderr)
            return 2
    except (ValueError, OSError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    if a.json:
        print(json.dumps(results, indent=2))
    else:
        for r in results:
            fg = r["fg"] + (f" ({r['fg_value']})" if "fg_value" in r else "")
            bg = r["bg"] + (f" ({r['bg_value']})" if "bg_value" in r else "")
            print(f"{r['ratio']:>5.2f}:1  {r['grade']:<8} {fg} on {bg}")
    return 0 if all(r["ratio"] >= 4.5 for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
