#!/usr/bin/env python3
"""Repository validator for DesignRange. Standard library only (Python 3.9+).

Checks:
  1. Skill metadata against the Agent Skills specification
  2. Directory structure
  3. Reference links inside the skill (files and #anchors)
  4. Internal links across all Markdown files in the repo
  5. Visual style library completeness (>= 20 styles, required sections, CSS example)
  6. Layout library completeness (>= 30 patterns, required fields)
  7. Plugin and marketplace manifests
  8. Markdown hygiene (fences, tables, placeholders)
  9. CSS syntax in Markdown code blocks and demo pages (balanced braces/parens/strings)
 10. Demo HTML structure (tag balance) and inline JavaScript (node --check when available)
 11. Accidental duplication (repeated paragraphs across files, repeated headings in a file)
 12. Installation documentation covers every supported method, update and uninstall

Usage: python3 tests/validation/validate_repo.py [--root PATH] [--verbose]
Exit code 0 when every check passes, 1 otherwise.
"""
import argparse
import html.parser
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

ROOT_DEFAULT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SKILL_REL = "skills/design-range"
SPEC_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
STYLE_SECTIONS = ["Design philosophy", "Visual characteristics", "Suitable products", "Color direction", "Typography",
                  "Layout", "Backgrounds", "Borders and shadows", "Components", "Motion", "Common mistakes",
                  "Implementation guidance", "CSS example"]
LAYOUT_FIELDS = ["Use when", "Avoid when", "Hierarchy", "Responsive", "Structure"]
REQUIRED_FILES = [
    ".claude-plugin/plugin.json", ".claude-plugin/marketplace.json",
    f"{SKILL_REL}/SKILL.md",
    *[f"{SKILL_REL}/references/{n}.md" for n in [
        "visual-styles", "layout-patterns", "typography-systems", "color-theory", "background-techniques",
        "motion-design", "component-design", "responsive-design", "accessibility", "design-anti-patterns",
        "design-critique", "exploration-mode", "framework-adaptation", "boldness", "design-memory", "interaction-states"]],
    *[f"{SKILL_REL}/examples/{n}.md" for n in ["landing-pages", "dashboards", "developer-tools", "fintech", "portfolios", "pricing", "bold", "ecommerce"]],
    f"{SKILL_REL}/scripts/scan_design.py", f"{SKILL_REL}/scripts/contrast.py", f"{SKILL_REL}/scripts/screenshot.sh", f"{SKILL_REL}/scripts/check_render.py",
    f"{SKILL_REL}/scripts/audit_render.mjs", f"{SKILL_REL}/scripts/tokens.py", "tests/fixtures/render/defects.html", "tests/fixtures/render/clean.html", "tests/fixtures/render/dark-only.html",
    "hooks/hooks.json", "hooks/ui_prompt_reminder.py",
    "docs/COMPETITOR_RESEARCH.md", "docs/DESIGN_PHILOSOPHY.md", "docs/CONTRIBUTING.md", "docs/INSTALLATION.md",
    "docs/TESTING.md", "docs/PUBLISHING.md", "docs/ROADMAP.md",
    "README.md", "LICENSE", ".gitignore", "demos/index.html",
]
PLACEHOLDER_RE = re.compile(r"\b(TODO|TBD|FIXME|lorem ipsum|coming soon)\b", re.I)


class Report:
    def __init__(self, verbose):
        self.verbose = verbose
        self.results = []

    def check(self, group, ok, msg):
        self.results.append((group, ok, msg))
        if self.verbose or not ok:
            print(f"  {'PASS' if ok else 'FAIL'} [{group}] {msg}")

    def summary(self):
        groups = {}
        for g, ok, _ in self.results:
            p, f = groups.get(g, (0, 0))
            groups[g] = (p + bool(ok), f + (not ok))
        print("\nSummary")
        for g, (p, f) in groups.items():
            print(f"  {g:<14} {p:>4} passed  {f:>3} failed")
        failed = sum(f for _, f in groups.values())
        total = len(self.results)
        print(f"  {'TOTAL':<14} {total - failed:>4} passed  {failed:>3} failed")
        return failed == 0


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def md_files(root):
    for dp, dns, fns in os.walk(root):
        dns[:] = [d for d in dns if d not in {".git", "node_modules"}]
        for f in fns:
            if f.endswith(".md"):
                yield os.path.join(dp, f)


