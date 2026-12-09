# Organic

> Warmth from nature: earth tones, soft irregular shapes, tactile texture and gentle movement.

## Design philosophy

Organic design counters the hard edges of software with forms and materials that feel grown rather than manufactured. Curves are irregular, colours come from soil, plants and clay, and texture (paper, grain) gives surfaces a hand-made quality. It should feel calm and human, not twee.

## Visual characteristics

- Irregular blob or pebble shapes used as image masks and section edges.
- Earthy palette: terracotta, ochre, sage, olive, clay, oat.
- Soft serif headlines with personality; friendly humanist sans for body.
- Paper or grain texture at low opacity.
- Hand-drawn accents (underlines, arrows) used sparingly.

## Suitable products

Food and recipes, wellness and therapy, sustainability, gardening, family and parenting, local businesses, craft marketplaces, mental-health apps (calm variant).

## Color direction

```css
:root {
  --surface: #f5efe4;     /* oat */
  --surface-alt: #ebe0cd;
  --text: #2b2620;        /* 13:1 */
  --text-muted: #6b5f50;  /* 5.4:1 */
  --clay: #b5532f;        /* primary action; white text 4.8:1 */
  --sage: #7d8f69;        /* decorative fills, large text */
  --ochre: #d39b2a;       /* highlights, ink text only */
  --moss: #3f4a33;        /* deep sections, oat text 8.3:1 */
}
```

Dark expression: `--moss` or `#221e19` surface with oat text.

## Typography

- Display: **Fraunces** (use SOFT axis 50–100, WONK 1), **DM Serif Display**, **Gloock**.
- Body: **Figtree**, **Karla**, **Nunito Sans**, **Outfit**.
- Scale ratio 1.25; headings 500–700 weight, `line-height: 1.1`; body 17–18px, `line-height: 1.6`.

## Layout

[Overlapping composition](../layout-patterns.md#11-overlapping-composition), [Split-screen hero](../layout-patterns.md#1-split-screen-hero) with masked imagery, [Vertical storytelling](../layout-patterns.md#19-vertical-storytelling), [Gallery grid](../layout-patterns.md#31-gallery-grid) with varied shapes.

## Backgrounds

Solid earth tones, subtle grain (SVG `feTurbulence`), wavy section dividers via SVG, layered blob shapes behind images. Blobs are justified here because softness is the concept; still keep them few and behind content.

## Borders and shadows

Large radii (20–40px) or irregular `border-radius: 60% 40% 55% 45% / 50% 60% 40% 50%`. Shadows soft and warm-tinted if used (`0 12px 30px rgb(80 50 20 / .12)`).

## Components

- Buttons: pill or rounded, clay fill, slight lift on hover.
- Cards: rounded, oat-tinted, with photographic tops masked to organic shapes.
- Inputs: rounded, warm border, generous padding.
- Tags: pill, sage tint.

## Motion

Gentle easing (`cubic-bezier(.3,.7,.4,1)`), 250–400ms. Subtle morphing of a blob over many seconds is acceptable in the hero only, and paused under reduced motion.

## Common mistakes

- Too many blobs, making the page look like a template from 2019.
- Muddy low-contrast earth tones on earth tones.
- Script or handwritten fonts for body text.
- Applying texture over text, reducing legibility.

## Implementation guidance

Use an inline SVG noise filter or a tiny tiled PNG for grain; place it in a pseudo-element with `pointer-events: none`. For organic masks prefer `border-radius` shapes or SVG `clipPath`; both are cheap.

## CSS example

```css
body { background: var(--surface); color: var(--text); font: 400 17px/1.6 "Figtree", system-ui, sans-serif; }
.grain::after { content: ""; position: fixed; inset: 0; pointer-events: none; opacity: .06; background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E"); }
h1, h2 { font-family: "Fraunces", Georgia, serif; font-variation-settings: "SOFT" 100, "WONK" 1; font-weight: 600; line-height: 1.08; }
.pebble { border-radius: 58% 42% 52% 48% / 46% 58% 42% 54%; overflow: hidden; aspect-ratio: 4 / 5; }
.pebble img { width: 100%; height: 100%; object-fit: cover; }
.btn { background: var(--clay); color: #fff; border: 0; border-radius: 999px; padding: 14px 26px; font-weight: 600; transition: transform .3s cubic-bezier(.3,.7,.4,1), box-shadow .3s; }
.btn:hover { transform: translateY(-2px); box-shadow: 0 10px 24px rgb(181 83 47 / .25); }
.wave { display: block; width: 100%; height: 48px; color: var(--surface-alt); }
```
