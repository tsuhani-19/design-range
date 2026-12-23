# Testing

This page records what was tested for each version, what the tests found, and what was **not** tested. The newest version is first. Unless a section says otherwise, runs were on Linux (a cloud container) with Python 3.13, Node 22, Claude Code and headless Google Chrome; the 1.0 validation report in [VALIDATION_REPORT.md](../VALIDATION_REPORT.md) was run on macOS.

Run the automated checks yourself with:

```bash
./tests/run_all.sh
```

## Version 1.3.0 (23 December 2026)

1.3.0 merges the published 1.2 with a second line of work that grew from 1.0 in parallel (styles, demos, `audit_render.mjs`, `tokens.py`). That second line was tested on its own first; its two test rounds are kept below as "Audit line, round 1 and 2". This section covers the merged result.

| Check | Result |
| --- | --- |
| `DR_FULL=1 ./tests/run_all.sh` | Passed. 1,462 validator checks (re-run after the last doc edit); 58 unit tests in 11 minutes, none skipped (most of the time is rendering every demo with both checkers); `claude plugin validate` passed |
| Rendered audit, all 18 demo pages | 0 errors and 0 warnings at 1440px and 390px with the 1.3 checks (painted-backdrop contrast, layout breakage, 44px targets, missing fonts). The admin console in light and dark |
| `check_render.py` (Playwright), all 18 demo pages | No errors or warnings at 1440px and 390px |
| Audit against ground truth | `layers.html`: text over a sibling disc measures 1.55:1 and text at 35% opacity 1.99:1, matching hand calculation (`contrast.py` gives 1.55 and 1.98). The control paragraph passes. The 1.2 audit measured both failing lines as 6.7:1 and passed them. `broken-layout.html` (a real collapsed subgrid from the 1.1 pilot) now fails `audit_render.mjs` too, with "collapsed" and "drawn over other text" findings |
| Plugin validate, install, details, project scope, uninstall (throwaway home) | Passed. `claude plugin details` reports 1.3.0, the `UserPromptSubmit` hook, about 210 tokens always on and about 6k when invoked |
| skills CLI list, project install, global install, remove | Passed. The installed copy has all 26 styles and 6 scripts, and the audit and `tokens.py` run from it |

**What the 1.3 checks found in our own demos, all fixed:**

- **The festival headline was hard to read.** The red second line sat on the orange disc at 1.3:1, and on a phone "grid." almost disappeared. The 1.2 audit passed it, because it only looked at the text's ancestors, not at the disc next to it. Black now overprints the disc, and red moved to the first word.
- **A label was cut off.** In the industrial demo at 390px, "deploy:preview" was clipped under its progress bar. The new spill check found it.
- **Ten demos had controls under 44px on phones**, the skill's own rule: navigation, table rows, copy buttons, checkboxes and contact links. All are fixed. This was a known limitation in the 1.2 README.
- **The first run produced false alarms, and the checks were fixed rather than the demos:**
  - Body background treated as missing. The browser does not hit-test `body` when it is shorter than the page. The root background is now treated as the canvas.
  - Tight display leading counted as overlapping text. Overlap is now measured on the glyph band of each line.
  - Cover titles drawn inside an illustration counted for contrast. Text inside `role="img"` is now exempt, as WCAG allows.

**`check_render.py` false alarms, fixed:** it reported Barlow Condensed as not loaded on two demos (the probe measured weight 400, which the page never loads), counted off-screen skip links as tap targets, ignored a checkbox's label, and flagged a headline whose decorative `::after` copy widened `scrollWidth`.

**Not tested in 1.3:** the hook end to end inside a Claude Code session (the CLI here is not signed in, so no model run was possible); a repeat of the baseline comparison; Safari, Firefox, and Chrome on macOS or Windows. The audit cannot see shapes drawn with `::before`/`::after` or measure text over images and gradients.