def strip_code(text):
    """Remove fenced code blocks and inline code so links/headings inside code are ignored."""
    text = re.sub(r"^```.*?^```", "", text, flags=re.S | re.M)
    return re.sub(r"`[^`\n]*`", "", text)


def github_slug(heading):
    s = heading.strip().lower()
    s = re.sub(r"<[^>]+>", "", s)
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


def anchors_of(path):
    text = strip_code(read(path))
    slugs, seen = set(), {}
    for m in re.finditer(r"^#{1,6}\s+(.+?)\s*#*\s*$", text, re.M):
        base = github_slug(m.group(1))
        n = seen.get(base, 0)
        slugs.add(base if n == 0 else f"{base}-{n}")
        seen[base] = n + 1
    return slugs


def parse_frontmatter(text):
    if not text.startswith("---\n"):
        return None, "missing opening ---"
    end = text.find("\n---", 4)
    if end < 0:
        return None, "missing closing ---"
    block = text[4:end]
    data, current = {}, None
    for line in block.splitlines():
        if not line.strip():
            continue
        if line.startswith("  ") and current:
            k, _, v = line.strip().partition(":")
            if not isinstance(data[current], dict):
                data[current] = {}
            data[current][k.strip()] = v.strip()
            continue
        k, sep, v = line.partition(":")
        if not sep:
            return None, f"unparseable line: {line!r}"
        current = k.strip()
        data[current] = v.strip() if v.strip() else {}
    return data, None


def unquote(v):
    if isinstance(v, str) and len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        return v[1:-1], True
    return v, False


# ---------------------------------------------------------------- checks

def check_skill_metadata(root, r):
    path = os.path.join(root, SKILL_REL, "SKILL.md")
    text = read(path)
    fm, err = parse_frontmatter(text)
    r.check("metadata", fm is not None, f"SKILL.md frontmatter parses ({err or 'ok'})")
    # Strict check: the plain-scalar rules that real YAML parsers (and the skills installer) enforce.
    fm_desc_line = next((l for l in text.split("\n---", 1)[0].splitlines() if l.startswith("description:")), "")
    fm_desc_val = fm_desc_line[len("description:"):].strip()
    if fm_desc_val and fm_desc_val[0] not in "\"'>|":
        r.check("metadata", ": " not in fm_desc_val and " #" not in fm_desc_val,
                "unquoted description has no ': ' or ' #' (YAML would reject it)")
    try:
        import yaml
        yaml.safe_load(text.split("---", 2)[1])
        r.check("metadata", True, "frontmatter parses with a strict YAML parser")
    except ImportError:
        pass
    except Exception as e:
        r.check("metadata", False, f"frontmatter fails strict YAML parse: {str(e)[:80]}")
    if fm is None:
        return
    unknown = set(fm) - SPEC_FIELDS
    r.check("metadata", not unknown, f"only Agent Skills spec fields used (unknown: {sorted(unknown) or 'none'})")
    name = fm.get("name", "")
    r.check("metadata", bool(NAME_RE.match(name)) and 1 <= len(name) <= 64, f"name '{name}' is 1-64 lowercase/digits/single hyphens")
    r.check("metadata", name == os.path.basename(os.path.join(root, SKILL_REL)), "name matches skill directory")
    desc = fm.get("description", "")
    r.check("metadata", 1 <= len(desc) <= 1024, f"description length {len(desc)} within 1-1024")
    r.check("metadata", "Use when" in desc or "use when" in desc, "description says when to use the skill")
    r.check("metadata", "<" not in desc and ">" not in desc, "description has no angle brackets")
    comp = fm.get("compatibility")
    if comp:
        r.check("metadata", 1 <= len(comp) <= 500, f"compatibility length {len(comp)} within 1-500")
    meta = fm.get("metadata", {})
    r.check("metadata", isinstance(meta, dict) and all(isinstance(v, str) for v in meta.values()),
            "metadata is a string-to-string map")
    version, quoted = unquote(meta.get("version", "")) if isinstance(meta, dict) else ("", False)
    r.check("metadata", quoted, "metadata.version is quoted (stays a string in YAML)")
    body = text[text.find("\n---", 4) + 4:]
    lines = body.count("\n")
    r.check("metadata", lines < 500, f"SKILL.md body is {lines} lines (< 500 recommended)")
    approx_tokens = int(len(re.findall(r"\S+", body)) * 1.35)
    r.check("metadata", approx_tokens < 5000, f"SKILL.md body is ~{approx_tokens} tokens (< 5000 recommended)")
    return version


