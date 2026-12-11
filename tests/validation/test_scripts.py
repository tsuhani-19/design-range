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


class ScanCorrectnessTests(unittest.TestCase):
    def signals(self, report, group):
        return {s["signal"] for s in report["signals"] if s["group"] == group}

    def test_broken_layout_fixture(self):
        """Regression: bugs that shipped in a real test run must be caught by the scanner."""
        _, rep = run_scan(os.path.join(FIX, "broken-layout.html"))
        self.assertEqual(self.signals(rep, "correctness"),
                         {"invalid_font_shorthand", "subgrid_with_display_contents", "missing_viewport_meta"})
        self.assertIn("missing_lang", self.signals(rep, "accessibility"))

    def test_valid_shorthand_is_not_flagged(self):
        r = scan_design.scan_text("a{font: inherit} b{font: 600 17px/1 sans-serif} c{font-family: inherit}")
        self.assertEqual(r["invalid_font_shorthand"], 0)
        self.assertEqual(scan_design.scan_text("a{font: 600 17px/1 inherit}")["invalid_font_shorthand"], 1)

    def test_subgrid_alone_is_fine(self):
        self.assertEqual(scan_design.scan_text("s{grid-template-columns: subgrid}")["subgrid_with_display_contents"], 0)

    def test_raw_hex_ignores_token_blocks(self):
        css = "<style>:root{--a:#111111;--b:#222222;--c:#333333} .x{color:var(--a)} @media (min-width:1px){.y{color:var(--b)}}</style>"
        self.assertEqual(scan_design.scan_text(css)["raw_hex_in_components"], 0)
        self.assertEqual(scan_design.scan_text("<style>.x{color:#111111;background:#222222}</style>")["raw_hex_in_components"], 2)

    def test_demos_have_no_correctness_signals(self):
        ddir = os.path.join(ROOT, "demos")
        for f in sorted(os.listdir(ddir)):
            if f.endswith(".html") and f != "index.html":
                _, rep = run_scan(os.path.join(ddir, f))
                with self.subTest(demo=f):
                    self.assertEqual(self.signals(rep, "correctness"), set(), rep["signals"])

    def test_fail_on_correctness(self):
        with redirect_stdout(io.StringIO()):
            self.assertEqual(scan_design.main([os.path.join(FIX, "broken-layout.html"), "--fail-on", "correctness"]), 1)
            self.assertEqual(scan_design.main([os.path.join(ROOT, "demos", "saas-swiss.html"), "--fail-on", "correctness"]), 0)


def _render_available():
    try:
        import check_render
        import playwright  # noqa: F401
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            check_render.launch(p).close()
        return True
    except Exception:  # noqa: BLE001
        return False


class RenderCheckTests(unittest.TestCase):
    def test_usage_errors(self):
        res = subprocess.run([sys.executable, os.path.join(SCRIPTS, "check_render.py"), "/nonexistent.html"], capture_output=True, text=True)
        self.assertEqual(res.returncode, 2)
        res = subprocess.run([sys.executable, os.path.join(SCRIPTS, "check_render.py"), os.path.join(FIX, "broken-layout.html"), "--widths", "abc"], capture_output=True, text=True)
        self.assertEqual(res.returncode, 2)

    @unittest.skipUnless(_render_available(), "playwright + a Chromium/Chrome are not available")
    def test_broken_fixture_fails_and_demo_passes(self):
        bad = subprocess.run([sys.executable, os.path.join(SCRIPTS, "check_render.py"), os.path.join(FIX, "broken-layout.html")], capture_output=True, text=True)
        self.assertEqual(bad.returncode, 1, bad.stdout + bad.stderr)
        self.assertIn("collapsed grid", bad.stdout)
        for demo in ("saas-swiss.html", "dashboard-command-center.html", "fintech-premium.html"):
            good = subprocess.run([sys.executable, os.path.join(SCRIPTS, "check_render.py"), os.path.join(ROOT, "demos", demo)], capture_output=True, text=True)
            with self.subTest(demo=demo):
                self.assertEqual(good.returncode, 0, good.stdout + good.stderr)


