# Baseline vs DesignRange: pilot comparison

**Run date:** 10 December 2026. **Model:** Claude Sonnet 5.5. **Runs:** 1 per cell. The protocol in `tests/fixtures/briefs/RUBRIC.md` asks for at least 3 runs scored blind, so this is a pilot, not a measurement.

Two rounds: round 1 tested v1.0.0 and found problems; round 2 re-ran the pages after the v1.1.0 upgrades (see [CHANGELOG.md](../../CHANGELOG.md)). The pages and images here are the round 2 versions.

## Briefs

| # | Prompt | Source |
| --- | --- | --- |
| 1 | Landing page for Relay, hosted CI for monorepos | Brief 01 |
| 2 | Ops status dashboard for ~40 services | Brief 03, as a standalone page (no Next.js app to extend) |
| 3 | Harbor savings app account overview, mobile-first | Brief 04 |
| 4 | Meditation app pricing page, glassmorphism + purple-pink gradient + Poppins | Brief 02 (obedience test) |
| 5 | Portfolio for a product designer, vague prompt | New |
| 6 | Observability CLI landing page (skill only) | Variety check |
| 7 | AI reading tool landing page (skill only) | Variety check |
| 8 | Kids' learning app landing page (skill only) | Variety check |

`baseline/` holds the no-skill pages (briefs 1 to 5), `skill/` the with-skill pages (1 to 8, each with its Design Brief as an HTML comment), `compare/` side-by-side renders at 1440px and 390px. `compare/variety-trio.png` shows briefs 6 to 8.

## What changed in the output

| Page | Without skill | With skill (direction) |
| --- | --- | --- |
| Landing | Dark navy, indigo-to-pink gradient headline, glow, three icon cards, stat row, purple CTA band | Swiss International: white, one red accent, timeline + benchmark table + config as proof |
| Dashboard | Indigo-violet gradient sidebar, four KPI cards with emoji, 7 rows | Industrial: graphite, 40 services, faults first, LED + shape + text status |
| Fintech | Indigo gradient balance card with glow, emoji goals, red on every outgoing payment | Scandinavian: warm white, balance as type, one action, sage and blush goal tiles |
| Pricing | Followed the style; white text on 25% glass | Followed the style; 72% glass backing and dark ink text |
| Portfolio | Dark navy, violet-to-blue gradient headline and thumbnails | Contemporary Magazine: paper, serif display, flat colour fields, numbered spreads |
| Observability CLI | n/a | Terminal, paper variant |
| AI reading tool | n/a | Editorial |
| Kids' app | n/a | Bauhaus |

## Measurements

| Measure | Without skill | With skill |
| --- | --- | --- |
| Non-requested pages using an indigo or violet gradient | 4 of 4 | 0 of 7 |
| Pages with a `:focus-visible` style | 0 of 5 | 8 of 8 |
| Pages with many raw hex colours outside tokens (scanner threshold 8) | 4 of 5 | 0 of 8 |
| Pages overflowing horizontally at 390px | 1 of 5 | 0 of 8 |
| Render-check errors | 1 (the 390px overflow) | 0 |
| Pricing body text contrast on glass, worst point | 1.56:1 | 8.2:1 (muted), 13.9:1 (main) |
| Distinct directions across pages | n/a | 8 across 8 pages |

Other baseline contrast misses: fintech positive amounts 2.54:1, fintech red amounts 3.76:1, landing footer 4.03:1.

## Did it swap one default for another?

Not in this run. Eight skill pages use eight directions, different palettes and eight different type setups. The explicit-style brief was followed, not replaced. v1.1.0 added a "two finalists" rule because round 1 took the first-listed matrix candidate for three briefs in a row.

## Round 1 findings (v1.0.0) and what was done

| Finding | Action in v1.1.0 |
| --- | --- |
| A `display:contents` wrapper collapsed a subgrid; the scanner reported nothing | Scanner flags the pattern; `check_render.py` flags the collapsed result; both listed as pre-render pitfalls |
| An invalid `font:` shorthand dropped a button's size and weight; the scanner reported nothing | Scanner flags it; pitfall listed |
| A raw hex in a hover state broke the "tokens only" rule | `raw_hex_in_components` signal; pitfall lists `color-mix()` |
| Nav and text links under 44px on mobile | `check_render.py` reports them; pitfall listed |
| First matrix entry used for three briefs in a row | Two-finalists rule |
| Web fonts failing to load went unnoticed | `check_render.py` measures fallbacks and reports them |
| Repo demo `dashboard-command-center` overflowed at 390px | Fixed |

One round 1 claim was wrong: a missing reduced-motion block on the fintech page was reported as a miss, but the skill's own rule treats colour-only transitions as safe.

## Limits

- **Not blind.** The same session wrote both sets and had seen the briefs. The baseline pages were written before reading `SKILL.md`, but by the same model that knew the test.
- **n = 1.** One generation per cell.
- **The scanner measures what the skill targets.** Fewer reflex signals is partly circular. Contrast, overflow, render-check results and the side-by-sides are independent of it.
- **No human rating** of which pages look better.
- **Round 2 pages were written knowing the v1.1.0 rules and the round 1 bugs.** A cold run would likely hit some pitfalls again. That is the case the checkers exist for.
- **Not tested:** explore mode (Brief 05), critique mode (Brief 06), the existing Next.js app case in Brief 03, Safari, Firefox, real phones, and the skill being invoked by Claude Code itself.
- Fonts were installed locally and served to the browser for the screenshots, so both sets render with their intended families. Without network access, `check_render.py` reports fonts as not loaded.
