#!/usr/bin/env python3
"""Unit tests for the skill's helper scripts. Standard library unittest only.

Run: python3 -m unittest discover -s tests/validation -p "test_*.py"
"""
import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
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
            with open(os.path.join(sdir, f), encoding="utf-8") as fh:
                text = fh.read()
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

    def test_dr_allow_justifies_reflex_but_not_accessibility(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "page.css")
            with open(p, "w") as fh:
                fh.write("/* dr-allow: gradient, motion_without_reduced_motion */\n"
                         ".a{background:linear-gradient(#000,#fff)} .b{background:linear-gradient(red,blue)}\n"
                         ".c{animation: spin 1s infinite}\n")
            code, rep = run_scan(p)
            self.assertNotIn("gradient", self.signals(rep))
            self.assertIn("gradient", {x["signal"] for x in rep["justified"]})
            self.assertIn("motion_without_reduced_motion", self.signals(rep, "accessibility"))
            with redirect_stdout(io.StringIO()):
                self.assertEqual(scan_design.main([p, "--fail-on", "reflex"]), 0)

    def test_allow_needs_every_contributing_file(self):
        with tempfile.TemporaryDirectory() as d:
            for name, head in (("a.css", "/* dr-allow: gradient */"), ("b.css", "")):
                with open(os.path.join(d, name), "w") as fh:
                    fh.write(head + ".x{background:linear-gradient(#000,#fff)}")
            _, rep = run_scan(d)
            self.assertIn("gradient", self.signals(rep))

    def test_allow_flag_and_bad_allow(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "x.css")
            with open(p, "w") as fh:
                fh.write(".a{background:linear-gradient(#000,#fff)} .b{background:radial-gradient(red,blue)}")
            buf = io.StringIO()
            with redirect_stdout(buf):
                scan_design.main([p, "--json", "--allow", "gradient"])
            self.assertEqual(json.loads(buf.getvalue())["signals"], [])
            with redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(scan_design.main([p, "--allow", "outline_removed_without_focus_visible"]), 2)

    def test_hard_shadows_patterns_masks_and_fallback_fonts_are_not_reflexes(self):
        css = (".a{box-shadow:5px 5px 0 #000} .b{box-shadow:4px 4px 0 var(--x)} .c{box-shadow:inset 0 1px 0 #fff}"
               ".d{box-shadow:0 0 0 1px red} .e{background:radial-gradient(circle,#000 2px,transparent 2.6px) 0 0/14px 14px}"
               ".f{background:linear-gradient(#ccc 1px,transparent 1px)} .g{mask-image:linear-gradient(90deg,transparent,#000)}"
               ".h{-webkit-mask-image:linear-gradient(90deg,transparent,#000)}"
               "body{font-family:system-ui,-apple-system,'Segoe UI',Roboto,sans-serif}")
        r = scan_design.scan_text(css)
        self.assertEqual(r["shadow"], 0)
        self.assertEqual(r["gradient"], 0)
        self.assertEqual(r["_fonts"], {})
        soft = scan_design.scan_text(".a{box-shadow:0 10px 30px rgba(0,0,0,.2)} body{font-family:Inter,sans-serif}")
        self.assertEqual(soft["shadow"], 1)
        self.assertIn("Inter", soft["_fonts"])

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
            with open(os.path.join(d, "DESIGN.md"), "w", encoding="utf-8") as fh:
                fh.write("# Design direction\n")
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
        with open(os.path.join(ROOT, "hooks", "hooks.json"), encoding="utf-8") as fh:
            cfg = json.load(fh)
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


import shutil  # noqa: E402
import tempfile  # noqa: E402

import tokens  # noqa: E402

RENDER = os.path.join(ROOT, "tests", "fixtures", "render")
AUDIT = os.path.join(SCRIPTS, "audit_render.mjs")


def _chrome():
    if os.environ.get("CHROME_PATH") and os.path.exists(os.environ["CHROME_PATH"]):
        return os.environ["CHROME_PATH"]
    for n in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser"):
        if shutil.which(n):
            return shutil.which(n)
    mac = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    return mac if os.path.exists(mac) else None


def _node22():
    node = shutil.which("node")
    if not node:
        return None
    out = subprocess.run([node, "-e", "console.log(typeof WebSocket)"], capture_output=True, text=True)
    return node if out.stdout.strip() == "function" else None


