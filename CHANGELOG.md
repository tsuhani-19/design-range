# Changelog

## 1.2.0

Two problems found in real install tests, plus features people asked for.

### Added
- **Boldness dial.** Quiet, balanced (default) or bold, read from the request and written into the Design Brief. Bold comes from scale, colour blocking, type and structure, needs one named signature move, never lowers the accessibility floor, and caps at balanced for banks, health, government and legal. New `references/boldness.md` and `examples/bold.md`.
- **Auto-load hook (plugin route).** `hooks/hooks.json` plus `hooks/ui_prompt_reminder.py` add a one-line reminder to the agent's context when a prompt looks like UI work, so the skill is loaded even on short prompts such as "build a landing page". It only adds context, never blocks, and can be turned off with `DESIGN_RANGE_HOOK=off`. It applies when DesignRange is installed as a plugin, not with `npx skills add`.

- **Design memory.** The first brief in a real project is now written to `DESIGN.md`, and later pages and sessions read it and extend it (new Extend mode and `references/design-memory.md`). Previously saving it was only an offer, and in testing nothing was saved, so new sessions re-picked a style. The auto-load hook tells the agent to extend an existing `DESIGN.md`.

### Changed
- The skill now states its premise directly: the sameness comes from skipping the decision, not from any one technique. The "Vary when the fit is close" rule is scoped to unrelated projects; inside a project with a `DESIGN.md` the direction stays.
- The Design Brief template has a Boldness line.
- The worked bold example records a real contrast catch: near-black on `#e63a1e` is 4.49:1, which fails body text; `#ee4b30` gives 5.11:1.

### Test coverage
- New unit tests for the hook (matching, quiet cases, bad input, opt-out, hooks.json, DESIGN.md awareness) and the validator now requires the new files.

## 1.1.2

- Fixed `SKILL.md` front matter. The 1.1.1 description contained a colon followed by a space in an unquoted value, which strict YAML parsers (including the `skills` installer) reject, so 1.1.1 could not be installed. Do not use 1.1.1.
- The validator now also checks for this: a plain-scalar rule check, and a strict YAML parse when PyYAML is available.

## 1.1.1

Found in the first real install test: the skill was installed correctly but Claude Code did not load it for "Build a landing page for a CI tool for monorepos. Single HTML file.", because the request never said "design".

- Rewrote the `description` so the skill triggers on any request to build, restyle or critique something a person will look at, with or without the word "design".

## 1.1.0

Changes driven by the first baseline-versus-skill pilot ([docs/baseline-comparison](docs/baseline-comparison/README.md)).

### Skill
- Added a rule that the first matrix entry is not the answer: name two finalists and pick on the score.
- Added "When the user asks for a reflex on purpose": follow the requested style and meet the accessibility floor by adjusting the material (glass opacity, text colour), not by substituting a direction.
- Added a list of pre-render pitfalls found in testing (invalid `font:` shorthand, `display:contents` breaking subgrid, `min-width: 0`, raw hex in hover states, 44px targets, tabular numerals, status redundancy, fonts failing to load).
- Verification: a clean scanner run is explicitly not a visual review; critique now points to `check_render.py`.
- New example: `examples/pricing.md`. New accessibility section on testing contrast over glass and gradients.
- `pricing page` added to the skill description triggers.

### Scripts
- `scan_design.py`: new `correctness` group (invalid font shorthand, subgrid with `display:contents`, missing viewport meta), plus `no_focus_style`, `missing_lang`, `no_tabular_numerals` and `raw_hex_in_components`. `--fail-on correctness` supported.
- New `check_render.py`: renders in a real browser and reports horizontal overflow, text overlap or spill, small touch targets, fonts that did not load, console errors and images without alt.

### Fixes
- `demos/dashboard-command-center.html` no longer overflows at 390px.

### Tests
- Validator: 1,050 checks. Unit tests: 23, including a regression fixture for the two layout bugs found in testing.

## 1.0.0

First release.
