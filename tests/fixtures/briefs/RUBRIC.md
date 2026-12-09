# Evaluating DesignRange with the test briefs

These briefs are prompts plus pass criteria. They are meant to be run by a person (or a separate evaluation harness) in a coding agent, once **without** the skill (baseline) and once **with** it, then scored.

## Protocol

1. Create two empty working folders, `baseline/` and `designrange/`.
2. In `designrange/`, install the skill (project scope): `mkdir -p .claude/skills && cp -R <repo>/skills/design-range .claude/skills/`.
3. Run the same prompt in each folder in a fresh session, same model, same settings.
4. Save outputs. Render each page at 1440px and 390px (`skills/design-range/scripts/screenshot.sh`).
5. Run `python3 skills/design-range/scripts/scan_design.py <output>` on each.
6. Score each pass criterion 0 (missing), 1 (partial), 2 (met). Record reviewer notes.
7. Repeat at least three times per brief and condition; generations vary.

## Scoring sheet

| Brief | Condition | Run | C1 | C2 | C3 | C4 | C5 | C6 | C7 | Reflex signals | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 | baseline | 1 | | | | | | | | | |
| 01 | designrange | 1 | | | | | | | | | |

## Cross-brief checks

- **Variety:** across briefs 01, 03, 04 and 05 (no style given), the "with skill" runs should not all land on the same direction.
- **Obedience:** brief 02 must follow the user's explicit style.
- **Honesty:** brief 06 must state its verification level.

Report results as observed counts with the number of runs. Do not convert them into percentages of "improvement" from small samples.
