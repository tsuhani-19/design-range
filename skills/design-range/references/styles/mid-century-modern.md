# Mid-century Modern

> Warm optimism from 1950s and 60s design: walnut and mustard, teal and burnt orange, biomorphic shapes, geometric sans type and catalogue-like order.

## Design philosophy

Mid-century modern design believed good design could be democratic: affordable furniture, clear signage, cheerful print. Its graphics mix geometric order (grids, clean sans type, simple forms) with warmth (wood tones, earthy colour, hand-drawn curves). On screen it suits products that want to feel crafted, warm and trustworthy without looking old-fashioned: furniture, homeware, travel, coffee, independent retail. It differs from Organic (looser, earthy, natural) and Bauhaus (primary colour, strict geometry): Mid-century is tidier than Organic and warmer than Bauhaus.

## Visual characteristics

- Earthy-saturated palette: burnt orange, mustard, teal, olive, walnut brown on warm paper.
- Biomorphic and atomic shapes: boomerangs, kidney shapes, starbursts, arcs and dots.
- Geometric sans display type with generous letter spacing; occasional script for one word.
- Catalogue structure: product photos on flat colour fields, numbered items, clear captions.
- Thin rules and simple frames; flat colour; light paper grain at most.

## Suitable products

Furniture and homeware shops, interior design studios, boutique hotels and travel, coffee roasters and food brands, record shops, architecture tours, lifestyle publications, independent retail.

## Color direction

```css
:root {
  --surface: #f5ecd9;       /* warm paper */
  --surface-alt: #fbf6ea;
  --text: #2b2118;          /* walnut, 13.4:1 on surface */
  --text-muted: #5c4b3b;    /* 7.1:1 on surface */
  --accent: #b3471a;        /* burnt orange, 4.7:1 on surface: links, primary */
  --teal: #1f6f6b;          /* 5.1:1 on surface; paper text on teal 5.1:1 */
  --mustard: #d9a21b;       /* fills; walnut text on it 6.9:1 */
  --olive: #6b7a2e;
}
```

Dark expression: walnut `#241b13` ground, paper text, mustard and teal brightened slightly for fills. Feels like a wood-panelled room; good for evening-focused hospitality.

## Typography

- Display: **Jost** (geometric, Futura-like), **Josefin Sans**, **League Spartan**.
- Body: **Jost** at 17px, or a warm serif such as **Lora** or **Fraunces** (low optical size) for long text.
- Accent: one script word at most (**Yellowtail** or **Pacifico**), never for navigation or buttons.
- Uppercase display with `letter-spacing: .08em–.14em` for section titles; sentence case for body.

## Layout

[Product listing grid](../layout-patterns.md#34-product-listing-grid), [Product detail page](../layout-patterns.md#35-product-detail-page), [Split-screen hero](../layout-patterns.md#1-split-screen-hero), [Magazine grid](../layout-patterns.md#10-magazine-grid). Products sit on flat colour tiles in a regular grid; one hero item breaks the rhythm with a large tile and a starburst badge.

## Backgrounds

Warm paper, flat colour tiles behind products, a large arc or boomerang shape partly behind the hero image. Optional very light grain. No gradients beyond a flat two-tone split.

## Borders and shadows

Radius small (2–6px) on controls; large arcs and full circles as shapes. 1px rules in `--text`. Shadows rare; when used, a flat offset in walnut at low alpha, like a printed drop shadow.

## Components

- Buttons: rectangular with slight radius, burnt orange fill and paper text, or walnut outline.
- Product tiles: flat colour field, object photo cut out or centred, name and price below in caps.
- Badges: starburst or circle with short text ("New", "Made in Leeds").
- Filters: simple underlined tabs or a row of outlined chips.

## Motion

Smooth and cheerful: 200–300ms ease-out. Shapes may rotate slowly on hover (a starburst turning 15°). Product images can lift 2–4px. No parallax. Reduced motion removes rotations.

## Common mistakes

- Turning it into a costume with every motif at once (boomerangs, starbursts, script, atomic dots).
- Brown-on-brown text below 4.5:1.
- Script fonts for anything functional.
- Sepia filters on photos; the period look comes from colour fields and type, not from ageing the images.

## Implementation guidance

Pick two motifs and repeat them. Put product photos on `--surface-alt` or colour tiles with `aspect-ratio` so the grid stays even. Use `clip-path` or inline SVG for starbursts and arcs and mark them `aria-hidden`. Check burnt orange against every surface it sits on; it is close to the 4.5:1 line.

## CSS example

```css
.mcm-hero { display: grid; grid-template-columns: 1.1fr 1fr; align-items: center; gap: 48px; padding: 64px clamp(20px, 5vw, 72px); background: var(--surface); color: var(--text); position: relative; overflow: clip; }
.mcm-hero::before { content: ""; position: absolute; right: -8%; top: -20%; width: 60%; aspect-ratio: 1; border-radius: 50%; border: 48px solid var(--mustard); clip-path: inset(0 0 50% 0); rotate: 20deg; z-index: 0; }
.mcm-hero h1 { font: 600 clamp(40px, 5.5vw, 76px)/1.02 "Jost", sans-serif; letter-spacing: .01em; position: relative; }
.mcm-kicker { font: 500 13px/1 "Jost", sans-serif; letter-spacing: .14em; text-transform: uppercase; color: var(--teal); }
.mcm-tiles { display: grid; grid-template-columns: repeat(auto-fill, minmax(220px, 1fr)); gap: 20px; }
.mcm-tile figure { margin: 0; aspect-ratio: 4 / 5; display: grid; place-items: center; background: var(--surface-alt); border-radius: 4px; }
.mcm-tile:nth-child(3n + 2) figure { background: #e6d3ac; }
.mcm-tile figcaption { display: flex; justify-content: space-between; padding-top: 10px; font: 500 14px/1.3 "Jost", sans-serif; letter-spacing: .06em; text-transform: uppercase; }
.starburst { width: 84px; aspect-ratio: 1; display: grid; place-items: center; background: var(--accent); color: var(--surface); clip-path: polygon(50% 0, 59% 20%, 79% 9%, 76% 31%, 98% 35%, 82% 50%, 98% 65%, 76% 69%, 79% 91%, 59% 80%, 50% 100%, 41% 80%, 21% 91%, 24% 69%, 2% 65%, 18% 50%, 2% 35%, 24% 31%, 21% 9%, 41% 20%); font: 600 12px/1.1 "Jost", sans-serif; text-transform: uppercase; }
.btn-mcm { background: var(--accent); color: var(--surface); border: 0; border-radius: 4px; padding: 14px 22px; font: 600 15px/1 "Jost", sans-serif; letter-spacing: .08em; text-transform: uppercase; }
```