def check_structure(root, r):
    for rel in REQUIRED_FILES:
        r.check("structure", os.path.isfile(os.path.join(root, rel)), f"exists: {rel}")
    nested = [p for p in os.listdir(os.path.join(root, ".claude-plugin"))]
    r.check("structure", set(nested) <= {"plugin.json", "marketplace.json", "icon.png"},
            ".claude-plugin/ holds only manifests (components live at plugin root)")
    demos = [f for f in os.listdir(os.path.join(root, "demos")) if f.endswith(".html") and f != "index.html"]
    r.check("structure", len(demos) >= 10, f"{len(demos)} demo pages (>= 10)")


LINK_RE = re.compile(r"(!?)\[([^\]]*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")


def check_links(root, r, scope_dir, group):
    anchor_cache = {}
    count = 0
    for path in md_files(scope_dir):
        text = strip_code(read(path))
        for m in LINK_RE.finditer(text):
            target = m.group(3)
            if re.match(r"^[a-z]+:", target) or target.startswith("mailto:"):
                continue
            count += 1
            file_part, _, anchor = target.partition("#")
            dest = path if not file_part else os.path.normpath(os.path.join(os.path.dirname(path), file_part))
            rel = os.path.relpath(path, root)
            if not os.path.exists(dest):
                r.check(group, False, f"{rel}: broken link -> {target}")
                continue
            if anchor and dest.endswith(".md"):
                if dest not in anchor_cache:
                    anchor_cache[dest] = anchors_of(dest)
                if anchor not in anchor_cache[dest]:
                    r.check(group, False, f"{rel}: missing anchor -> {target}")
                    continue
            r.check(group, True, f"{rel}: {target}")
    r.check(group, count > 0, f"{count} internal links checked under {os.path.relpath(scope_dir, root) or '.'}")


def check_styles(root, r):
    sdir = os.path.join(root, SKILL_REL, "references", "styles")
    files = sorted(f for f in os.listdir(sdir) if f.endswith(".md"))
    r.check("styles", len(files) >= 26, f"{len(files)} style files (>= 26)")
    index = read(os.path.join(root, SKILL_REL, "references", "visual-styles.md"))
    skill = read(os.path.join(root, SKILL_REL, "SKILL.md"))
    claimed = re.search(r"The (\d+) style files", skill)
    r.check("styles", bool(claimed) and int(claimed.group(1)) == len(files),
            f"SKILL.md style count matches the files ({claimed.group(1) if claimed else '?'} vs {len(files)})")
    claimed_all = re.search(r"comparison of all (\d+) styles", skill)
    r.check("styles", bool(claimed_all) and int(claimed_all.group(1)) == len(files), "SKILL.md 'all N styles' matches the files")
    rows = re.findall(r"^\| \[styles/([a-z0-9-]+)\.md\]", index, re.M)
    r.check("styles", sorted(rows) == sorted(f[:-3] for f in files), "visual-styles.md file table lists exactly the style files")
    css_blocks = {}
    for f in files:
        text = read(os.path.join(sdir, f))
        heads = re.findall(r"^## (.+)$", text, re.M)
        missing = [s for s in STYLE_SECTIONS if s not in heads]
        r.check("styles", not missing, f"{f}: all {len(STYLE_SECTIONS)} sections present (missing: {missing or 'none'})")
        css = re.findall(r"```css\n(.*?)```", text, re.S)
        r.check("styles", len(css) >= 2, f"{f}: has token block and CSS example ({len(css)} css blocks)")
        r.check("styles", f"styles/{f}" in index, f"{f}: listed in visual-styles.md")
        r.check("styles", f"references/styles/{f}" in skill, f"{f}: linked from SKILL.md")
        words = len(re.findall(r"\w+", text))
        r.check("styles", words >= 450, f"{f}: {words} words (>= 450, not a stub)")
        css_blocks[f] = css[-1] if css else ""
    # distinctness: CSS examples should not be near-duplicates
    def shingles(s):
        toks = re.findall(r"[a-z-]+:\s*[^;]+", s.lower())
        return set(toks)
    names = list(css_blocks)
    worst = 0.0
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            a, b = shingles(css_blocks[names[i]]), shingles(css_blocks[names[j]])
            if a and b:
                worst = max(worst, len(a & b) / len(a | b))
    r.check("styles", worst < 0.35, f"style CSS examples are distinct (max Jaccard similarity {worst:.2f} < 0.35)")


