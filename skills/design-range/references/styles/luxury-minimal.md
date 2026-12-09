# Luxury Minimal

> Space as a signal of value. Few elements, high-contrast serif, slow and deliberate.

## Design philosophy

Luxury minimalism communicates quality by withholding. Generous margins, a restrained palette and exquisite type say "we do not need to shout". Each element is given room and time. It is not just "minimal": the craft is in proportions, typographic detail and the quality of imagery.

## Visual characteristics

- Very large margins and vertical spacing; often one idea per viewport.
- High-contrast didone or refined serif display, small light sans for UI.
- Uppercase micro-labels with wide tracking.
- Photography is large, quiet and high quality; no stock clichés.
- Almost no colour; ivory, black, a deep tone (bottle green, oxblood, navy), sometimes a muted metallic.

## Suitable products

Fashion, jewellery, hospitality, premium real estate, private banking, perfume, high-end services, premium tiers of consumer fintech. Wrong for dense tools or anything where speed of scanning matters.

## Color direction

```css
:root {
  --surface: #f7f4ee;   /* ivory */
  --surface-deep: #14211b; /* bottle green for inverse sections */
  --text: #161513;
  --text-muted: #6b665d;  /* 5.2:1 on ivory */
  --rule: #d8d2c6;
  --accent: #8c7355;      /* muted bronze, use for rules and small marks, not body text */
}
```

Muted metallics fail as text colour; use them only for decorative rules or large display text (check 3:1). Dark expression: `--surface-deep` as page, ivory text.

## Typography

- Display: **Bodoni Moda**, **Cormorant Garamond** (600+ at large sizes), **Italiana**, **Playfair Display** (sparingly).
- Text/UI: **Jost** (light/regular), **Montserrat** is overused; prefer Jost or **Hanken Grotesk** at 300–400.
- Display 48–96px, weight 400–500, `letter-spacing: -0.01em`; labels 11–12px uppercase with `letter-spacing: .18em–.25em`.
- Body 16–17px light-regular, `line-height: 1.7`; keep body weight ≥ 300 and test contrast.

## Layout

[Full-bleed image composition](../layout-patterns.md#4-full-bleed-image-composition), [Product showcase](../layout-patterns.md#16-product-showcase), [Minimalist single-column](../layout-patterns.md#22-minimalist-single-column-layout), [Split-screen hero](../layout-patterns.md#1-split-screen-hero). Centered compositions work here, with strong vertical rhythm.

## Backgrounds

Solid ivory or deep tone; full-bleed photography; never patterns or gradients beyond a subtle photographic vignette.

## Borders and shadows

Hairlines (`1px`, low-contrast rule colour). No radius on images; 0–2px on buttons. No shadows.

## Components

- Buttons: outlined hairline or text with long underline; uppercase tracked label.
- Navigation: sparse, centered wordmark, few links, often a menu overlay.
- Product cards: image, name, price; no badges, no stars.
- Forms: underline inputs, generous height.

## Motion

Slow: 400–800ms opacity and 8–16px translate with `cubic-bezier(.2,.7,.2,1)`. Image crossfades. No bounce. Respect reduced motion by removing translate.

## Common mistakes

- Light grey text at 300 weight that fails contrast.
- Too many typefaces or decorative script fonts.
- Using it on content-heavy pages so users scroll endlessly for information.
- Low-quality imagery, which destroys the effect immediately.

## Implementation guidance

Spacing tokens should go much larger than usual (`--space-9: 160px`, `--space-10: 240px`). Use `aspect-ratio` on media to prevent layout shift; lazy-load below-the-fold images; serve AVIF/WebP.

## CSS example

```css
.hero { min-height: 92svh; display: grid; place-items: end start; padding: clamp(24px, 6vw, 96px); background: var(--surface); }
.eyebrow { font: 400 11px/1 "Jost", sans-serif; letter-spacing: .24em; text-transform: uppercase; color: var(--text-muted); }
.hero h1 { font: 400 clamp(44px, 7vw, 104px)/1.02 "Bodoni Moda", "Didot", serif; letter-spacing: -.01em; margin: 24px 0 40px; max-width: 14ch; }
.link-cta { font: 400 12px/1 "Jost", sans-serif; letter-spacing: .2em; text-transform: uppercase; color: var(--text); text-decoration: none; padding-bottom: 10px; background: linear-gradient(currentColor 0 0) 0 100% / 100% 1px no-repeat; transition: background-size .6s cubic-bezier(.2,.7,.2,1); }
.link-cta:hover { background-size: 40% 1px; }
.section { padding-block: clamp(96px, 14vw, 240px); }
.rule { height: 1px; background: var(--rule); border: 0; }
```
