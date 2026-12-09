# Japanese Minimalism

> Ma: meaningful emptiness. Asymmetric balance, natural materials, quiet type and a slow rhythm.

## Design philosophy

Rooted in concepts such as *ma* (the space between things), *kanso* (simplicity) and *shibui* (unobtrusive beauty). Emptiness is not absence; it frames what remains. Compositions are asymmetric but balanced, materials feel natural, and nothing competes for attention. Unlike Luxury Minimal, the goal is calm and contemplation rather than status.

## Visual characteristics

- Large areas of untouched surface with one or two carefully placed elements.
- Asymmetric placement: content offset to one side, balanced by space.
- Thin vertical or horizontal rules; occasional vertical text (`writing-mode: vertical-rl`) for labels.
- Natural, desaturated palette: washi off-white, sumi ink, indigo, moss, clay.
- Small type sizes relative to space; hierarchy through placement more than scale.

## Suitable products

Architecture and interiors, ceramics and craft, tea and food, wellness, meditation, boutique hotels, writing tools, calm productivity apps, photography portfolios.

## Color direction

```css
:root {
  --surface: #f4f1ea;     /* washi */
  --surface-alt: #ebe6dc;
  --text: #1f1d1a;        /* sumi */
  --text-muted: #6a655c;  /* 5.0:1 */
  --rule: #cfc8ba;
  --accent: #2d4a6b;      /* ai indigo, 8.1:1 */
  --accent-2: #5e6b45;    /* moss, for small marks */
}
```

Dark expression: `#1b1a18` with `#e8e3d8` text; accents lightened.

## Typography

- Latin serif: **Shippori Mincho**, **Zen Old Mincho**, **Cormorant Garamond** (light use).
- Latin/Japanese sans: **Zen Kaku Gothic New**, **Noto Sans JP**; for Japanese text use **Noto Serif JP** or **Shippori Mincho**.
- Small scale ratio (1.2). Body 15–17px, `line-height: 1.9` for Japanese text, `1.7` for Latin.
- Tracking slightly open (`0.02–0.06em`); headings rarely bold.
- Load only the CJK subsets you need; full Japanese fonts are large.

## Layout

[Minimalist single-column](../layout-patterns.md#22-minimalist-single-column-layout) offset to one side, [Asymmetric grid](../layout-patterns.md#2-asymmetric-grid), [Vertical storytelling](../layout-patterns.md#19-vertical-storytelling), [Gallery grid](../layout-patterns.md#31-gallery-grid) with irregular spacing.

## Backgrounds

Solid paper tones; subtle paper fibre texture at very low opacity; a single photograph with lots of surrounding space.

## Borders and shadows

0 radius. 1px rules, often short (not full width). No shadows.

## Components

- Buttons: text with a short rule, or a small outlined rectangle.
- Navigation: minimal, sometimes vertical along an edge.
- Lists: generous spacing, numbering in small serif figures.
- Images: no frames; captions small and offset.

## Motion

Slow fades (600–1000ms), gentle reveal of rules drawing across. Nothing bouncy. Reduced motion: show final state immediately.

## Common mistakes

- Using Japanese visual clichés (cherry blossoms, red suns, brush fonts) as decoration; that is pastiche, not minimalism.
- Centring everything; balance should be asymmetric.
- Too little contrast in muted text.
- Loading full CJK font files and slowing the page dramatically.

## Implementation guidance

Use a wide asymmetric grid (`grid-template-columns: 2fr 5fr 3fr`) and place content in the middle or edge track. For vertical labels use `writing-mode: vertical-rl; text-orientation: mixed;`. For CJK fonts, use Google Fonts' automatic unicode-range slicing or subset manually.

## CSS example

```css
.ma { display: grid; grid-template-columns: 2fr 5fr 3fr; min-height: 100svh; background: var(--surface); color: var(--text); }
.ma__label { grid-column: 1; justify-self: end; writing-mode: vertical-rl; font: 400 12px/1 "Zen Kaku Gothic New", sans-serif; letter-spacing: .3em; color: var(--text-muted); padding: 64px 24px; }
.ma__body { grid-column: 2; align-self: center; max-width: 34ch; }
.ma__body h1 { font: 400 clamp(28px, 3.2vw, 44px)/1.5 "Shippori Mincho", "Times New Roman", serif; letter-spacing: .04em; margin: 0 0 32px; }
.ma__body p { font: 400 16px/1.9 "Zen Kaku Gothic New", sans-serif; color: var(--text-muted); }
.ma__rule { width: 48px; height: 1px; background: var(--text); margin: 40px 0; transform-origin: left; }
@media (prefers-reduced-motion: no-preference) { .ma__rule { animation: draw 1.2s cubic-bezier(.4,0,.2,1) both; } }
@keyframes draw { from { transform: scaleX(0); } }
@media (max-width: 720px) { .ma { grid-template-columns: 1fr; padding: 32px; } .ma__label { writing-mode: horizontal-tb; justify-self: start; padding: 0 0 24px; } .ma__body { grid-column: 1; } }
```
