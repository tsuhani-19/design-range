# Risograph Print

> The look of small-batch print: two or three spot inks, visible overprint, slight misregistration, halftone grain and paper that shows through.

## Design philosophy

A risograph is a stencil duplicator loved by zine makers, small publishers and illustrators. Each colour is a separate ink pass, so designs use a few spot colours that mix where they overlap, register a little imperfectly and leave grain. On screen the style signals independence, craft and community: things made by people, not by a brand department. It works because the limits are real: few colours, flat shapes, honest texture. Fake it with too many colours or glossy effects and it stops reading as print.

## Visual characteristics

- Two or three spot inks (fluorescent pink, medium blue, yellow, teal, red) plus a dark ink for text.
- Overprint: shapes overlap with `mix-blend-mode: multiply`, making a third colour where they cross.
- Misregistration: one ink layer offset by 2–4px from the other.
- Grain and halftone texture on fills, never on text.
- Cut-paper shapes, hand-drawn marks, stamped labels, stapled-zine layouts.

## Suitable products

Independent publishers and zines, bookshops and print shops, illustrators and artists, music labels and gig posters, community organisations, craft markets, small food and drink brands, festivals and workshops.

## Color direction

```css
:root {
  --surface: #f3efe6;       /* uncoated paper */
  --text: #232323;          /* riso black ink, 13.7:1 on surface */
  --text-muted: #545049;    /* 7.0:1 on surface */
  --accent: #005f99;        /* deep blue for links and small text, 5.9:1 on surface */
  --ink-blue: #0078bf;      /* riso medium blue, 4.1:1 on surface: shapes and large type only */
  --ink-pink: #ff48b0;      /* fluorescent pink; dark text on it 5.1:1 */
  --ink-yellow: #ffe800;    /* dark text on it 12.6:1 */
}
```

Choose two of the three inks for a page; three only for posters. Dark expression is rare in print: if needed, use a dark blue `#14213d` ground with pink and yellow inks and `mix-blend-mode: screen`.

## Typography

- Display: **Bricolage Grotesque** (variable, quirky), **Darker Grotesque**, or a chunky serif such as **DM Serif Display**.
- Body: **IBM Plex Sans** or **Public Sans** at 17px; **IBM Plex Mono** for labels, dates and prices.
- Headlines can be set in an ink colour with an offset duplicate in a second ink to suggest misregistration.
- Keep body text in the dark ink only.

## Layout

[Gallery grid](../layout-patterns.md#31-gallery-grid), [Product listing grid](../layout-patterns.md#34-product-listing-grid), [Overlapping composition](../layout-patterns.md#11-overlapping-composition), [Magazine grid](../layout-patterns.md#10-magazine-grid). Zine-like: a clear column of content with posters, covers and shapes slightly overlapping the edges. Prices and dates in mono, aligned.

## Backgrounds

Uncoated paper colour, a light noise texture (SVG `feTurbulence` at low opacity), halftone dot fills inside shapes, and overprinting ink shapes. No gradients except as halftone simulations.

## Borders and shadows

No shadows. Borders in dark ink at 1.5–2px; dashed borders for "cut here" moments. Radius 0 or slightly irregular (use `border-radius` with uneven values for cut-paper shapes).

## Components

- Buttons: ink-coloured block with dark text, or dark ink block with paper text; a duplicate offset layer on hover.
- Product cards: cover image with a thin dark frame, title in display face, price in mono.
- Tags: stamped look, uppercase mono, rotated a few degrees.
- Dividers: dashed lines or hand-drawn SVG strokes.

## Motion

Minimal and tactile: misregistration offset shifts 2px on hover, stamps "press" with a quick scale. 120–200ms. No looping animation. Reduced motion removes offsets.

## Common mistakes

- Too many colours; three inks is the ceiling.
- Grain over body text, which harms legibility.
- Fluorescent pink or medium blue used for small text below 4.5:1.
- Glossy shadows, glass or gradients that contradict the print metaphor.
- Over-heavy textures that make the page slow; keep them small and tiled.

## Implementation guidance

Define inks as tokens and build overprint with `mix-blend-mode: multiply` on positioned layers inside an `isolation: isolate` container. Generate grain once as a small inline SVG data URI and tile it at 8–12% opacity on fills only. Test text contrast on every ink it sits on; use `--accent` for links instead of the lighter riso blue.

## CSS example

```css
.riso { isolation: isolate; position: relative; background: var(--surface); color: var(--text); padding: clamp(32px, 6vw, 80px) 24px; }
.riso__title { position: relative; font: 800 clamp(48px, 9vw, 120px)/.9 "Bricolage Grotesque", sans-serif; color: var(--ink-blue); }
.riso__title::after { content: attr(data-text); position: absolute; inset: 0; color: var(--ink-pink); mix-blend-mode: multiply; translate: 3px -2px; pointer-events: none; }
.riso__shape { position: absolute; z-index: -1; width: 38vw; max-width: 420px; aspect-ratio: 1; right: 4%; top: 10%; border-radius: 47% 53% 44% 56% / 52% 45% 55% 48%; background: radial-gradient(circle, rgba(35,35,35,.22) 1px, transparent 1.6px) 0 0 / 6px 6px, var(--ink-yellow); mix-blend-mode: multiply; }
.riso__grain::before { content: ""; position: absolute; inset: 0; pointer-events: none; opacity: .1; background: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='120' height='120'%3E%3Cfilter id='n'%3E%3CfeTurbulence baseFrequency='.9' numOctaves='2'/%3E%3C/filter%3E%3Crect width='120' height='120' filter='url(%23n)'/%3E%3C/svg%3E"); }
.riso__tag { display: inline-block; font: 600 12px/1 "IBM Plex Mono", monospace; letter-spacing: .1em; text-transform: uppercase; border: 2px solid var(--text); padding: 6px 8px; rotate: -3deg; }
.riso__btn { background: var(--ink-pink); color: var(--text); border: 2px solid var(--text); padding: 14px 22px; font: 700 16px/1 "IBM Plex Sans", sans-serif; box-shadow: 4px 4px 0 var(--ink-blue); transition: box-shadow .15s, translate .15s; }
.riso__btn:hover { translate: -2px -2px; box-shadow: 6px 6px 0 var(--ink-blue); }
@media (prefers-reduced-motion: reduce) { .riso__btn { transition: none; } .riso__btn:hover { translate: none; } }
```