def check_layouts(root, r):
    text = read(os.path.join(root, SKILL_REL, "references", "layout-patterns.md"))
    sections = re.split(r"^## (\d+)\. ", text, flags=re.M)
    patterns = []
    for i in range(1, len(sections), 2):
        num, body = sections[i], sections[i + 1]
        title = body.splitlines()[0].strip()
        patterns.append((int(num), title, body))
    r.check("layouts", len(patterns) >= 39, f"{len(patterns)} layout patterns (>= 39)")
    skill = read(os.path.join(root, SKILL_REL, "SKILL.md"))
    claimed = re.search(r"(\d+) patterns with when/when-not", skill)
    r.check("layouts", bool(claimed) and int(claimed.group(1)) == len(patterns),
            f"SKILL.md pattern count matches ({claimed.group(1) if claimed else '?'} vs {len(patterns)})")
    chooser = text.split("## Quick chooser", 1)[1].split("\n---\n", 1)[0] if "## Quick chooser" in text else ""
    in_chooser = {int(n) for n in re.findall(r"\b(\d{1,2}) [A-Z]", chooser)}
    r.check("layouts", {p[0] for p in patterns} - in_chooser <= set(range(1, 34)),
            f"every pattern added after 33 appears in the quick chooser (missing: {sorted({p[0] for p in patterns if p[0] > 33} - in_chooser) or 'none'})")
    nums = [p[0] for p in patterns]
    r.check("layouts", nums == list(range(1, len(nums) + 1)), "patterns numbered consecutively")
    for num, title, body in patterns:
        missing = [f for f in LAYOUT_FIELDS if f"**{f}:**" not in body]
        r.check("layouts", not missing, f"{num}. {title}: fields present (missing: {missing or 'none'})")
    required = ["Split-screen hero", "Asymmetric grid", "Editorial columns", "Full-bleed image composition",
                "Typography-led hero", "Horizontal scrolling sections", "Sidebar dashboard", "Data-dense table layout",
                "Timeline layout", "Magazine grid", "Overlapping composition", "Floating navigation",
                "Sticky storytelling layout", "Terminal interface", "Command-center dashboard", "Product showcase",
                "Comparison layout", "Documentation layout", "Vertical storytelling", "Bento layout",
                "Multi-column editorial layout", "Minimalist single-column layout", "Layered visual composition",
                "Dashboard with contextual side panel", "Interactive product walkthrough"]
    titles = {p[1] for p in patterns}
    missing = [t for t in required if t not in titles]
    r.check("layouts", not missing, f"all 25 requested patterns present (missing: {missing or 'none'})")


