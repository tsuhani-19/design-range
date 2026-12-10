# Changelog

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
