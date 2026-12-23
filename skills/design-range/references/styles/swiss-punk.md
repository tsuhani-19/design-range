# Swiss Punk

> The Swiss grid, learned perfectly and then broken on purpose: layered type, shifted baselines, fluorescent ink and visible process.

## Design philosophy

Swiss Punk (often called New Wave typography) came from designers trained in the International Style who started to question its neutrality. They kept the grid and the grotesque type but layered, rotated, spaced and overprinted them until the page had energy and voice. For digital products it suits brands that want intellectual credibility and edge at the same time: design schools, cultural institutions, music labels, studios. It is not random. Every "broken" element is measured against an underlying grid, and that is what separates it from chaos.

## Visual characteristics

- A visible or implied modular grid, with some elements snapped to it and some deliberately off it.
- Type at extreme scale contrasts: one huge word, many tiny labels.
- Letter-spacing extremes, stacked and rotated words, text set in blocks or columns of single letters.
- Overprinting: shapes and type overlapping with `mix-blend-mode: multiply`.
- One fluorescent or warm red ink plus black on warm paper.
- Process marks: rules, crop marks, numbers, coordinates.

## Suitable products

Design schools and courses, museums and cultural programmes, record labels and music events, type foundries, creative studios, architecture and design publications, conference sites with a strong identity.

## Color direction

```css
:root {
  --surface: #f4f1ea;       /* warm paper */
  --text: #111111;          /* 16.7:1 on surface */
  --text-muted: #4a4740;    /* 8.2:1 on surface */
  --accent: #e03200;        /* signal red, 4.0:1 on surface: large display type and shapes only */
  --accent-text: #b02800;   /* darker red for links and small text */
  --ink-fluoro: #ff5a1f;    /* overprint fills; black text on it 6.1:1 */
  --rule: #111111;
}
```

Small red text must use `--accent-text`. Dark expression: black ground, paper-coloured type, fluorescent ink kept the same; overprints switch to `mix-blend-mode: screen`.

## Typography

- One grotesque family in many widths and weights: **Archivo** (variable width), **Schibsted Grotesk**, **Hanken Grotesk**.
- Display: the same family at black weight and extreme sizes, or **Archivo Black**.
- Labels: tiny uppercase with wide tracking (`.12em` or more), often rotated 90°.
- Body stays sober: 16–17px, normal tracking, flush left. The punk lives in display type, not paragraphs.

## Layout

[Asymmetric grid](../layout-patterns.md#2-asymmetric-grid), [Typography-led hero](../layout-patterns.md#5-typography-led-hero), [Overlapping composition](../layout-patterns.md#11-overlapping-composition), [Magazine grid](../layout-patterns.md#10-magazine-grid). Start from a 12-column grid, set reading content cleanly on it, then let display type and shapes cross column edges, bleed off the viewport or rotate.

## Backgrounds

Plain warm paper. Large flat ink shapes (circles, bars) overprinted under type. Optional faint grid lines to show the structure being broken. No photographic textures, no gradients.

## Borders and shadows

No shadows. Heavy black rules (3–6px) and hairlines (1px) together. Radius 0, except perfect circles as shapes.

## Components

- Navigation: a column of tiny uppercase links, or links set rotated along the page edge on large screens (horizontal on mobile).
- Buttons: black block with paper text, or text with a thick underline. No pills.
- Cards: avoided; use rule-separated lists with large numbers.
- Event and programme listings: tabular, with huge dates and tiny metadata.

## Motion

Abrupt and typographic: letter-spacing or weight animating on hover (variable fonts), elements snapping into place (90–140ms, linear or steps). Scroll can shift layers at slightly different speeds. Reduced motion removes all of it.

## Common mistakes

- Breaking the grid everywhere, so nothing reads as intentional.
- Rotating or overprinting body text.
- Red text that fails contrast at small sizes.
- Mixing in rounded cards, shadows or gradients from other directions.
- Forgetting mobile: rotated labels and bleeding type need a simpler arrangement on narrow screens.

## Implementation guidance

Build the clean grid first and ship it; then add the breaks as separate classes (`.bleed`, `.rotate-90`, `.overprint`). Use `writing-mode: vertical-rl` for rotated labels so they stay selectable and accessible. Clamp display sizes so huge words do not overflow at 390px; test with `overflow-x` checks. Keep reading order in the DOM equal to visual order.

## CSS example

```css
.punk { display: grid; grid-template-columns: repeat(12, minmax(0, 1fr)); column-gap: 16px; padding: 24px; background: var(--surface); color: var(--text); overflow: clip; }
.punk__word { grid-column: 1 / -1; font: 900 clamp(64px, 17vw, 260px)/.8 "Archivo", sans-serif; font-stretch: 62%; letter-spacing: -.04em; margin-left: -.06em; }
.punk__word span { color: var(--accent); }
.punk__label { grid-column: 12; writing-mode: vertical-rl; rotate: 180deg; font: 600 11px/1 "Archivo", sans-serif; letter-spacing: .18em; text-transform: uppercase; }
.punk__disc { grid-column: 7 / span 5; grid-row: 1 / span 2; aspect-ratio: 1; border-radius: 50%; background: var(--ink-fluoro); mix-blend-mode: multiply; translate: 0 18%; }
.punk__body { grid-column: 2 / span 5; font: 400 17px/1.55 "Archivo", sans-serif; border-top: 5px solid var(--rule); padding-top: 12px; }
.punk__body a { color: var(--accent-text); text-decoration-thickness: 2px; }
.punk__list li { display: grid; grid-template-columns: 8ch 1fr; border-top: 1px solid var(--rule); padding: 10px 0; font-variant-numeric: tabular-nums; }
@media (max-width: 700px) { .punk__label { writing-mode: horizontal-tb; rotate: 0deg; grid-column: 1 / -1; } .punk__disc { grid-column: 5 / -1; } .punk__body { grid-column: 1 / -1; } }
```
