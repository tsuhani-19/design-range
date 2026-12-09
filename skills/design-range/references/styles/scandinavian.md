# Scandinavian

> Light, functional and friendly. Muted colour, honest materials, and nothing that does not earn its place.

## Design philosophy

Nordic design balances function with warmth (*hygge*, *lagom*: just enough). Interfaces feel airy and approachable, with soft neutrals, a few muted colours, rounded but not bubbly shapes, and clear, kind typography. Compared with Swiss, it is softer and more human; compared with Organic, it is cleaner and more geometric.

## Visual characteristics

- Lots of light: warm whites, pale greys, birch and linen tones.
- Muted accent colours (dusty blue, sage, blush, mustard) used in calm blocks.
- Rounded corners at a modest, consistent radius.
- Simple line icons and friendly illustrations used with restraint.
- Comfortable spacing; readable type sizes.

## Suitable products

Consumer fintech, health and wellbeing, productivity and calendars, education, HR and people tools, home and furniture, public services with a friendly tone, calm dashboards.

## Color direction

```css
:root {
  --surface: #faf8f5;     /* warm white */
  --surface-alt: #f0ece6; /* linen */
  --surface-raised: #ffffff;
  --text: #23272b;        /* 14:1 */
  --text-muted: #5d646b;  /* 5.7:1 */
  --border: #e2ddd5;
  --accent: #3e6a8a;      /* fjord blue, white text 5.8:1 */
  --accent-soft: #e3ecf2;
  --sage: #dfe7dc; --blush: #f3e1dc; --mustard: #f2e2b3;   /* soft fills behind dark text */
}
```

Dark expression: `#1c1f22` surface, `#25292d` raised, `#e8e6e2` text, accent lightened to `#8fb5d1`.

## Typography

- **Nunito Sans**, **Work Sans**, **Albert Sans**, **Karla**, **Figtree**.
- Headings 600, `letter-spacing: -0.01em`; body 16–17px, `line-height: 1.6`.
- Scale ratio 1.2–1.25. Numbers in tables with `tabular-nums`.

## Layout

[Sidebar dashboard](../layout-patterns.md#7-sidebar-dashboard) with generous padding, [Split-screen hero](../layout-patterns.md#1-split-screen-hero), [Minimalist single-column](../layout-patterns.md#22-minimalist-single-column-layout), [Stepped flow (wizard)](../layout-patterns.md#30-stepped-flow-wizard). Use cards where items are independent, with soft fills instead of shadows.

## Backgrounds

Solid warm whites; muted colour blocks for sections; simple illustrations; light wood/linen photography.

## Borders and shadows

Radius 10–14px containers, 8px controls. Borders 1px in `--border`. Shadows very soft and sparse (`0 2px 8px rgb(35 39 43 / .06)`).

## Components

- Buttons: rounded rectangles, accent fill, sentence-case labels.
- Cards: soft fill (sage/blush/linen) rather than heavy shadow.
- Inputs: white field, 1px border, accent focus ring.
- Charts: muted multi-colour palette with sufficient contrast between series.

## Motion

Gentle and short (150–250ms ease-out). Small, friendly feedback (checkmark draw on success).

## Common mistakes

- Pastels so pale that text and borders vanish.
- Over-rounded "bubbly" shapes that drift into a children's product look.
- Too many illustration styles mixed together.
- Treating it as "white with rounded cards" and nothing else; the colour blocks and warmth matter.

## Implementation guidance

Keep one radius scale (`--radius-sm: 8px`, `--radius-md: 12px`) and one soft shadow. Muted fills must carry dark text; check every combination with the contrast script.

## CSS example

```css
body { background: var(--surface); color: var(--text); font: 400 16px/1.6 "Nunito Sans", system-ui, sans-serif; }
.summary { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 16px; }
.tile { border-radius: 12px; padding: 20px; background: var(--surface-raised); border: 1px solid var(--border); }
.tile--sage { background: var(--sage); border-color: transparent; }
.tile--blush { background: var(--blush); border-color: transparent; }
.tile__label { font-size: 14px; color: var(--text-muted); }
.tile__value { font-size: 28px; font-weight: 700; font-variant-numeric: tabular-nums; letter-spacing: -.01em; }
.btn { background: var(--accent); color: #fff; border: 0; border-radius: 8px; padding: 10px 18px; font-weight: 600; transition: background .2s ease-out; }
.btn:hover { background: color-mix(in srgb, var(--accent), black 12%); }
.btn:focus-visible { outline: 3px solid var(--accent-soft); outline-offset: 2px; box-shadow: 0 0 0 1px var(--accent); }
```