def check_manifests(root, r, skill_version):
    try:
        plugin = json.loads(read(os.path.join(root, ".claude-plugin", "plugin.json")))
        r.check("manifest", True, "plugin.json is valid JSON")
    except ValueError as e:
        r.check("manifest", False, f"plugin.json invalid JSON: {e}")
        return
    name = plugin.get("name", "")
    r.check("manifest", bool(NAME_RE.match(name)), f"plugin name '{name}' is kebab-case")
    r.check("manifest", not re.match(r"^(claude|anthropic|anthropics|cc-plugin)-", name) and
            name not in {"claude", "anthropic", "claude-code"}, "plugin name is not reserved")
    for k in ["version", "description", "author", "license"]:
        r.check("manifest", k in plugin, f"plugin.json has '{k}'")
    r.check("manifest", plugin.get("version") == skill_version,
            f"plugin version {plugin.get('version')} matches SKILL.md metadata.version {skill_version}")
    for k in ["skills", "commands", "agents", "hooks"]:
        v = plugin.get(k)
        if isinstance(v, str):
            r.check("manifest", v.startswith("./") or v == ".", f"plugin.json {k} path starts with ./")
    try:
        mkt = json.loads(read(os.path.join(root, ".claude-plugin", "marketplace.json")))
        r.check("manifest", True, "marketplace.json is valid JSON")
    except ValueError as e:
        r.check("manifest", False, f"marketplace.json invalid JSON: {e}")
        return
    r.check("manifest", re.match(r"^[A-Za-z0-9][A-Za-z0-9._-]*$", mkt.get("name", "")) is not None, "marketplace name valid")
    r.check("manifest", isinstance(mkt.get("owner"), dict) and mkt["owner"].get("name"), "marketplace owner.name set")
    plugins = mkt.get("plugins", [])
    r.check("manifest", len(plugins) >= 1, "marketplace lists at least one plugin")
    for p in plugins:
        src = p.get("source")
        if isinstance(src, str):
            r.check("manifest", src.startswith("./") or src == ".", f"plugin '{p.get('name')}' source starts with ./")
            r.check("manifest", ".." not in src, f"plugin '{p.get('name')}' source has no '..'")
            dest = os.path.normpath(os.path.join(root, src))
            r.check("manifest", os.path.isdir(os.path.join(dest, "skills")), f"plugin '{p.get('name')}' source has skills/")
        r.check("manifest", p.get("name") == name, "marketplace entry name matches plugin.json name")


def check_markdown(root, r):
    for path in md_files(root):
        rel = os.path.relpath(path, root)
        text = read(path)
        fences = re.findall(r"^```", text, re.M)
        r.check("markdown", len(fences) % 2 == 0, f"{rel}: code fences balanced ({len(fences)})")
        prose = strip_code(text)
        ph = PLACEHOLDER_RE.findall(prose)
        r.check("markdown", not ph, f"{rel}: no placeholder text ({ph or 'none'})")
        empty_heads = re.findall(r"^#{1,6}\s*$", prose, re.M)
        r.check("markdown", not empty_heads, f"{rel}: no empty headings")
        # table column consistency
        bad = 0
        lines = prose.splitlines()
        for i in range(1, len(lines)):
            if re.match(r"^\|\s*:?-{3,}", lines[i]) and lines[i - 1].startswith("|"):
                cols = lines[i - 1].count("|")
                j = i + 1
                while j < len(lines) and lines[j].startswith("|"):
                    if lines[j].replace("\\|", "").count("|") != cols:
                        bad += 1
                    j += 1
        r.check("markdown", bad == 0, f"{rel}: table rows match header column count ({bad} mismatched)")


def css_balance_errors(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"url\(\s*\"[^\"]*\"\s*\)|url\(\s*'[^']*'\s*\)", "url()", css)
    css = re.sub(r"\"(?:\\.|[^\"\\\n])*\"|'(?:\\.|[^'\\\n])*'", "\"\"", css)
    errors = []
    if css.count("\"") % 2:
        errors.append("unbalanced quotes")
    depth_b = depth_p = 0
    for ch in css:
        if ch == "{":
            depth_b += 1
        elif ch == "}":
            depth_b -= 1
            if depth_b < 0:
                errors.append("unexpected }")
                depth_b = 0
        elif ch == "(":
            depth_p += 1
        elif ch == ")":
            depth_p -= 1
            if depth_p < 0:
                errors.append("unexpected )")
                depth_p = 0
    if depth_b:
        errors.append(f"{depth_b} unclosed {{")
    if depth_p:
        errors.append(f"{depth_p} unclosed (")
    return errors


