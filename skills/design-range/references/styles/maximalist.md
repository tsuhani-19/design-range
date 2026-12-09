# Maximalist

> More is more, but choreographed. Layered imagery, clashing colour, multiple typefaces and pattern with a clear centre of gravity.

## Design philosophy

Maximalism rejects restraint as the only path to quality. It piles on colour, pattern, type and image to create energy and personality. The difference between maximalism and mess is hierarchy: there is still one focal point per view, a limited set of repeated motifs, and a rhythm the eye can follow.

## Visual characteristics

- Layered collage: images, cut-outs, stickers, shapes overlapping.
- Three or more typefaces with distinct roles.
- Saturated, clashing palette (hot pink with olive, cobalt with orange).
- Patterned backgrounds (checks, stripes, florals) per section.
- Dense content blocks, marquee text, rotated labels.

## Suitable products

Fashion and streetwear, music and festivals, creative agencies, art collectives, food and drink brands with bold identities, entertainment, youth culture products. Rarely appropriate for tools or regulated industries.

## Color direction

Define the palette as roles even when it clashes.

```css
:root {
  --surface: #fff3e6;
  --ink: #1a1026;           /* 16.8:1 */
  --hot: #ff2e88;           /* ink text on hot: 5.2:1 */
  --cobalt: #2340d9;        /* white text: 7.5:1 */
  --lime: #c6f432;          /* ink text only */
  --tangerine: #ff8a1f;     /* ink text only */
  --olive: #5b6b1f;         /* white text: 5.9:1 */
}
```

Each section takes one dominant colour and at most two supporting ones.

## Typography

- Display mix: **Bricolage Grotesque** (wide, heavy), **Gloock** (serif), **Rubik Mono One** or **Anybody** (variable width) for labels.
- Body: one calm sans (**Instrument Sans** or **DM Sans**) so text remains readable amid noise.
- Huge display sizes (up to 20vw), mixed case and italic; body stays 17–18px.

## Layout

[Layered visual composition](../layout-patterns.md#23-layered-visual-composition), [Overlapping composition](../layout-patterns.md#11-overlapping-composition), [Magazine grid](../layout-patterns.md#10-magazine-grid), [Horizontal scrolling sections](../layout-patterns.md#6-horizontal-scrolling-sections).

## Backgrounds

CSS patterns (checkerboard, stripes, polka dots) via gradients, image collages, colour blocks. Keep text on solid panels.

## Borders and shadows

Mixed by role: sticker elements get thick outlines and hard shadows; images may be cut out (no border); panels square. Decide per component type and repeat.

## Components

- Buttons: big, saturated, sometimes rotated slightly; strong hover change (colour swap).
- Marquee: running text band between sections (pause on hover and under reduced motion).
- Cards: varied sizes and rotations in a collage, but consistent internal structure.
- Navigation: oversized, sometimes a full-screen menu.

## Motion

Energetic but orchestrated: staggered entrance of collage pieces, marquees, hover swaps. Provide a reduced-motion version where everything is static.

## Common mistakes

- No focal point, so nothing reads.
- Body text over patterns.
- Using all colours at equal strength in every section.
- Animation everywhere at once.

## Implementation guidance

Use CSS grid with explicit overlapping placement (`grid-area` collisions plus `z-index`) instead of absolute positioning so the collage reflows. Marquees should use CSS animation on a duplicated track with `aria-hidden` on the duplicate.

## CSS example

```css
.max { background: var(--surface); color: var(--ink); }
.max__band { background: var(--hot); color: var(--ink); overflow: hidden; border-block: 3px solid var(--ink); }
.max__track { display: flex; gap: 3rem; width: max-content; font: 800 clamp(24px, 4vw, 48px)/1.2 "Bricolage Grotesque", sans-serif; text-transform: uppercase; padding: .5rem 0; }
@media (prefers-reduced-motion: no-preference) { .max__track { animation: marquee 18s linear infinite; } .max__band:hover .max__track { animation-play-state: paused; } }
@keyframes marquee { to { transform: translateX(-50%); } }
.checker { background: repeating-conic-gradient(var(--lime) 0 25%, var(--surface) 0 50%) 0 0 / 48px 48px; }
.collage { display: grid; grid-template-columns: repeat(6, 1fr); grid-template-rows: repeat(4, 120px); }
.collage__img { grid-area: 1 / 1 / 4 / 4; z-index: 1; }
.collage__title { grid-area: 2 / 3 / 4 / 7; z-index: 2; font: 400 clamp(48px, 9vw, 140px)/.9 "Gloock", serif; align-self: center; }
.collage__sticker { grid-area: 3 / 5 / 5 / 7; z-index: 3; transform: rotate(6deg); background: var(--cobalt); color: #fff; padding: 1rem; border: 3px solid var(--ink); align-self: end; }
```
