# Monochromatic

> One hue, many values. Hierarchy comes from tone, weight and space, which forces clarity.

## Design philosophy

A monochromatic interface uses a single hue across tints and shades (plus near-neutrals). Removing hue as a variable makes hierarchy depend on lightness, size and weight, which tends to produce cleaner interfaces. It can be stark (black and white) or rich (an all-blue or all-green world). Status colours remain the one permitted exception, because they carry meaning.

## Visual characteristics

- One hue family from very light to very dark; text and surfaces drawn from it.
- Strong lightness steps between layers so surfaces separate without borders.
- Single typeface family in multiple weights.
- Images duotoned or desaturated to fit the hue.
- Accent is "more saturated" or "darker" of the same hue, not a new hue.

## Suitable products

Focused productivity tools, analytics, brand sites with a signature colour, documentation, reading apps, single-product launches, photography (black and white).

## Color direction

Generate a ramp in OKLCH so lightness steps are perceptually even.

```css
:root {
  --h: 250;  /* change hue once to re-skin everything */
  --mono-50:  oklch(97% 0.01 var(--h));
  --mono-100: oklch(93% 0.02 var(--h));
  --mono-200: oklch(86% 0.04 var(--h));
  --mono-400: oklch(68% 0.08 var(--h));
  --mono-600: oklch(48% 0.10 var(--h));
  --mono-800: oklch(30% 0.07 var(--h));
  --mono-950: oklch(17% 0.04 var(--h));
  --surface: var(--mono-50);
  --surface-raised: #ffffff;
  --text: var(--mono-950);
  --text-muted: var(--mono-600);
  --accent: var(--mono-600);
  --danger: oklch(55% 0.19 25);  /* status exception */
}
```

Provide sRGB hex fallbacks if you must support browsers without OKLCH (pre-2023). Verify contrast of `--text-muted` on `--surface` (aim ≥ 4.5:1; adjust lightness).

## Typography

One family with a wide weight range: **IBM Plex Sans**, **Source Sans 3**, **Instrument Sans**, **Geist**, or a serif such as **Literata** for reading products. Hierarchy through weight (300/400/600/800) and size. Ratio 1.25.

## Layout

Works with most patterns; strongest with [Minimalist single-column](../layout-patterns.md#22-minimalist-single-column-layout), [Sidebar dashboard](../layout-patterns.md#7-sidebar-dashboard) and [Documentation layout](../layout-patterns.md#18-documentation-layout) where tone separates zones.

## Backgrounds

Solid tonal surfaces; layered tonal blocks for sections; duotone imagery (CSS `mix-blend-mode: multiply` over a tone).

## Borders and shadows

Prefer tonal separation over borders. If shadows, tint them with the hue (`oklch(30% .07 var(--h) / .15)`). Radius consistent (4–8px).

## Components

- Buttons: primary darkest tone filled, secondary tint filled, tertiary text.
- Inputs: tinted fill rather than border.
- Charts: sequential ramp of the hue; categorical data needs patterns or labels since hue is fixed.
- Navigation: selected state by tone shift and weight.

## Motion

Minimal; tone shifts on hover (150ms). Focus rings in a high-contrast tone of the hue.

## Common mistakes

- Steps too close in lightness, so layers blur together.
- Muted text failing contrast because the hue was kept too saturated.
- Using hue-encoded charts that need multiple categories.
- Forgetting status colours, making errors invisible.

## Implementation guidance

Expose the hue as a single custom property so themes can be swapped. Use `color-mix(in oklch, …)` for hover tones. Test in grayscale: hierarchy should still read.

## CSS example

```css
body { background: var(--surface); color: var(--text); font: 400 16px/1.55 "IBM Plex Sans", system-ui, sans-serif; }
.app { display: grid; grid-template-columns: 240px 1fr; min-height: 100vh; }
.sidebar { background: var(--mono-100); padding: 24px 16px; }
.sidebar a { display: block; padding: 8px 12px; border-radius: 6px; color: var(--mono-800); text-decoration: none; }
.sidebar a[aria-current="page"] { background: var(--mono-200); color: var(--mono-950); font-weight: 600; }
.card { background: var(--surface-raised); border-radius: 8px; padding: 20px; box-shadow: 0 1px 2px oklch(30% .07 var(--h) / .12); }
.btn-primary { background: var(--mono-800); color: var(--mono-50); border: 0; border-radius: 6px; padding: 10px 16px; font-weight: 600; }
.btn-primary:hover { background: color-mix(in oklch, var(--mono-800), black 15%); }
.btn-secondary { background: var(--mono-100); color: var(--mono-800); border: 0; border-radius: 6px; padding: 10px 16px; }
:focus-visible { outline: 2px solid var(--mono-950); outline-offset: 2px; }
```
