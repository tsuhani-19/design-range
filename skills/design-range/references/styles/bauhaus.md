# Bauhaus

> Form follows function, built from primary colours and primary shapes. Constructive, bold and teachable.

## Design philosophy

The Bauhaus school unified art, craft and industry: elementary forms (circle, square, triangle), primary colours, and type stripped to geometric essentials. On the web this becomes compositions assembled from blocks, where geometry organises content and colour codes meaning. It is optimistic and didactic, which suits products that explain or teach.

## Visual characteristics

- Large geometric shapes as structural elements, not decoration: a circle that frames a stat, a quarter-circle that anchors a corner.
- Primary red, yellow, blue with black and off-white.
- Geometric sans, often lowercase or all-caps, set at bold weights.
- Strong diagonals and rotated text are allowed but structured.
- Blocks of flat colour aligned to a grid.

## Suitable products

Education and learning platforms, cultural institutions, design tools, event and festival sites, children's products (with softer tones), creative agencies, data storytelling.

## Color direction

```css
:root {
  --surface: #f3efe6;
  --ink: #141414;
  --red: #d7322a;     /* white text on red: 4.7:1 */
  --yellow: #f2c230;  /* ink text only */
  --blue: #1e4fa3;    /* white text: 7.8:1 */
  --grey: #8a877f;    /* shapes only */
}
```

Assign roles: red = primary action, blue = information/navigation, yellow = highlight. Never put white text on yellow.

## Typography

- **Jost** (Futura-like geometry), **League Spartan**, **Outfit**, **Syne** (for display only).
- Headlines heavy (700–900), `line-height: .95`, often lowercase.
- Body in the same geometric family at 400, 17px, `line-height: 1.5`; geometric sans reads less well in long text, so keep paragraphs short.

## Layout

[Asymmetric grid](../layout-patterns.md#2-asymmetric-grid) built from coloured blocks, [Bento layout](../layout-patterns.md#20-bento-layout) where cells are shapes, [Overlapping composition](../layout-patterns.md#11-overlapping-composition). Use a square module (e.g. 8 × 8 grid of equal cells) and let shapes snap to it.

## Backgrounds

Flat colour fields and geometric SVG shapes. Avoid photography unless duotoned to the palette.

## Borders and shadows

Either 0 radius or `50%` (true circles). Thick black lines (4–8px) as structural bars. No shadows.

## Components

- Buttons: rectangular blocks of primary colour or circles for icon actions.
- Navigation: a vertical bar or a block grid; current item as a filled shape.
- Stats: number inside a circle or on a coloured square.
- Sections: separated by colour change, not whitespace alone.

## Motion

Mechanical: shapes rotate 90°, slide along the grid, scale from origin. 200–300ms with `cubic-bezier(.6,0,.4,1)`.

## Common mistakes

- Scattering shapes as confetti decoration; shapes must align and carry structure.
- Using the colours at equal weight everywhere; pick one dominant per section.
- Long body text in a geometric display face.
- Mistaking it for "Memphis" (squiggles, pastel chaos).

## Implementation guidance

CSS grid with square cells (`grid-auto-rows: minmax(0, 1fr)` and `aspect-ratio: 1` on the container). Draw shapes with `border-radius`, `clip-path: polygon()` for triangles and quarter circles via `border-radius: 100% 0 0 0`.

## CSS example

```css
.bauhaus { display: grid; grid-template-columns: repeat(6, 1fr); grid-auto-rows: minmax(120px, auto); gap: 0; background: var(--surface); color: var(--ink); font-family: "Jost", "Futura", sans-serif; }
.b-title { grid-column: 1 / 5; padding: 32px; font-size: clamp(48px, 8vw, 120px); font-weight: 800; line-height: .92; text-transform: lowercase; }
.b-circle { grid-column: 5 / 7; grid-row: 1 / 3; background: var(--red); border-radius: 50%; aspect-ratio: 1; align-self: center; display: grid; place-items: center; color: #fff; font-size: 48px; font-weight: 700; }
.b-quarter { background: var(--blue); border-radius: 100% 0 0 0; aspect-ratio: 1; }
.b-tri { background: var(--yellow); clip-path: polygon(0 100%, 50% 0, 100% 100%); aspect-ratio: 1; }
.b-bar { grid-column: 1 / -1; height: 8px; background: var(--ink); }
.b-btn { background: var(--red); color: #fff; border: 0; padding: 18px 28px; font: 700 18px/1 "Jost", sans-serif; text-transform: lowercase; }
.b-btn:hover { background: var(--ink); }
.b-btn:focus-visible { outline: 4px solid var(--blue); outline-offset: 3px; }
```
