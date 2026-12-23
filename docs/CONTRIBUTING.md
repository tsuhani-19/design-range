# Contributing to DesignRange

Thanks for helping widen the range. This project is Markdown first: most contributions are reference files, and the bar is that an agent reading them makes better, more varied decisions.

## Before you start

- Run the checks: `./tests/run_all.sh` (Python 3.9+, no packages needed).
- Read [DESIGN_PHILOSOPHY.md](DESIGN_PHILOSOPHY.md). The short version: give reasons, not bans; respect the user's stack; say what was verified.
- Keep `SKILL.md` short. New material belongs in `references/` and is linked from the [reference map](../skills/design-range/SKILL.md#reference-map).

## Adding a visual style

1. Copy the structure of an existing file in `skills/design-range/references/styles/`. Every style needs these sections, in order: Design philosophy, Visual characteristics, Suitable products, Color direction, Typography, Layout, Backgrounds, Borders and shadows, Components, Motion, Common mistakes, Implementation guidance, CSS example.
2. The Color direction section needs a `css` token block that defines at least `--surface`, `--text`, `--text-muted` and `--accent`. The tests check that `--text` and `--text-muted` reach 4.5:1 on `--surface`.
3. Check every contrast ratio you write in a comment: `python3 skills/design-range/scripts/contrast.py "#hex" "#hex"`.
4. Link layout suggestions to real anchors in `layout-patterns.md`.
5. Add the style to the comparison table and product matrix in `visual-styles.md`, and to the style list in `SKILL.md`.
6. Make the CSS example structurally different from the others. The validator rejects examples that are too similar to an existing one.

## Adding a layout pattern

Append it to `layout-patterns.md` as `## N. Title` with the next number, and give it all five fields: **Use when:**, **Avoid when:**, **Hierarchy:**, **Responsive:**, **Structure:**. Add it to the quick chooser at the end.

## Adding framework guidance

Add a section to `framework-adaptation.md`. Check the API against the library's current documentation and link the page you used. Do not describe APIs from memory.

## Demos and examples

- Demos are single HTML files with inline CSS, a Design Brief in a leading HTML comment, `lang`, a viewport tag, `prefers-reduced-motion` handling and alt text. Products and people must be fictional and labelled as such.
- Run `node skills/design-range/scripts/audit_render.mjs demos/your-demo.html --shots /tmp/shots` (add `--scheme both` if the page has a dark mode). It must report no findings: `DR_FULL=1 ./tests/run_all.sh` enforces this for every demo. Then look at the screenshots at both widths; the audit measures, it does not judge taste.
- Add a 960×600 JPEG to `docs/screenshots/` with the demo's file name, link the demo from `demos/index.html`, and show it in the README gallery. The validator checks all three.

## Honesty rules

- No invented numbers: downloads, stars, benchmarks, user counts, or compatibility you have not tested.
- No copied material from other skills, design systems or sites. Describe ideas in your own words and credit the source in the pull request.
- If you ran the brief fixtures in `tests/fixtures/briefs/`, include the raw outputs and your scoring sheet, including the cases where the baseline did better.

## Pull requests

- One topic per pull request.
- `./tests/run_all.sh` passes.
- Describe what changed and how you checked it (rendered, code only, or tests only).