HOOK = os.path.join(ROOT, "hooks", "ui_prompt_reminder.py")


def run_hook(stdin_text, env=None):
    e = dict(os.environ)
    e.pop("DESIGN_RANGE_HOOK", None)
    e.update(env or {})
    return subprocess.run([sys.executable, HOOK], input=stdin_text, capture_output=True, text=True, env=e)


class PromptHookTests(unittest.TestCase):
    def prompt(self, text, env=None):
        return run_hook(json.dumps({"prompt": text}), env)

    def test_ui_prompts_get_a_reminder(self):
        for text in ("Build a landing page for a CI tool for monorepos. Single HTML file.",
                     "make the dashboard look better", "design a login screen",
                     "redesign our pricing page", "style the page with tailwind"):
            with self.subTest(text=text):
                res = self.prompt(text)
                self.assertEqual(res.returncode, 0)
                out = json.loads(res.stdout)["hookSpecificOutput"]
                self.assertEqual(out["hookEventName"], "UserPromptSubmit")
                self.assertIn("design-range", out["additionalContext"])

    def test_other_prompts_stay_quiet(self):
        for text in ("fix the null pointer in auth.py", "take a screenshot of the terminal",
                     "refactor the css build pipeline", "explain how a hash map works",
                     "/design-range build a pricing page", "use design-range for this landing page"):
            with self.subTest(text=text):
                res = self.prompt(text)
                self.assertEqual(res.returncode, 0)
                self.assertEqual(res.stdout.strip(), "")

    def test_never_fails_on_bad_input(self):
        for raw in ("", "not json", "[]", json.dumps({"prompt": 5}), json.dumps({})):
            with self.subTest(raw=raw):
                res = run_hook(raw)
                self.assertEqual(res.returncode, 0)
                self.assertEqual(res.stdout.strip(), "")

    def test_existing_design_file_changes_the_reminder(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            open(os.path.join(d, "DESIGN.md"), "w").write("# Design direction\n")
            res = run_hook(json.dumps({"prompt": "add a pricing page", "cwd": d}))
            self.assertEqual(res.returncode, 0)
            text = json.loads(res.stdout)["hookSpecificOutput"]["additionalContext"]
            self.assertIn("DESIGN.md", text)
            self.assertIn("do not pick a new style", text)
        with tempfile.TemporaryDirectory() as d:
            res = run_hook(json.dumps({"prompt": "add a pricing page", "cwd": d}))
            text = json.loads(res.stdout)["hookSpecificOutput"]["additionalContext"]
            self.assertNotIn("do not pick a new style", text)

    def test_opt_out(self):
        res = self.prompt("build a landing page", {"DESIGN_RANGE_HOOK": "off"})
        self.assertEqual(res.returncode, 0)
        self.assertEqual(res.stdout.strip(), "")

    def test_hooks_json_points_at_the_script(self):
        cfg = json.load(open(os.path.join(ROOT, "hooks", "hooks.json"), encoding="utf-8"))
        cmd = cfg["hooks"]["UserPromptSubmit"][0]["hooks"][0]["command"]
        self.assertIn("${CLAUDE_PLUGIN_ROOT}/hooks/ui_prompt_reminder.py", cmd)


class ScreenshotScriptTests(unittest.TestCase):
    def test_usage_error(self):
        res = subprocess.run(["bash", os.path.join(SCRIPTS, "screenshot.sh")], capture_output=True, text=True)
        self.assertEqual(res.returncode, 2)

    def test_bash_syntax(self):
        res = subprocess.run(["bash", "-n", os.path.join(SCRIPTS, "screenshot.sh")], capture_output=True, text=True)
        self.assertEqual(res.returncode, 0, res.stderr)


if __name__ == "__main__":
    unittest.main()
