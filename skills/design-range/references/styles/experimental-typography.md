# Experimental Typography

> Type is the image. Variable axes, scale, rhythm and rule-breaking with enough control to stay readable.

## Design philosophy

When typography carries the entire visual identity, the page becomes a poster. Experimental typography plays with scale, width, weight, rotation, overlap, outline and animation along variable font axes. It is expressive and memorable, ideal for creative people and cultural work. Its discipline: the primary message must still be readable in under two seconds, and body text stays conventional.

## Visual characteristics

- One or two display faces doing extreme things (very wide, very condensed, outlined, stretched across the viewport).
- Variable font axes animated or responding to scroll/pointer.
- Text set on paths, vertically, or in overlapping layers.
- Minimal colour (often black/white plus one) so type dominates.
- Grid-breaking placements with a clear underlying grid.

## Suitable products

Designer and artist portfolios, type foundries, creative agencies, cultural festivals, music releases, exhibition sites, campaign microsites.

## Color direction

Minimal: let contrast come from type mass.

```css
:root {
  --surface: #ecebe6;
  --text: #0b0b0b;
  --text-muted: #55544f;    /* 6.4:1 */
  --accent: #ff4d00;        /* one vivid accent for a single word or mark */
  --invert-surface: #0b0b0b;
  --invert-text: #ecebe6;
}
```

## Typography

- Variable display: **Anybody** (width 50–150), **Big Shoulders Display**, **Unbounded**, **Syne**, **Bricolage Grotesque** (width/optical size), **Fraunces** (soft/wonk), **Climate Crisis** (YEAR axis, conceptual use).
- Body: a quiet companion, **Instrument Sans** or **IBM Plex Sans**, 16–18px.
- Use `clamp()` and viewport units for display; ensure text does not overflow at 320px.
- `font-variation-settings` for custom axes; prefer registered properties (`font-weight`, `font-stretch`) when available.

## Layout

[Typography-led hero](../layout-patterns.md#5-typography-led-hero), [Index list layout](../layout-patterns.md#28-index-list-layout) (huge project names), [Overlapping composition](../layout-patterns.md#11-overlapping-composition), [Horizontal scrolling sections](../layout-patterns.md#6-horizontal-scrolling-sections).

## Backgrounds

Plain. Sometimes inverted sections. Type itself creates texture (repeated words as background, low contrast, `aria-hidden`).

## Borders and shadows

None, except text outlines (`-webkit-text-stroke`) used deliberately. Radius irrelevant; keep UI controls simple and square.

## Components

- Project index: large names that change axis on hover, with a preview image following the pointer (optional, hidden for touch).
- Navigation: minimal text links in corners.
- Buttons: text links; underline or axis change on hover.

## Motion

Axis animation (weight/width) on hover or scroll, 300–600ms. Scroll-linked stretch using `animation-timeline: scroll()` where supported, with a static fallback. Reduced motion: no axis animation.

## Common mistakes

- Unreadable primary message.
- Overflowing display text on mobile.
- Decorative text not hidden from screen readers (duplicated words read aloud).
- Using experimental faces for body copy.

## Implementation guidance

Load variable fonts as a single file with axis ranges (`wdth,wght@50..150,100..900` on Google Fonts). Use `aria-hidden="true"` for purely decorative repeated text, with the real heading available once. Test with long words and real names.

## CSS example

```css
.type-hero { min-height: 100svh; display: grid; align-content: end; padding: 24px; background: var(--surface); color: var(--text); overflow: hidden; }
.type-hero h1 { margin: 0; font-family: "Anybody", "Arial Narrow", sans-serif; font-size: clamp(56px, 17vw, 320px); line-height: .8; font-weight: 800; font-stretch: 150%; text-transform: uppercase; letter-spacing: -.02em; }
.type-hero h1 .narrow { font-stretch: 50%; font-weight: 300; }
.type-hero h1 .outline { color: transparent; -webkit-text-stroke: 2px var(--text); }
.index a { display: block; font-family: "Anybody", sans-serif; font-size: clamp(32px, 7vw, 112px); line-height: 1; font-stretch: 75%; font-weight: 400; color: var(--text); text-decoration: none; border-top: 1px solid var(--text); }
@media (prefers-reduced-motion: no-preference) { .index a { transition: font-stretch .4s cubic-bezier(.2,.8,.2,1), font-weight .4s; } }
.index a:hover, .index a:focus-visible { font-stretch: 150%; font-weight: 800; outline: none; }
.index a:focus-visible { background: var(--accent); }
```