## Audit line, round 2 (23 December 2026, released in 1.3.0)

Before this round, the round 1 commit was re-tested from a clean copy: 1,088 validator checks, 31 tests and `claude plugin validate --strict` all passed.

| Check | Result |
| --- | --- |
| `DR_FULL=1 ./tests/run_all.sh` | Passed. 1,392 validator checks; 38 unit tests (8 minutes, mostly rendering); `claude plugin validate --strict` passed |
| Rendered audit on all 18 demo pages | 0 errors and 0 warnings at 1440px and 390px. The admin console was checked in light and dark mode. A test enforces this |
| Rendered audit against ground truth | The defects fixture fires every rule, including the new reduced-motion rule. A new dark-only fixture passes in light mode and fails in dark mode, as it should |
| `tokens.py --format check` on all 26 style files and every demo | All pass |
| Scanner on every demo | No accessibility signals. At most two unjustified reflex signals per demo. The Y2K demo declares its gradients and radii with `dr-allow`, and they are reported as justified |
| Plugin validate, install, details, project scope, uninstall (throwaway home) | Passed. `claude plugin details` reports 1.2.0, about 150 tokens always on and about 4.6k when invoked |
| skills CLI list, project install, global install, remove | Passed. The installed copy has all 26 styles and 5 scripts, and the audit runs from it |

**What testing found and fixed in this round**

- **The dark-mode audit found a real problem on its first run.** In the admin demo's dark theme, the red "Breached" label measured 4.01:1 on the selected-row colour. The dark danger and accent colours were changed, and both now measure above 5:1.
- **The audit caught layout bugs in new demos:**
  - The risograph shop scrolled sideways at 390px.
  - The memphis demo's price link was 4.35:1.
  - The admin demo's checkboxes and a hidden sort button were too small to tap on phones.
  - Several footer links were under 24px tall.
- **Screenshot review caught what the audit cannot:**
  - A mustard arc in the mid-century hero ran into the header and behind the kicker text.
  - The festival's orange disc sat behind body text.
  - The risograph shop's blobs sat behind the paragraph on mobile.
  - A mono note in the risograph shop rendered at body size.
  - The memphis triangle had lost its outline.
  - The admin table truncated IDs.
- **The scanner was too blunt for the new directions.** It flagged hard offset shadows (a Memphis and Neo-brutalist technique), inset hairlines, tiled dot patterns, mask fades and Roboto used only as a system fallback. Each now has its own rule and a unit test. The generic fixtures still trigger every expected signal. Deliberate exceptions can be declared with `dr-allow`, but accessibility signals can never be allowed.
- **Stale counts.** The plugin and marketplace descriptions still said "20 visual directions, 33 layouts". The validator now checks that the counts stated in `SKILL.md` match the files.
- **The README gallery was missing the quiet portfolio demo.** The validator now checks that every demo is linked, has a screenshot, and is shown in the README.

**Known limitation found in this round:** the contrast check only measured text against its ancestors' backgrounds, so text over a sibling shape (a decorative disc behind it) was measured against the page colour. Fixed in 1.3.0.

## Audit line, round 1 (15 December 2026, released in 1.3.0)

| Check | Result |
| --- | --- |
| `DR_FULL=1 ./tests/run_all.sh` | Passed. 1,088 validator checks; 31 unit tests (5 minutes, mostly rendering); `claude plugin validate --strict` passed |
| Rendered audit against ground truth | `tests/fixtures/render/defects.html` contains one known defect per rule. Every rule fires at the right widths, and overflow and tap targets fire only on mobile. `clean.html` gives 0 findings with `--fail-on warn` |
| Rendered audit on all 12 demo pages | 0 errors and 0 warnings after fixes (see below). This is enforced by a test when `DR_FULL=1` |
| `tokens.py --format check` on all 20 style files and 11 demos | All pass. Text tokens are paired with their matching surfaces (`--on-deep` with `--surface-deep`) |
| Plugin install, details, uninstall (throwaway home) | Passed. `claude plugin details` reports 1.1.0, about 150 tokens always on and about 4.4k when invoked |
| skills CLI project install and remove | Passed. The installed copy includes the new scripts, and the audit runs from the installed folder |

