# Roadmap

v1 focuses on vocabulary, a decision process and honest review for Claude Code. These are the improvements that look most useful next, roughly in priority order. None are promised dates.

## v2 candidates

1. **Run the full baseline comparison.** A one-run pilot exists in `docs/baseline-comparison/`. Execute the six briefs in `tests/fixtures/briefs/` with and without the skill, at least three runs each, scored blind using `RUBRIC.md`, including explore and critique modes and the existing-Next.js-app case. Publish raw outputs and scores, including losses. Claude Code now has `claude plugin eval`, which can run a no-plugin baseline arm; converting the briefs to its case format would make this repeatable.
2. **Description tuning.** Measure when the skill triggers and when it should not (for example, back-end tasks that mention "design"), and adjust the `description` field.
3. **Rendered critique loop.** Let `screenshot.sh` capture several widths and states (hover, focus, dark mode), and give critique mode a structured checklist per screenshot.
4. **Scanner improvements.** Parse CSS properly instead of regular expressions; understand Tailwind class names and design tokens; output SARIF so CI can annotate pull requests. Reduce the `spacing_variety` false positives seen on the demos.
5. **Design-system memory.** An optional `DESIGN.md` written after the first brief, so later sessions keep the same direction instead of re-deciding.
6. **More styles and patterns.** Candidates: Memphis, Y2K, Swiss Punk, Material-adjacent, data-dense spreadsheet UI, e-commerce product grid, onboarding checklist, empty states library.
7. **Native mobile.** Guidance for SwiftUI, Jetpack Compose and React Native, where the CSS examples do not apply.
8. **Tested support for other agents.** Try Cursor, Codex and others that read Agent Skills, document what works, and add notes where behaviour differs.
9. **Token export.** Emit the chosen direction as W3C Design Tokens (DTCG) JSON alongside CSS variables.
10. **Demo coverage.** Add demos for the styles not yet shown (Art Deco, Bauhaus, Organic, Retro-futurism, Maximalist and others), with dark-mode variants, and check them in Safari and Firefox.
