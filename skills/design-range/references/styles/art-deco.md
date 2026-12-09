# Art Deco

> Ceremony and glamour through symmetry, frames, stepped geometry and a metallic accent.

## Design philosophy

Art Deco celebrated modern luxury: machine-age geometry made ornamental. Symmetry, vertical emphasis, sunbursts, stepped ziggurat forms and fine linework. On the web it suits brands with heritage or theatre. The craft is restraint: one ornamental system applied consistently, not every Deco motif at once.

## Visual characteristics

- Bilateral symmetry and centred axes.
- Frames: double rules, stepped corners, inset borders.
- Tall, condensed or high-waisted display type in caps with wide tracking.
- Deep jewel or night tones with gold/brass accent.
- Fan, sunburst and chevron motifs drawn as thin lines.

## Suitable products

Hotels, bars and restaurants, theatres and cinemas, events and galas, spirits and fragrance, heritage brands, invitation pages, premium membership programmes.

## Color direction

```css
:root {
  --surface: #0f1a24;      /* midnight */
  --surface-alt: #15232f;
  --text: #f1e9da;         /* cream, 14.6:1 */
  --text-muted: #b9ae99;   /* 8.0:1 */
  --gold: #c9a45c;         /* 7.5:1 on midnight; OK for text */
  --gold-line: #8f7440;    /* decorative lines only */
  --emerald: #1f4d43;      /* alternate section tone */
}
```

Light expression: cream surface, midnight text, gold used for lines only (gold on cream fails as text).

## Typography

- Display: **Limelight**, **Poiret One** (thin; display sizes only), **Marcellus**, **Bodoni Moda** caps.
- Text: **Josefin Sans** (geometric, period-appropriate) or **Marcellus** for short copy; for long text use **Cormorant Garamond** at 500.
- Caps with `letter-spacing: .2em–.35em` for display; body sentence case.
- Numerals: use lining figures.

## Layout

Symmetric [Product showcase](../layout-patterns.md#16-product-showcase), [Minimalist single-column](../layout-patterns.md#22-minimalist-single-column-layout) centred, framed sections. Content blocks sit inside ornamental frames; columns mirror each other.

## Backgrounds

Solid deep tone with a thin-line SVG pattern (fan, chevron) at 6–10% opacity; avoid putting patterns behind body copy.

## Borders and shadows

Double borders (`border: 3px double var(--gold-line)`), stepped corners via `clip-path` or pseudo-elements. No soft shadows; a subtle inner glow on gold is the most effect you need.

## Components

- Buttons: outlined in gold with stepped corners; caps label.
- Navigation: centred wordmark between symmetric link groups.
- Cards: framed panels with corner ornaments; centred content.
- Dividers: line + diamond + line.

## Motion

Reveal by drawing lines (stroke-dashoffset) and slow fades; a single sheen across a gold heading on load is acceptable once. Reduced motion: static.

## Common mistakes

- Combining every motif (sunbursts, chevrons, fans, frames) on one page.
- Gold text on light backgrounds.
- Thin display fonts used at small sizes.
- Kitsch "Gatsby party" imagery instead of geometric discipline.

## Implementation guidance

Build ornaments as reusable inline SVG components or CSS pseudo-elements so they stay crisp. Use `clip-path: polygon()` for stepped corners; keep focus rings visible outside the clip (apply outline to a wrapper).

## CSS example

```css
.deco { background: var(--surface); color: var(--text); text-align: center; padding: clamp(48px, 8vw, 120px) 24px; }
.deco__title { font: 400 clamp(36px, 6vw, 84px)/1.05 "Limelight", "Bodoni Moda", serif; letter-spacing: .12em; text-transform: uppercase; color: var(--gold); }
.deco__divider { display: flex; align-items: center; gap: 12px; justify-content: center; margin: 32px auto; max-width: 320px; }
.deco__divider::before, .deco__divider::after { content: ""; flex: 1; height: 1px; background: var(--gold-line); }
.deco__divider span { width: 8px; height: 8px; background: var(--gold); transform: rotate(45deg); }
.deco-frame { border: 3px double var(--gold-line); padding: 40px; position: relative; }
.deco-frame::before { content: ""; position: absolute; inset: 8px; border: 1px solid var(--gold-line); pointer-events: none; }
.deco-btn { font: 400 14px/1 "Josefin Sans", sans-serif; letter-spacing: .3em; text-transform: uppercase; color: var(--gold); background: transparent; border: 1px solid var(--gold); padding: 16px 32px; clip-path: polygon(10px 0, calc(100% - 10px) 0, 100% 10px, 100% calc(100% - 10px), calc(100% - 10px) 100%, 10px 100%, 0 calc(100% - 10px), 0 10px); }
.deco-btn:hover { background: var(--gold); color: var(--surface); }
```