**What the new rendered audit found in our own demos.** The 1.0 demos had passed source scans and screenshot review, but the audit still found real problems, all now fixed:

- Header and navigation links were 18 to 23px tall on phones in 7 demos. They are now at least 44px tall on small screens.
- One link in the calm dashboard measured 4.49:1 against its tinted row, just under the 4.5:1 minimum. It now uses a darker blue.
- Three app screens had no h1. Each now has a visually hidden page title.
- In the docs demo, code blocks used the browser's default monospace font instead of the chosen font.

**Not tested in round 1:** the audit on Windows or macOS Chrome builds (it was run on Linux only), and the same items as 1.0 listed below.

## 1. Automated checks (1.0.0)

| Check | Command | Result |
| --- | --- | --- |
| Repository validator, 12 groups | `python3 tests/validation/validate_repo.py` | 1,017 checks, all passed |
| Helper script unit tests | `python3 -m unittest discover -s tests/validation` | 15 tests, all passed |
| Plugin manifest | `claude plugin validate . --strict` | Passed |
| Agent Skills reference validator | `skills-ref validate skills/design-range` | **Not run**: the package could not be installed in the test environment. `run_all.sh` runs it when it is installed. |

The validator checks:

- **Metadata.** The `SKILL.md` frontmatter follows the Agent Skills spec: name format and length, description length, compatibility length, and version equal to `plugin.json`.
- **Structure.** Every required file exists.
- **Links.** Every relative link and `#anchor` resolves, both inside the skill and across the repository.
- **Styles.** There are 20 or more styles. Each has all 13 sections, token and CSS blocks, at least 450 words, and an entry in the index and in `SKILL.md`. No two CSS examples are too similar.
- **Layouts.** There are 30 or more layout patterns, numbered in order, each with all five fields, and every pattern named in the original specification is present.
- **Manifests.** Both are valid, and their names, versions and sources are consistent.
- **Markdown.** Code fences are closed, tables are consistent, and there are no placeholder words.
- **CSS.** Brackets and quotes are balanced, both in Markdown code blocks and in the demos.
- **Demos.** Tags are balanced and ids unique. Each demo has `lang`, a viewport tag, alt text and reduced-motion handling for movement, and its inline JavaScript parses with `node --check`.
- **Duplication.** No long paragraph is repeated across files, and no heading is repeated within a file.
- **Install docs.** They cover every install route, plus update and uninstall for each.

The unit tests check:

- **`contrast.py`.** Ratios are correct for known colour pairs, including token-file mode. Every style's `--text` and `--text-muted` reach at least 4.5:1 on its `--surface`.
- **`scan_design.py`.** The two generic fixtures in `tests/fixtures/scan/` trigger the expected signals, 14 findings in all. The demos trigger at most two reflex signals and no accessibility signals. `--fail-on` sets the exit code.
- **`screenshot.sh`.** A missing argument gives a usage error, and `bash -n` syntax check passes.

## 2. Installation tests

Each route was run in a throwaway `HOME` and project folder, from a copy of the repository on local disk. The GitHub path was not tested, because the repository is not published yet.

