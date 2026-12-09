# Neo-brutalist

> Thick outlines, hard offset shadows and flat saturated colour. Loud, friendly and very graphic.

## Design philosophy

Neo-brutalism keeps brutalism's honesty (visible edges, flat colour, no illusionistic depth) but adds warmth and play. Elements look like cut paper or stickers: heavy black outlines, solid offset shadows, saturated fills. It is approachable and confident, and it stands out precisely because it refuses gradients and blur.

## Visual characteristics

- 2–4px black outlines on buttons, cards, inputs and images.
- Hard offset shadows (`4px 4px 0 #000`) with zero blur.
- Flat, saturated backgrounds: lemon, coral, mint, lilac, sky.
- Chunky grotesque headings; occasional stickers, badges and rotated labels.
- Elements that "press" down into their shadow on click.

## Suitable products

Consumer apps with a playful tone, creator tools, education, indie SaaS, community platforms, hackathon and event sites, developer tools with irreverent brands. Avoid for institutional, medical, legal or luxury contexts.

## Color direction

Cream or white base, black ink, 2–3 saturated fills with clear roles.

```css
:root {
  --surface: #fffaf0;
  --ink: #111111;
  --fill-1: #ffd23f;   /* primary action, highlights */
  --fill-2: #ff6b6b;   /* alerts, emphasis */
  --fill-3: #8ce4c4;   /* success, secondary blocks */
  --fill-4: #c9b6ff;   /* tags, quiet blocks */
  --shadow: 4px 4px 0 var(--ink);
}
```

Text is always `--ink` on fills (all fills above pass 4.5:1 with #111). Dark expression is rare; if needed use `#1a1a1a` surface with white outlines and the same fills.

## Typography

- **Space Grotesk**, **Bricolage Grotesque**, **Archivo** (heavy widths), **Lexend Mega** for small doses.
- Mono for code/tags: **DM Mono**, **Space Mono**.
- Scale ratio 1.333; headings 700–800 weight, `line-height: 1.0–1.1`, slight negative tracking.
- Body 17–18px at 400–500; avoid light weights, they disappear next to heavy outlines.

## Layout

[Bento layout](../layout-patterns.md#20-bento-layout) (one of its genuine homes), [Overlapping composition](../layout-patterns.md#11-overlapping-composition), stacked full-width colour bands. Slight rotations (`-2deg`) for stickers and badges only.

## Backgrounds

Flat fills per section; dotted or grid patterns in ink at low opacity are on-brand.

## Borders and shadows

`border: 3px solid var(--ink)`; radius either 0 or a small consistent 8–12px. Shadows: hard, offset, no blur. Never mix with soft shadows.

## Components

- Buttons: filled, outlined, hard shadow; on `:active` translate by the shadow offset and remove it.
- Cards: outlined, hard shadow, header strip in a fill colour.
- Inputs: outlined, thick focus ring in a fill colour plus outline.
- Tags: pill or rectangle, outlined, mono label.

## Motion

Snappy: 80–120ms translate on hover/press, small wiggle on success. No long fades.

## Common mistakes

- Thin 1px outlines, which look like a wireframe.
- Too many fill colours with no roles.
- Pastel fills with white text (fails contrast).
- Blurred shadows sneaking in from a component library default.

## Implementation guidance

Create `--ink`, `--shadow` and fill tokens and apply them through shared utility classes or component variants. Override library defaults (MUI elevation, shadcn ring) at the theme level rather than per component.

## CSS example

```css
.btn {
  font: 700 1rem/1 "Space Grotesk", system-ui, sans-serif;
  padding: .85rem 1.25rem;
  background: var(--fill-1);
  color: var(--ink);
  border: 3px solid var(--ink);
  border-radius: 10px;
  box-shadow: var(--shadow);
  transition: transform 90ms ease-out, box-shadow 90ms ease-out;
}
.btn:hover { transform: translate(-1px, -1px); box-shadow: 5px 5px 0 var(--ink); }
.btn:active { transform: translate(4px, 4px); box-shadow: 0 0 0 var(--ink); }
.btn:focus-visible { outline: 3px solid var(--fill-4); outline-offset: 3px; }
.panel { background: #fff; border: 3px solid var(--ink); border-radius: 10px; box-shadow: 6px 6px 0 var(--ink); }
.panel__head { background: var(--fill-3); border-bottom: 3px solid var(--ink); padding: .75rem 1rem; font-weight: 800; }
.sticker { display: inline-block; transform: rotate(-3deg); background: var(--fill-2); border: 3px solid var(--ink); padding: .25rem .6rem; font-weight: 800; }
@media (prefers-reduced-motion: reduce) { .btn { transition: none; } }
```