def check_css(root, r):
    n = 0
    for path in md_files(os.path.join(root, SKILL_REL)):
        rel = os.path.relpath(path, root)
        for i, block in enumerate(re.findall(r"```css\n(.*?)```", read(path), re.S)):
            n += 1
            # token-only snippets (bare declarations) are valid fragments; wrap them for the check
            errs = css_balance_errors(block)
            r.check("css", not errs, f"{rel} css block {i + 1}: {', '.join(errs) or 'balanced'}")
    for f in sorted(os.listdir(os.path.join(root, "demos"))):
        if f.endswith(".html"):
            for i, block in enumerate(re.findall(r"<style>(.*?)</style>", read(os.path.join(root, "demos", f)), re.S)):
                n += 1
                errs = css_balance_errors(block)
                r.check("css", not errs, f"demos/{f} <style> {i + 1}: {', '.join(errs) or 'balanced'}")
    r.check("css", n > 0, f"{n} CSS blocks checked")


VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr",
        "polyline", "path", "rect", "circle", "line"}


class TagChecker(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.errors, self.ids = [], [], []

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if "id" in d:
            self.ids.append(d["id"])
        if tag not in VOID:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        d = dict(attrs)
        if "id" in d:
            self.ids.append(d["id"])

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if self.stack and self.stack[-1] == tag:
            self.stack.pop()
        elif tag in self.stack:
            while self.stack and self.stack[-1] != tag:
                t = self.stack.pop()
                if t not in {"p", "li", "td", "th", "tr", "dt", "dd", "option"}:
                    self.errors.append(f"unclosed <{t}>")
            if self.stack:
                self.stack.pop()
        else:
            self.errors.append(f"stray </{tag}>")


def check_scripts(root, r):
    node = shutil.which("node")
    sdir = os.path.join(root, SKILL_REL, "scripts")
    for f in sorted(os.listdir(sdir)):
        p = os.path.join(sdir, f)
        if f.endswith((".py", ".sh", ".mjs")):
            r.check("scripts", os.access(p, os.X_OK), f"{f}: executable bit set")
            r.check("scripts", read(p).startswith("#!"), f"{f}: has a shebang")
        if f.endswith(".py"):
            res = subprocess.run([sys.executable, "-m", "py_compile", p], capture_output=True, text=True)
            r.check("scripts", res.returncode == 0, f"{f}: compiles ({res.stderr.strip()[:120] or 'ok'})")
        if f.endswith(".mjs") and node:
            res = subprocess.run([node, "--check", p], capture_output=True, text=True)
            r.check("scripts", res.returncode == 0, f"{f}: parses ({res.stderr.strip()[:120] or 'ok'})")
        if f.endswith((".py", ".mjs", ".sh")):
            r.check("scripts", f in read(os.path.join(root, SKILL_REL, "SKILL.md")), f"{f}: documented in SKILL.md")


def check_demos(root, r):
    node = shutil.which("node")
    ddir = os.path.join(root, "demos")
    index = read(os.path.join(ddir, "index.html"))
    readme = read(os.path.join(root, "README.md"))
    pages = sorted(f for f in os.listdir(ddir) if f.endswith(".html") and f != "index.html")
    for f in pages:
        name = f[:-5]
        r.check("demos", f'href="{f}"' in index, f"{f}: linked from demos/index.html")
        r.check("demos", os.path.isfile(os.path.join(root, "docs", "screenshots", name + ".jpg")), f"{f}: has docs/screenshots/{name}.jpg")
        r.check("demos", f"docs/screenshots/{name}.jpg" in readme, f"{f}: screenshot shown in README")
        text = read(os.path.join(ddir, f))
        r.check("demos", "Design Brief" in text.split("</head>")[0], f"{f}: states its Design Brief in the head")
        r.check("demos", re.search(r"fictional", text, re.I) is not None, f"{f}: says the product is fictional")
    for f in sorted(os.listdir(ddir)):
        if not f.endswith(".html"):
            continue
        text = read(os.path.join(ddir, f))
        tc = TagChecker()
        tc.feed(text)
        leftover = [t for t in tc.stack if t not in {"p", "li", "td", "th", "tr", "dt", "dd"}]
        r.check("demos", not tc.errors and not leftover, f"{f}: tags balanced ({tc.errors + leftover or 'ok'})")
        dup = sorted({i for i in tc.ids if tc.ids.count(i) > 1})
        r.check("demos", not dup, f"{f}: unique ids ({dup or 'ok'})")
        r.check("demos", re.search(r"<html[^>]*\blang=", text) is not None, f"{f}: <html lang> set")
        r.check("demos", "name=\"viewport\"" in text, f"{f}: viewport meta present")
        # Same rule as scan_design.py: colour/opacity-only transitions are fine; movement needs a fallback.
        has_motion = re.search(r"animation\s*:|@keyframes|transition(?:-property)?\s*:[^;}]*\b(?:all|transform|translate|scale|rotate|top|left|right|bottom|width|height|margin)\b", text, re.I)
        r.check("demos", not has_motion or "prefers-reduced-motion" in text, f"{f}: motion respects reduced motion")
        imgs_missing_alt = re.findall(r"<img(?![^>]*\balt=)[^>]*>", text)
        r.check("demos", not imgs_missing_alt, f"{f}: every <img> has alt")
        for k, script in enumerate(re.findall(r"<script>(.*?)</script>", text, re.S)):
            if not node:
                r.check("demos", True, f"{f}: script {k + 1} not checked (node unavailable)")
                continue
            with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as tmp:
                tmp.write(script)
            res = subprocess.run([node, "--check", tmp.name], capture_output=True, text=True)
            os.unlink(tmp.name)
            r.check("demos", res.returncode == 0, f"{f}: script {k + 1} parses ({res.stderr.strip()[:120] or 'ok'})")


def check_duplication(root, r):
    seen = {}
    dups = []
    for path in md_files(root):
        rel = os.path.relpath(path, root)
        prose = strip_code(read(path))
        heads = re.findall(r"^(#{1,6} .+)$", prose, re.M)
        if rel == "CHANGELOG.md":   # each release repeats "### Added", "### Changed"...: only release headings must be unique
            heads = [h for h in heads if h.startswith("## ")]
        rep = sorted({h for h in heads if heads.count(h) > 1 and not re.match(r"^#{4,}", h)})
        r.check("duplication", not rep, f"{rel}: no repeated headings ({rep or 'ok'})")
        for para in re.split(r"\n\s*\n", prose):
            p = " ".join(para.split())
            if len(p) < 160 or p.startswith("|"):
                continue
            if p in seen and seen[p] != rel:
                dups.append((seen[p], rel, p[:70]))
            seen.setdefault(p, rel)
    r.check("duplication", not dups, f"no paragraphs (>=160 chars) duplicated across files ({len(dups)} found)")
    for a, b, p in dups[:10]:
        print(f"      dup: {a} <-> {b}: {p}...")


def check_install_docs(root, r):
    text = read(os.path.join(root, "docs", "INSTALLATION.md"))
    readme = read(os.path.join(root, "README.md"))
    needles = {
        "manual personal install path": "~/.claude/skills/design-range",
        "manual project install path": ".claude/skills/design-range",
        "plugin marketplace add": "/plugin marketplace add",
        "plugin install": "/plugin install design-range@design-range",
        "plugin CLI install": "claude plugin install design-range@design-range",
        "skills CLI add": "npx skills add",
        "skills CLI agent flag": "-a claude-code",
        "skills CLI update": "npx skills update",
        "skills CLI remove": "npx skills remove",
        "plugin update": "claude plugin update",
        "plugin uninstall": "claude plugin uninstall",
        "local plugin test": "--plugin-dir",
    }
    for label, needle in needles.items():
        r.check("install", needle in text, f"INSTALLATION.md covers {label} ({needle})")
    r.check("install", "/plugin install design-range@design-range" in readme, "README has a marketplace install line")
    r.check("install", "npx skills add" in readme, "README has a skills CLI install line")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=ROOT_DEFAULT)
    ap.add_argument("--verbose", action="store_true")
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    r = Report(a.verbose)
    print(f"Validating {root}")
    version = check_skill_metadata(root, r)
    check_structure(root, r)
    check_links(root, r, os.path.join(root, SKILL_REL), "skill-links")
    check_links(root, r, root, "repo-links")
    check_styles(root, r)
    check_layouts(root, r)
    check_manifests(root, r, version)
    check_markdown(root, r)
    check_css(root, r)
    check_demos(root, r)
    check_scripts(root, r)
    check_duplication(root, r)
    check_install_docs(root, r)
    ok = r.summary()
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