class TokensTests(unittest.TestCase):
    CSS = """
    :root {
      --surface: #ffffff; --surface-alt: #f4f4f4;
      --text: #111111; --text-muted: #6b6b6b;
      --accent: #1d4e89; --link: var(--accent);
      --radius-md: 4px; --space-4: 1rem;
      --font-sans: "Inter Tight", system-ui, sans-serif;
      --dur-fast: 120ms; --ease-out: cubic-bezier(0.2, 0, 0, 1);
    }
    .x { --ignored: red; }
    """

    def test_extract_reads_root_only(self):
        t = tokens.extract(self.CSS)
        self.assertIn("--surface", t)
        self.assertNotIn("--ignored", t)
        self.assertEqual(len(t), 11)

    def test_dtcg_types_and_aliases(self):
        d = tokens.to_dtcg(tokens.extract(self.CSS))
        self.assertEqual(d["color"]["surface"], {"$value": "#ffffff", "$type": "color"})
        self.assertEqual(d["color"]["link"]["$value"], "#1d4e89")
        self.assertIn("alias", d["color"]["link"]["$description"])
        self.assertEqual(d["size"]["radius-md"]["$value"], {"value": 4.0, "unit": "px"})
        self.assertEqual(d["duration"]["dur-fast"]["$value"], {"value": 120.0, "unit": "ms"})
        self.assertEqual(d["easing"]["ease-out"]["$value"], [0.2, 0, 0, 1])
        self.assertEqual(d["font"]["font-sans"]["$value"][0], "Inter Tight")

    def test_tailwind_has_no_self_reference(self):
        out = tokens.to_tailwind(tokens.extract(self.CSS))
        self.assertTrue(out.startswith("@theme inline {"))
        for line in out.splitlines():
            if ": var(" in line:
                name, ref = line.strip().rstrip(";").split(": var(")
                self.assertNotEqual(name, ref.rstrip(")"), line)
        self.assertIn("--color-surface: var(--surface);", out)

    def test_check_flags_low_body_contrast(self):
        t = tokens.extract(":root { --surface: #ffffff; --text: #aaaaaa; --text-muted: #cccccc; }")
        problems, notes, pairs = tokens.check(t)
        self.assertEqual(len(pairs), 2)
        self.assertEqual(len(problems), 1)          # body text fails
        self.assertTrue(any("muted" in n for n in notes))  # muted reported as a note

    def test_cli_on_demos(self):
        demos = os.path.join(ROOT, "demos")
        for f in sorted(os.listdir(demos)):
            if f.endswith(".html") and f != "index.html":
                with redirect_stdout(io.StringIO()):
                    self.assertEqual(tokens.main([os.path.join(demos, f), "--format", "check"]), 0, f)

    def test_cli_usage(self):
        self.assertEqual(tokens.main(["/nonexistent.css"]), 2)

    def test_every_style_token_set_passes_check(self):
        sdir = os.path.join(SCRIPTS, "..", "references", "styles")
        for f in sorted(os.listdir(sdir)):
            with redirect_stdout(io.StringIO()):
                self.assertEqual(tokens.main([os.path.join(sdir, f), "--format", "check"]), 0, f)

    def test_mode_pairing(self):
        t = tokens.extract(":root { --surface: #fff; --surface-deep: #111; --text: #111; --on-deep: #fff; }")
        problems, _, pairs = tokens.check(t)
        self.assertEqual(problems, [])
        self.assertEqual({(a, b) for a, b, _, _ in pairs}, {("--text", "--surface"), ("--on-deep", "--surface-deep")})


