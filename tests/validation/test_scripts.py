#!/usr/bin/env python3
"""Unit tests for the skill's helper scripts. Standard library unittest only.

Run: python3 -m unittest discover -s tests/validation -p "test_*.py"
"""
import io
import json
import os
import subprocess
import sys
import unittest
from contextlib import redirect_stdout

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SCRIPTS = os.path.join(ROOT, "skills", "design-range", "scripts")
FIX = os.path.join(ROOT, "tests", "fixtures", "scan")
sys.path.insert(0, SCRIPTS)

import contrast  # noqa: E402
import scan_design  # noqa: E402


def run_scan(*paths):
    buf = io.StringIO()
    with redirect_stdout(buf):
        code = scan_design.main([*paths, "--json"])
    return code, json.loads(buf.getvalue())


class ContrastTests(unittest.TestCase):
    def test_black_on_white_is_21(self):
        self.assertAlmostEqual(contrast.ratio("#000000", "#ffffff"), 21.0, places=2)

    def test_symmetry(self):
        self.assertAlmostEqual(contrast.ratio("#5f5a52", "#fbf8f3"), contrast.ratio("#fbf8f3", "#5f5a52"))

    def test_known_threshold(self):
        # #767676 on white is the classic AA boundary (~4.54:1); #777777 falls just below (~4.48:1)
        self.assertGreaterEqual(contrast.ratio("#767676", "#ffffff"), 4.5)
        self.assertLess(contrast.ratio("#777777", "#ffffff"), 4.5)

    def test_short_hex(self):
        self.assertAlmostEqual(contrast.ratio("#fff", "#000"), 21.0, places=2)

    def test_grades(self):
        self.assertEqual(contrast.grade(7.1), "AAA")
        self.assertEqual(contrast.grade(4.6), "AA")
        self.assertEqual(contrast.grade(3.2), "AA-large")
        self.assertEqual(contrast.grade(2.0), "FAIL")

    def test_invalid_hex(self):
        with self.assertRaises(ValueError):
            contrast.parse_hex("blue")

    def test_cli_exit_codes(self):
        ok = subprocess.run([sys.executable, os.path.join(SCRIPTS, "contrast.py"), "#111111", "#ffffff"], capture_output=True)
        bad = subprocess.run([sys.executable, os.path.join(SCRIPTS, "contrast.py"), "#aaaaaa", "#ffffff"], capture_output=True)
        usage = subprocess.run([sys.executable, os.path.join(SCRIPTS, "contrast.py")], capture_output=True)
        self.assertEqual((ok.returncode, bad.returncode, usage.returncode), (0, 1, 2))

    def test_style_token_blocks_pass_body_contrast(self):
        """Every style's primary --text on --surface must pass AA (4.5:1)."""
        import re
        sdir = os.path.join(ROOT, "skills", "design-range", "references", "styles")
        for f in sorted(os.listdir(sdir)):
            text = open(os.path.join(sdir, f), encoding="utf-8").read()
            block = text.split("## Color direction", 1)[1].split("```css", 1)[1].split("```", 1)[0]
            block = re.sub(r"/\*.*?\*/", "", block, flags=re.S)  # ignore alternative palettes in comments
            toks = dict(re.findall(r"(--[\w-]+)\s*:\s*(#[0-9a-fA-F]{6})", block))
            fg = toks.get("--text") or toks.get("--ink")
            bg = toks.get("--surface")
            if not (fg and bg):
                continue  # e.g. monochromatic uses var() references
            with self.subTest(style=f):
                self.assertGreaterEqual(contrast.ratio(fg, bg), 4.5)
            muted = toks.get("--text-muted")
            if muted:
                with self.subTest(style=f, token="--text-muted"):
                    self.assertGreaterEqual(contrast.ratio(muted, bg), 4.5)


class ScanTests(unittest.TestCase):
    def signals(self, report, group="reflex"):
        return {s["signal"] for s in report["signals"] if s["group"] == group}

    def test_generic_html_fires_many_reflexes(self):
        code, rep = run_scan(os.path.join(FIX, "generic-landing.html"))
        self.assertEqual(code, 0)
        fired = self.signals(rep)
        for expected in ["gradient", "gradient_text", "glass", "large_radius", "shadow", "blur_decoration",
                         "card_class", "overused_font", "default_accent", "generic_cta_pair", "emoji_heading"]:
            self.assertIn(expected, fired)
        self.assertIn("outline_removed_without_focus_visible", self.signals(rep, "accessibility"))
        self.assertIn("motion_without_reduced_motion", self.signals(rep, "accessibility"))

    def test_generic_tailwind_fires_reflexes(self):
        _, rep = run_scan(os.path.join(FIX, "generic-tailwind.tsx"))
        fired = self.signals(rep)
        for expected in ["gradient", "gradient_text", "glass", "default_accent", "blur_decoration", "generic_cta_pair"]:
            self.assertIn(expected, fired)
        self.assertIn("arbitrary_spacing", self.signals(rep, "consistency"))

    def test_demos_are_quiet(self):
        """DesignRange's own demos should trigger at most two reflex signals each, and no accessibility signals."""
        ddir = os.path.join(ROOT, "demos")
        for f in sorted(os.listdir(ddir)):
            if not f.endswith(".html") or f == "index.html":
                continue
            _, rep = run_scan(os.path.join(ddir, f))
            with self.subTest(demo=f):
                self.assertLessEqual(len(self.signals(rep)), 2, rep["signals"])
                self.assertEqual(self.signals(rep, "accessibility"), set(), rep["signals"])

    def test_fail_on_exit_code(self):
        with redirect_stdout(io.StringIO()):
            self.assertEqual(scan_design.main([os.path.join(FIX, "generic-landing.html"), "--fail-on", "accessibility"]), 1)
            self.assertEqual(scan_design.main([os.path.join(ROOT, "demos", "saas-brutalist.html"), "--fail-on", "accessibility"]), 0)

    def test_empty_path(self):
        with redirect_stdout(io.StringIO()), redirect_stdout(io.StringIO()):
            self.assertEqual(scan_design.main([os.path.join(ROOT, "docs", "screenshots")]), 2)


class ScreenshotScriptTests(unittest.TestCase):
    def test_usage_error(self):
        res = subprocess.run(["bash", os.path.join(SCRIPTS, "screenshot.sh")], capture_output=True, text=True)
        self.assertEqual(res.returncode, 2)

    def test_bash_syntax(self):
        res = subprocess.run(["bash", "-n", os.path.join(SCRIPTS, "screenshot.sh")], capture_output=True, text=True)
        self.assertEqual(res.returncode, 0, res.stderr)


if __name__ == "__main__":
    unittest.main()
