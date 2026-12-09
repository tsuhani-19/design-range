# Architectural Minimalism

> Space, plane and line. Interfaces composed like buildings: strong alignments, material neutrals, structural calm.

## Design philosophy

Architectural minimalism takes its cues from modernist and contemporary architecture: large planes, precise alignments, a restricted material palette (concrete, stone, glass, timber), and light as the main ornament. Sections behave like rooms, with thresholds between them. Unlike Luxury Minimal (status) or Japanese Minimalism (contemplation), its subject is structure: visible order, measured proportions, and generous scale.

## Visual characteristics

- Large flat planes of material tone (concrete grey, sandstone, chalk) meeting at hard edges.
- Long horizontal or vertical lines that run through multiple sections like structural members.
- Light, wide-tracked grotesque type; numbers and dimensions as content.
- Photography of space and light, cropped architecturally (strong verticals).
- Measured proportions (golden section, 1:2, 3:4) in block sizes.

## Suitable products

Architecture and engineering firms, real estate developments, furniture and lighting, museums, construction tech, premium developer infrastructure (when the brand wants solidity), spatial and 3D tools.

## Color direction

```css
:root {
  --surface: #eeece8;     /* chalk */
  --plane: #d9d6cf;       /* concrete light */
  --plane-deep: #2f3133;  /* basalt */
  --text: #1c1d1e;        /* 14:1 on chalk */
  --text-muted: #5c5e60;  /* 5.5:1 */
  --line: #1c1d1e;
  --accent: #a4572e;      /* corten steel, for a single mark per view */
}
```

Dark expression: `--plane-deep` surface with chalk text; lines in `#8a8c8e`.

## Typography

- **Hanken Grotesk** (light/regular), **Red Hat Display**, **Archivo** (with width axis), **Space Grotesk** (for technical flavour).
- Headings light (300–400) and large with open tracking (`0.01–0.04em`); labels 11–12px caps at `0.16em`.
- Body 16–17px, `line-height: 1.6`; numbers as dimension labels (`12 400 m²`).

## Layout

[Full-bleed image composition](../layout-patterns.md#4-full-bleed-image-composition), [Asymmetric grid](../layout-patterns.md#2-asymmetric-grid), [Sticky storytelling](../layout-patterns.md#13-sticky-storytelling-layout), [Timeline layout](../layout-patterns.md#9-timeline-layout) (project phases). Blocks sized by proportion; a persistent vertical line can act as a structural spine.

## Backgrounds

Material planes (solid tones), architectural photography, fine line drawings (plan/section style SVG) at low opacity.

## Borders and shadows

0 radius. Lines 1px, sometimes extended beyond containers. Shadows only as a single long, soft "cast" shadow on an object image, if at all.

## Components

- Navigation: thin top bar with section index numbers; or a vertical edge rail.
- Project cards: image with dimension/metadata line below, no box.
- Buttons: outlined thin rectangles or text with long arrow (→ drawn as a line).
- Data: specification tables with fine rules.

## Motion

Slow, spatial: image pans (scale 1.05 → 1), lines extending, sections sliding like doors. 600–900ms. Reduced motion: static.

## Common mistakes

- Grey on grey with poor contrast.
- Generic "minimal" without the structural lines and proportions that give it character.
- Too many accent marks; corten works once per view.
- Low-resolution photography.

## Implementation guidance

Define proportion tokens (`--ratio-golden: 1.618`) and use them in `aspect-ratio` and grid fractions. Build structural lines as pseudo-elements on a wrapper so they continue across sections.

## CSS example

```css
.site { position: relative; background: var(--surface); color: var(--text); font: 400 16px/1.6 "Hanken Grotesk", system-ui, sans-serif; }
.site::before { content: ""; position: absolute; top: 0; bottom: 0; left: 38.2%; width: 1px; background: var(--line); opacity: .25; pointer-events: none; }
.room { display: grid; grid-template-columns: 38.2% 61.8%; min-height: 80svh; border-top: 1px solid var(--line); }
.room__label { padding: 32px; font-size: 11px; letter-spacing: .16em; text-transform: uppercase; color: var(--text-muted); }
.room__title { font-weight: 300; font-size: clamp(40px, 6vw, 96px); line-height: 1.02; letter-spacing: .005em; margin: 0; padding: 32px; }
.room__plane { background: var(--plane); aspect-ratio: 1.618; }
.room--deep { background: var(--plane-deep); color: var(--surface); }
.spec { width: 100%; border-collapse: collapse; font-variant-numeric: tabular-nums; }
.spec td { border-top: 1px solid var(--line); padding: 12px 0; }
.link-arrow { display: inline-flex; align-items: center; gap: 12px; color: var(--text); text-decoration: none; }
.link-arrow::after { content: ""; width: 48px; height: 1px; background: currentColor; transition: width .6s cubic-bezier(.2,.7,.2,1); }
.link-arrow:hover::after { width: 96px; }
@media (max-width: 760px) { .room { grid-template-columns: 1fr; } .site::before { display: none; } }
```