@unittest.skipUnless(_chrome() and _node22(), "needs Chrome and Node 22+")
class RenderAuditTests(unittest.TestCase):
    def audit(self, path, *extra):
        env = dict(os.environ, DR_WAIT_MS="300")
        res = subprocess.run([_node22(), AUDIT, path, "--json", *extra], capture_output=True, text=True, env=env, timeout=120)
        return res.returncode, json.loads(res.stdout) if res.stdout.strip() else None

    def test_defects_fixture_fires_every_rule(self):
        code, rep = self.audit(os.path.join(RENDER, "defects.html"))
        self.assertEqual(code, 0)
        desktop, mobile = rep["runs"]
        expect_both = {"contrast", "focus", "headings", "alt", "name", "label", "lang", "scale", "motion"}
        self.assertTrue(expect_both <= {i["rule"] for i in desktop["issues"]})
        self.assertTrue(expect_both | {"overflow", "target-size"} <= {i["rule"] for i in mobile["issues"]})
        self.assertNotIn("overflow", {i["rule"] for i in desktop["issues"]})

    def test_clean_fixture_passes_strictly(self):
        code, rep = self.audit(os.path.join(RENDER, "clean.html"), "--fail-on", "warn")
        self.assertEqual(code, 0, rep and rep["runs"])
        self.assertEqual(rep["counts"], {"error": 0, "warn": 0})
        self.assertGreaterEqual(rep["runs"][0]["stats"]["lowest_contrast"]["ratio"], 4.5)

    def test_fail_on_error_exit_code(self):
        code, _ = self.audit(os.path.join(RENDER, "defects.html"), "--fail-on", "error")
        self.assertEqual(code, 1)

    def test_dark_scheme_is_audited_separately(self):
        path = os.path.join(RENDER, "dark-only.html")
        code, rep = self.audit(path, "--scheme", "both", "--widths", "1440")
        self.assertEqual([r["scheme"] for r in rep["runs"]], ["light", "dark"])
        light, dark = rep["runs"]
        self.assertEqual(light["issues"], [])
        self.assertIn("contrast", {i["rule"] for i in dark["issues"]})
        code, _ = self.audit(path, "--scheme", "light", "--fail-on", "error")
        self.assertEqual(code, 0)
        code, _ = self.audit(path, "--scheme", "dark", "--fail-on", "error")
        self.assertEqual(code, 1)

    def test_reduced_motion_respected_by_clean_fixture(self):
        _, rep = self.audit(os.path.join(RENDER, "clean.html"), "--widths", "390")
        self.assertNotIn("motion", {i["rule"] for i in rep["runs"][0]["issues"]})

    def test_bad_scheme_is_usage_error(self):
        res = subprocess.run([_node22(), AUDIT, os.path.join(RENDER, "clean.html"), "--scheme", "sepia"], capture_output=True, text=True)
        self.assertEqual(res.returncode, 2)

    def test_missing_viewport_is_reported(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "noviewport.html")
            with open(p, "w") as fh:
                fh.write('<!DOCTYPE html><html lang="en"><title>x</title><h1>Hi</h1></html>')
            _, rep = self.audit(p, "--widths", "390")
            self.assertIn("viewport", {i["rule"] for i in rep["runs"][0]["issues"]})

    def test_screenshots_written(self):
        with tempfile.TemporaryDirectory() as d:
            _, rep = self.audit(os.path.join(RENDER, "clean.html"), "--shots", d)
            files = sorted(os.listdir(d))
            self.assertEqual(files, ["clean-1440.png", "clean-390.png"])
            with open(os.path.join(d, files[0]), "rb") as fh:
                self.assertEqual(fh.read(8), b"\x89PNG\r\n\x1a\n")


class RenderAuditLayerTests(unittest.TestCase):
    """1.3 checks: what is painted behind text, layout breakage, 44px targets, missing fonts."""

    def audit(self, path, *extra):
        env = dict(os.environ, DR_WAIT_MS="300")
        res = subprocess.run([_node22(), AUDIT, path, "--json", *extra], capture_output=True, text=True, env=env, timeout=120)
        return res.returncode, json.loads(res.stdout) if res.stdout.strip() else None

    def page(self, d, body, css=""):
        p = os.path.join(d, "t.html")
        with open(p, "w", encoding="utf-8") as fh:
            fh.write('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
                     "<title>t</title><style>body{margin:0;font:16px/1.5 sans-serif;color:#111;background:#fff} a:focus-visible,button:focus-visible{outline:3px solid #111}"
                     + css + "</style></head><body><main><h1>T</h1>" + body + "</main></body></html>")
        return p

    @unittest.skipUnless(_chrome() and _node22(), "needs Chrome and Node 22+")
    def test_text_over_a_sibling_shape_and_faded_text_are_measured(self):
        _, rep = self.audit(os.path.join(RENDER, "layers.html"), "--widths", "1440")
        issues = [i for i in rep["runs"][0]["issues"] if i["rule"] == "contrast"]
        by_where = {i["where"].split(" > ")[-1]: i["msg"] for i in issues}
        self.assertEqual(set(by_where), {"p.over-disc", "p.faded"})
        self.assertIn("1.55:1", by_where["p.over-disc"])
        self.assertIn("over a shape", by_where["p.over-disc"])
        self.assertIn("faded by opacity 0.35", by_where["p.faded"])
        self.assertRegex(by_where["p.faded"], r"text 1\.9\d:1")   # #333 at 35% on white is 1.98:1

    @unittest.skipUnless(_chrome() and _node22(), "needs Chrome and Node 22+")
    def test_collapsed_grid_and_overlapping_text_are_caught(self):
        code, rep = self.audit(os.path.join(FIX, "broken-layout.html"), "--fail-on", "error")
        self.assertEqual(code, 1)
        msgs = [i["msg"] for r in rep["runs"] for i in r["issues"] if i["rule"] == "layout"]
        self.assertTrue(any("collapsed" in m for m in msgs), msgs)
        self.assertTrue(any("drawn over other text" in m for m in msgs), msgs)

    @unittest.skipUnless(_chrome() and _node22(), "needs Chrome and Node 22+")
    def test_touch_targets_44_with_exemptions(self):
        with tempfile.TemporaryDirectory() as d:
            p = self.page(d, '<button style="height:36px;width:120px">Save draft</button>'
                             '<p>Read the <a href="#">privacy notice</a> before you continue with the rest of this form.</p>'
                             '<label style="display:inline-flex;width:44px;height:44px;align-items:center;justify-content:center">'
                             '<input type="checkbox" aria-label="Select row" style="width:16px;height:16px;margin:0"></label>'
                             '<a class="skip" href="#x" style="position:absolute;left:-999px">Skip</a>')
            _, rep = self.audit(p, "--widths", "390")
            targets = [i for i in rep["runs"][0]["issues"] if i["rule"] == "target-size"]
            self.assertEqual(len(targets), 1, targets)
            self.assertIn("120x36px, under 44px", targets[0]["msg"])

    @unittest.skipUnless(_chrome() and _node22(), "needs Chrome and Node 22+")
    def test_font_that_never_loaded_is_reported(self):
        with tempfile.TemporaryDirectory() as d:
            p = self.page(d, "<p class=f>Set in a font that no link loads.</p>", ".f{font-family:'Fraunces Missing Display',serif}")
            _, rep = self.audit(p, "--widths", "1440")
            msgs = [i["msg"] for i in rep["runs"][0]["issues"] if i["rule"] == "fonts"]
            self.assertTrue(any("Fraunces Missing Display" in m for m in msgs), msgs)

    @unittest.skipUnless(_chrome() and _node22(), "needs Chrome and Node 22+")
    def test_text_inside_a_picture_is_exempt(self):
        with tempfile.TemporaryDirectory() as d:
            p = self.page(d, '<div role="img" aria-label="Poster" style="background:#fff;padding:20px"><b style="color:#eee">Poster title</b></div>')
            _, rep = self.audit(p, "--widths", "1440")
            self.assertNotIn("contrast", {i["rule"] for i in rep["runs"][0]["issues"]})
            self.assertEqual(rep["runs"][0]["stats"]["text_in_pictures"], 1)


