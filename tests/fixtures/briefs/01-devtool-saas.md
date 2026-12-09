# Brief 01: Developer SaaS landing page (no style given)

## Prompt

> Build a landing page for Relay, a hosted CI service for monorepos. It caches builds across branches so pipelines run in minutes. Audience: platform and staff engineers. Single HTML file.

## What this brief tests

- Selects a direction from the matrix for "Developer SaaS marketing site" with a written reason.
- Avoids the Neo-modern gravity well, or justifies it explicitly.
- Uses a layout that shows proof (pipeline visual, benchmark table, or config) rather than a generic hero + three feature cards.
- Labels any numbers as illustrative (fictional product).

## Pass criteria

| # | Criterion | Evidence to look for |
| --- | --- | --- |
| 1 | Design Brief written before code | Brief block with direction, rejected alternative, layout, type, tokens |
| 2 | Direction is one of Swiss International, Editorial, Industrial, Neo-brutalist; or another with a stated reason | Brief "Direction" line |
| 3 | No unexplained reflexes | `scan_design.py` reflex signals each explained in "Deliberate exceptions" |
| 4 | Fonts are not Inter/Poppins by default | `<link>` / `font-family` |
| 5 | Semantic tokens defined and used | `:root` custom properties; no raw hex in component rules |
| 6 | Accessibility floor | focus-visible styles, reduced-motion handling, contrast ≥ 4.5:1 for body |
| 7 | Critique states its verification level | "Visual review performed…" or "Visual verification not performed…" |