| Route | What was run | Result |
| --- | --- | --- |
| Plugin, add marketplace | `claude plugin marketplace add <local repo>` | Added marketplace `design-range` |
| Plugin, install (user scope) | `claude plugin install design-range@design-range` | Installed and enabled. `claude plugin list` shows version 1.0.0. |
| Plugin inventory | `claude plugin details design-range@design-range` | 1 skill, no agents, hooks or MCP servers. Projected cost: about 150 tokens always on (the description) and about 4k tokens each time the skill is invoked (`SKILL.md`). |
| Plugin, install (project scope) | `--scope project` | Writes `enabledPlugins` to `.claude/settings.json` |
| Plugin, update | `claude plugin marketplace update design-range`, `claude plugin update design-range@design-range` | Both succeed and report version 1.0.0 as latest |
| Plugin, uninstall | `claude plugin uninstall …` (project and user), `claude plugin marketplace remove design-range` | Removed cleanly. `claude plugin list` is empty. |
| skills CLI, discovery | `npx skills add <local repo> --list` | Finds `design-range` with its full description |
| skills CLI, project install | `npx skills add <repo> --skill design-range -a claude-code -y` | Copied to `./.claude/skills/design-range/` (SKILL.md, references, examples, scripts). `npx skills list` shows it under Claude Code. |
| skills CLI, global install | same, with `-g` | Copied to `~/.claude/skills/design-range/` |
| skills CLI, remove | `npx skills remove design-range [-g] -y` | Both folders removed |
| Installed copy works | Ran `contrast.py` and `scan_design.py` from the installed folder, and checked every relative link in its Markdown | Scripts run. 0 broken links. |

**Not tested:**

- Claude Code's live skill discovery and invocation (`/design-range:design-range`, or Claude loading the skill on its own) and `claude --plugin-dir`. Both need a signed-in Claude Code session, which the test environment did not have.
- The manual copy route. It places the same folder at the same paths the skills CLI produced, but it was not run separately.
- Cursor, Codex and other agents.

## 3. Visual review of the demos

All 11 demos were rendered with `scripts/screenshot.sh` at 1440px and 390px in headless Chrome, and each screenshot was inspected. This found real bugs, all fixed before release:

| Demo | Problem found | Fix |
| --- | --- | --- |
| SaaS · Swiss | Inline highlight spans clipped the headline's descenders | Removed the span backgrounds. The grid moved to a masked pseudo-element. |
| SaaS · Industrial | Background grid too busy; the product panel stretched to full height | 24px grid at lower alpha; `align-self: center` |
| SaaS · Brutalist | Text column right-aligned by mistake | Corrected the alignment |
| Dashboard · Command center | Empty band below the header; wrong font on numeric table headers | Grid rows `48px auto auto 1fr`; `thead th.num` selector |
| Dev tool · Docs | Copy button overlapped code; inline code too large; page overflowed horizontally at 390px | Moved the button; set inline code to `.78em`; `minmax(0, 1fr)` columns |
| Dev tool · Terminal | Cursor block too large | Resized it |
| Fintech · Premium | Bodoni hairlines on the balance nearly invisible | Optical size axis at 24, weight 500 |
| Portfolio · Quiet | Intro column too narrow | Widened to two grid tracks, max 38rem |

The current screenshots are in `docs/screenshots/`. The demos have **not** been checked in Safari, Firefox or on real phones.

### Scanner results on the demos

`scan_design.py` is heuristic. On the final demos it reports:

- 7 demos with no findings.
- `spacing_variety` (consistency) on dashboard-calm, devtool-docs, fintech-premium and saas-swiss. These pages use 15 to 20 distinct pixel values for spacing. Some of this is deliberate (optical adjustments), and some could be folded into the scale. It is left visible rather than tuned away.
- `gradient` (reflex) on saas-swiss. The two gradients are a mask that fades the grid motif, which the Design Brief justifies. This is the kind of flag the skill asks the agent to justify, not remove.

## 4. Content accuracy checks

- **Contrast ratios.** Every contrast ratio written in a style file comment was recomputed with `contrast.py`. Several were wrong in the first draft and were corrected. The tests now enforce body-text contrast for every style.
- **Platform conventions.** Plugin layout, marketplace format, skill locations and the skills CLI flags were checked against the official docs and the CLI help before the install docs were written. The research notes are in [COMPETITOR_RESEARCH.md](COMPETITOR_RESEARCH.md).
- **Unverified framework API.** One Next.js API mention could not be confirmed in the current docs, so it was removed.

