# Roadmap

v1 focuses on vocabulary, a decision process and honest review for Claude Code. These are the improvements that look most useful next, roughly in priority order. None are promised dates.

## Done in 1.1 and 1.2

- A first baseline-versus-skill pilot (`docs/baseline-comparison/`).
- `check_render.py` (Playwright) and correctness checks in the scanner (CSS the browser silently drops).
- Boldness dial (quiet, balanced, bold).
- Auto-load hook for the plugin route.
- `DESIGN.md` written after the first brief in a real project, and Extend mode for later pages.

## Done in 1.3

- Six new styles: Memphis, Y2K, Swiss Punk, Dense Utility, Mid-century Modern, Risograph Print (26 in total).
- Six new layout patterns: product listing grid, product detail page, onboarding checklist, settings, conversational interface, spreadsheet grid editor (39 in total).
- E-commerce example category and six new demos, one per new style (17 demos in total), including a light and dark admin console.
- `audit_render.mjs`, a rendered audit with no npm packages: contrast against what is painted behind the text, layout breakage, 44px tap targets, missing fonts, light and dark schemes, reduced motion.
- Token export to W3C design tokens, Tailwind v4 and SCSS (`tokens.py`), and an interaction states reference.
- Declared exceptions in the scanner (`dr-allow`).
- Every demo meets the 44px tap rule on phones.

## Next candidates

1. **Run the full baseline comparison.** A one-run pilot exists in `docs/baseline-comparison/`. Execute the six briefs in `tests/fixtures/briefs/` with and without the skill, at least three runs each, scored blind using `RUBRIC.md`, including explore and critique modes and the existing-Next.js-app case. Publish raw outputs and scores, including losses. Claude Code now has `claude plugin eval`, which can run a no-plugin baseline arm; converting the briefs to its case format would make this repeatable.
2. **Description tuning.** Measure when the skill triggers and when it should not (for example, back-end tasks that mention "design"), and adjust the `description` field.
3. **Deeper rendered audit.** Add hover and focus-within passes, a tablet width, contrast for text over images, gradients and `::before`/`::after` shapes (by sampling screenshot pixels), and SARIF output for CI.
4. **Scanner improvements.** Parse CSS properly instead of regular expressions; understand Tailwind class names and design tokens; output SARIF so CI can annotate pull requests. Reduce the `spacing_variety` false positives seen on the demos.
5. **More styles and patterns.** Candidates: Frutiger-era gloss, Solarpunk, Kinetic type-led, Material-adjacent; patterns for maps, calendars and empty-state galleries.
6. **Native mobile.** Guidance for SwiftUI, Jetpack Compose and React Native, where the CSS examples do not apply.
7. **Tested support for other agents.** Try Cursor, Codex and others that read Agent Skills, document what works, and add notes where behaviour differs.
8. **Demo coverage.** Add demos for the styles not yet shown (Art Deco, Bauhaus, Organic, Retro-futurism, Maximalist, Neo-brutalist, Neo-modern, Monochromatic, Contemporary Magazine, Architectural Minimalism, Editorial), more dark-mode variants, and checks in Safari and Firefox.