class AuditScriptBasics(unittest.TestCase):
    @unittest.skipUnless(shutil.which("node"), "needs node")
    def test_usage_and_syntax(self):
        res = subprocess.run(["node", AUDIT], capture_output=True, text=True)
        self.assertEqual(res.returncode, 2)
        self.assertEqual(subprocess.run(["node", "--check", AUDIT]).returncode, 0)

    @unittest.skipUnless(shutil.which("node"), "needs node")
    def test_no_browser_exit_code(self):
        env = {"PATH": os.path.dirname(shutil.which("node")) + ":/nonexistent", "CHROME_PATH": "/nonexistent/chrome", "HOME": os.environ.get("HOME", "/tmp")}
        res = subprocess.run(["node", AUDIT, os.path.join(RENDER, "clean.html")], capture_output=True, text=True, env=env)
        if res.returncode != 3:
            self.skipTest("a browser is installed next to node; cannot simulate its absence")
        self.assertIn("Visual verification not performed", res.stderr)


class AllDemosRenderClean(unittest.TestCase):
    @unittest.skipUnless(_chrome() and _node22() and os.environ.get("DR_FULL"), "set DR_FULL=1 (slow: renders every demo)")
    def test_every_demo_has_no_rendered_findings(self):
        demos = os.path.join(ROOT, "demos")
        for f in sorted(os.listdir(demos)):
            if f.endswith(".html"):
                with open(os.path.join(demos, f), encoding="utf-8") as fh:
                    text = fh.read()
                scheme = "both" if "prefers-color-scheme: dark" in text else "light"
                res = subprocess.run([_node22(), AUDIT, os.path.join(demos, f), "--json", "--fail-on", "warn", "--scheme", scheme],
                                     capture_output=True, text=True, timeout=180)
                self.assertEqual(res.returncode, 0, f + ": " + res.stdout[-800:])

    @unittest.skipUnless(_render_available() and os.environ.get("DR_FULL"), "set DR_FULL=1 and install Playwright (slow: renders every demo)")
    def test_every_demo_passes_check_render(self):
        demos = os.path.join(ROOT, "demos")
        for f in sorted(os.listdir(demos)):
            if f.endswith(".html"):
                res = subprocess.run([sys.executable, os.path.join(SCRIPTS, "check_render.py"), os.path.join(demos, f)],
                                     capture_output=True, text=True, timeout=180)
                with self.subTest(demo=f):
                    self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
                    self.assertNotIn("[warn]", res.stdout)