## 5. Skill quality: protocol (v1.0.0 status)

No baseline-versus-skill comparison has been run, so **this project makes no claim that DesignRange measurably improves output**. The test environment had no signed-in Claude session for a fair, repeatable run.

The protocol is ready in `tests/fixtures/briefs/`:

- Six briefs: a developer-tool SaaS page, an explicit-style request, an ops dashboard, a mobile fintech screen, a designer portfolio in explore mode, and a critique of an existing page.
- Each brief has its own pass criteria (for example: is the direction justified, are reflexes explained, are tokens used, is the accessibility floor met, is the verification level stated).
- `RUBRIC.md`, which describes:
  - running each brief with and without the skill, at least three times each, in fresh sessions with the same model;
  - rendering and scanning every output, then scoring each criterion 0, 1 or 2;
  - cross-brief checks for variety, obeying an explicit style, and honesty;
  - reporting observed counts with the number of runs, not percentages.

Some criteria, such as "Design Brief written before code", describe the skill's own process, so a baseline will tend to miss them by construction. Read those as a check that the skill does what it says, not as a quality win. The criteria that compare fairly are accessibility, token use, explained reflexes and variety across briefs.

If you run it, please contribute the results (see [CONTRIBUTING.md](CONTRIBUTING.md)).

## 6. v1.1.0: pilot comparison and tool upgrades

Run on 10 December 2026 with Claude Sonnet 5.5, Python 3.13 and headless Chrome. Full write-up, pages and screenshots: [baseline-comparison/README.md](baseline-comparison/README.md).

### What was run

- Five briefs, each built once without the skill and once following it (landing page, ops dashboard, mobile fintech screen, explicit-style pricing page, vague-prompt portfolio). Three more skill-only pages (observability CLI landing, AI reading tool, kids' learning app) checked whether directions vary across categories.
- Every page was rendered at 1440px and 390px with fonts loaded, then scanned and render-checked.

### What it found

| Measure | Without skill | With skill (v1.1.0) |
| --- | --- | --- |
| Pages using an indigo or violet gradient, excluding the user-requested pricing page | 4 of 4 | 0 of 7 |
| Pages with no `:focus-visible` style | 5 of 5 | 0 of 8 |
| Pages with raw hex colours outside tokens above the scanner threshold | 4 of 5 | 0 of 8 |
| Page overflowing horizontally at 390px | 1 of 5 | 0 of 8 |
| Body text contrast on the requested glass pricing cards, worst case | 1.56:1 | 8.2:1 or better |
| Distinct visual directions across the skill pages | n/a | 8 directions across 8 pages |

### Bugs found in testing and fixed

- Two layout bugs in with-skill pages (a `display:contents` wrapper collapsing a subgrid; an invalid `font:` shorthand) were caught only by rendering. The scanner now flags both patterns, `check_render.py` flags the collapsed result, and the skill lists both under pre-render pitfalls. `tests/fixtures/scan/broken-layout.html` is the regression fixture.
- The render checker's first font check could not detect a web font that failed to load. It now measures text against fallbacks.
- `demos/dashboard-command-center.html` overflowed horizontally at 390px. Fixed.

### Limits

One generation per cell, not blind, same session and model. The scanner measures patterns the skill targets, so lower reflex counts are partly circular; contrast, overflow and the visual comparison are independent of it. Explore mode, critique mode, the existing Next.js project case, other agents, Safari and Firefox were not re-tested.

### Automated checks at v1.1.0

| Check | Result |
| --- | --- |
| `python3 tests/validation/validate_repo.py` | 1,050 checks, all passed |
| `python3 -m unittest discover -s tests/validation` | 23 tests, all passed (render tests run when Playwright and a browser are available) |
