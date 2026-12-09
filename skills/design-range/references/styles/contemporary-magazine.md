# Contemporary Magazine

> Curated spreads: big serif display, confident crops, colour blocks and pacing that alternates density and air.

## Design philosophy

Contemporary magazine design (think independent print magazines and their web counterparts) treats each section like a spread. It is more visual and more varied than Editorial: huge headlines, image-led compositions, colour fields, unexpected crops and strong art direction. Pacing matters: a dense spread is followed by a breathing one.

## Visual characteristics

- Very large serif or grotesque display headlines, sometimes overlapping images.
- Asymmetric spreads: image on one side bleeding off the edge, text block on the other.
- Section colour fields; kickers, issue numbers, page-number-like metadata.
- Mixed image sizes in a deliberate rhythm.
- Captions, credits, and small typographic details.

## Suitable products

Media and culture brands, fashion, lifestyle, design studios, creative portfolios, brand storytelling, annual reports with personality, editorial-led commerce.

## Color direction

Neutral base with one or two strong section colours that change per story.

```css
:root {
  --surface: #f4f1ec;
  --text: #121212;           /* 16.6:1 */
  --text-muted: #555049;     /* 7.1:1 */
  --rule: #121212;
  --spread-1: #e9452c;       /* tomato; ink text 4.8:1 */
  --spread-2: #1d3b2f;       /* forest; cream text 10.8:1 */
  --spread-3: #f1d6c4;       /* blush; ink text */
}
```

## Typography

- Display serif: **Instrument Serif**, **DM Serif Display**, **Playfair Display** (italic is distinctive), **Gloock**.
- Grotesque: **Instrument Sans**, **Schibsted Grotesk**, **Hanken Grotesk**.
- Display 80–200px with tight leading (0.9–1.0); text 17–19px; kickers 12px caps tracked.
- Mix italic display with upright for emphasis rather than colour.

## Layout

[Magazine grid](../layout-patterns.md#10-magazine-grid), [Full-bleed image composition](../layout-patterns.md#4-full-bleed-image-composition), [Overlapping composition](../layout-patterns.md#11-overlapping-composition), [Multi-column editorial](../layout-patterns.md#21-multi-column-editorial-layout), [Horizontal scrolling sections](../layout-patterns.md#6-horizontal-scrolling-sections) for galleries.

## Backgrounds

Image-led and colour-field sections; split-colour sections; paper-tone neutral between stories.

## Borders and shadows

Square images, thin black rules for structure, no shadows. Radius 0.

## Components

- Story teaser: kicker, big headline, standfirst, image with credit.
- Navigation: masthead with issue/section labels; menu overlay with large type.
- Buttons: text links with arrows or underlined caps.
- Captions: small sans, numbered figures.

## Motion

Scroll-driven reveals of images (clip-path wipes), headline lines sliding in once, sticky images while text scrolls. Reduced motion: final state.

## Common mistakes

- Using generic stock photos; the style depends on art direction.
- Headline overlap that hides text or breaks on mobile.
- Every section in the same layout, losing the pacing.
- Thin display serif at small sizes.

## Implementation guidance

Plan the spread sequence before coding (a list: "spread 1 full-bleed image + overlapping title; spread 2 three-column text; spread 3 colour field quote…"). Use grid overlap rather than absolute positioning; test overlaps at every breakpoint.

## CSS example

```css
.spread { display: grid; grid-template-columns: repeat(12, 1fr); column-gap: 20px; padding: 64px 0; background: var(--surface); color: var(--text); }
.spread__img { grid-column: 1 / 8; grid-row: 1 / 3; margin-left: calc(-1 * clamp(16px, 4vw, 48px)); }
.spread__img img { width: 100%; height: 100%; object-fit: cover; aspect-ratio: 4 / 5; }
.spread__kicker { grid-column: 9 / -1; grid-row: 1; font: 600 12px/1 "Instrument Sans", sans-serif; letter-spacing: .14em; text-transform: uppercase; align-self: end; }
.spread__title { grid-column: 6 / -1; grid-row: 2; z-index: 1; font: 400 clamp(56px, 10vw, 168px)/.9 "Instrument Serif", Georgia, serif; letter-spacing: -.02em; margin: 0; }
.spread__title em { font-style: italic; }
.spread__dek { grid-column: 9 / -1; font: 400 18px/1.5 "Instrument Sans", sans-serif; color: var(--text-muted); }
.spread--field { background: var(--spread-2); color: #f4f1ec; }
@media (max-width: 800px) { .spread__img, .spread__kicker, .spread__title, .spread__dek { grid-column: 1 / -1; grid-row: auto; margin-left: 0; } }
```
