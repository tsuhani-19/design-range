# Swiss International

> Objective order. The grid is the idea; typography carries the hierarchy; nothing is decorative.

## Design philosophy

Born from mid-century Swiss and German graphic design: information should be presented clearly, without the designer's ego in the way. Asymmetric layouts on a strict modular grid, flush-left ragged-right text, and dramatic scale contrast do the work that colour and ornament do elsewhere. The result feels confident because every element sits where the grid says it should.

## Visual characteristics

- Visible or strongly implied column grid (12 or 6 columns), with content hanging from a few shared vertical lines.
- Flush-left, ragged-right text; almost never centred.
- Extreme size contrast: a 96–160px headline next to 14–16px body.
- One accent colour (classically red) used for a single purpose.
- Numbers, rules and small labels used as structure (section numbers, index columns).
- Photography, if any, is cropped hard and placed on the grid.

## Suitable products

Developer tools and API docs, analytics, design agencies, transport and wayfinding, institutional reports, conference sites, engineering portfolios. Less suited to playful consumer brands or products whose audience expects warmth.

## Color direction

White or a single light neutral, black text, one accent. Accent used for one role (links, current state, or key figures), not sprinkled.

```css
:root {
  --surface: #ffffff;
  --surface-alt: #f2f2f0;
  --text: #111111;
  --text-muted: #5c5c5c;   /* 6.6:1 on white */
  --rule: #111111;
  --accent: #e2231a;       /* Swiss red; 4.6:1 on white, use for large text or marks */
  --accent-contrast: #ffffff;
}
```

Dark expression: invert to `#0f0f0f` surface with `#f4f4f2` text; keep the single accent.

## Typography

Neo-grotesque or grotesque sans. Pairing usually one family in two or three weights.

- Free options: **Schibsted Grotesk**, **Hanken Grotesk**, **Archivo**, **Instrument Sans**; system fallback `"Helvetica Neue", Helvetica, Arial, sans-serif`.
- Scale: large ratio (1.333 to 1.5) or a hand-picked set like 14 / 16 / 24 / 40 / 72 / 128.
- Headlines tight: `line-height: 0.95–1.05`, `letter-spacing: -0.02em to -0.04em`.
- Body 16–18px, `line-height: 1.45`, measure 55–70ch.
- Small uppercase labels with `letter-spacing: 0.06em` for metadata.

## Layout

Use [Asymmetric grid](../layout-patterns.md#2-asymmetric-grid), [Typography-led hero](../layout-patterns.md#5-typography-led-hero), [Editorial columns](../layout-patterns.md#3-editorial-columns) or [Documentation layout](../layout-patterns.md#18-documentation-layout). Content often occupies columns 1–7 with metadata in 9–12. Sections are separated by full-width rules and numbered.

## Backgrounds

Solid surfaces. Optionally a faint visible grid for documentation or poster moments (see grid patterns in background-techniques). No gradients, no texture.

## Borders and shadows

`border-radius: 0`. 1px rules in `--rule` to divide sections and table rows. No drop shadows; elevation is shown by position and rules.

## Components

- Buttons: rectangular, solid black or outlined, uppercase small label or sentence case medium weight. Arrow glyph (→) acceptable.
- Navigation: a single horizontal row of text links aligned to grid columns, current item marked by accent or underline.
- Tables: full-width, rule-separated rows, tabular numerals, right-aligned numbers.
- Cards: avoid. Use list rows separated by rules, or grid cells without boxes.

## Motion

Minimal and linear. Underline wipes on links, 120–180ms colour changes. No bounces or parallax.

## Common mistakes

- Centring the hero, which breaks the asymmetric logic.
- Using a grotesque but keeping a timid scale; Swiss needs real contrast.
- Adding rounded cards and soft shadows "to make it friendlier"; that is Neo-modern.
- Using the accent everywhere so it no longer means anything.
- A visible grid that elements do not actually align to.

## Implementation guidance

Define a 12-column CSS grid with a fixed gutter on the page container and place every block with `grid-column`. Keep spacing in multiples of a base unit (8px). Use `font-variant-numeric: tabular-nums` for data. Test with the grid overlay on, then remove it.

## CSS example

```css
.page {
  display: grid;
  grid-template-columns: repeat(12, minmax(0, 1fr));
  column-gap: 24px;
  padding: 48px clamp(16px, 4vw, 64px);
  background: var(--surface);
  color: var(--text);
  font-family: "Schibsted Grotesk", "Helvetica Neue", Arial, sans-serif;
}
.section { grid-column: 1 / -1; display: grid; grid-template-columns: subgrid; border-top: 1px solid var(--rule); padding-top: 16px; }
.section__index { grid-column: 1 / 3; font-size: 14px; text-transform: uppercase; letter-spacing: .06em; }
.section__title { grid-column: 3 / 10; font-size: clamp(48px, 9vw, 128px); line-height: .95; letter-spacing: -.035em; font-weight: 700; margin: 0; }
.section__meta { grid-column: 10 / -1; font-size: 14px; color: var(--text-muted); }
a { color: var(--text); text-decoration: underline; text-underline-offset: 3px; }
a:hover { color: var(--accent); }
@media (max-width: 720px) {
  .section__index, .section__title, .section__meta { grid-column: 1 / -1; }
}
```
