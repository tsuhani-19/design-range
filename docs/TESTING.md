# Testing

This page records what was tested for v1.0.0, what the tests found, and what was **not** tested. All runs were on Linux (a cloud container) on 9 December 2026, with Python 3.13, Node 22, Claude Code 2.1.340 and headless Google Chrome.

Run the automated checks yourself with:

```bash
./tests/run_all.sh
```

## 1. Automated checks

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

## 5. Skill quality: not yet measured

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
