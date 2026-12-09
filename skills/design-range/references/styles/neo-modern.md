# Neo-modern

> Polished product SaaS: clean sans, layered surfaces, product UI front and centre. Excellent when chosen, generic when defaulted to.

## Design philosophy

Neo-modern is the contemporary SaaS idiom: crisp type, careful spacing, subtle depth, and real product UI as the hero. It is in this library because it is often the right answer for product-led software, and because agents default to it constantly. Use it deliberately: the version worth shipping has a specific brand colour, a real product screenshot, precise details (1px borders with alpha, tuned shadows) and restraint with gradients and glow.

## Visual characteristics

- Product screenshots or live UI fragments as the main visual.
- Clean geometric/neo-grotesque sans with tight headline tracking.
- Light neutral or very dark neutral surfaces with subtle layering.
- Fine borders with alpha (`rgb(0 0 0 / .08)`) plus soft multi-layer shadows.
- Gradients only as subtle light (a single spotlight, a tint behind the product), never as rainbow washes.

## Suitable products

Product-led B2B SaaS, consumer fintech apps, productivity tools, collaboration software, developer platforms with broad audiences.

## Color direction

Choose a specific brand hue and avoid the default violet unless it is the brand.

```css
:root {
  --surface: #fafaf9;
  --surface-raised: #ffffff;
  --text: #18181b;           /* 17:1 */
  --text-muted: #5b5b66;     /* 6.4:1 */
  --border: rgb(24 24 27 / .09);
  --brand: #0e7c66;          /* e.g. a deep teal brand; white text 5.1:1 */
  --brand-soft: #e3f3ee;
  --shadow-sm: 0 1px 2px rgb(24 24 27 / .06);
  --shadow-md: 0 1px 2px rgb(24 24 27 / .04), 0 8px 24px -6px rgb(24 24 27 / .12);
}
```

Dark expression: `#0c0c0e` surface, `#141417` raised, `rgb(255 255 255 / .08)` borders; brand lightened for contrast.

## Typography

- **Geist**, **Manrope**, **Plus Jakarta Sans**, **Onest**, **Instrument Sans**. Avoid automatically picking Inter; if the project already uses Inter, keep it and get distinction elsewhere.
- Mono: **Geist Mono**, **JetBrains Mono**.
- Headline 48–72px, weight 600, `letter-spacing: -0.03em`, `line-height: 1.05`. Body 16–17px, `line-height: 1.55`.

## Layout

[Product showcase](../layout-patterns.md#16-product-showcase), [Interactive product walkthrough](../layout-patterns.md#25-interactive-product-walkthrough), [Sticky storytelling](../layout-patterns.md#13-sticky-storytelling-layout), [Comparison layout](../layout-patterns.md#17-comparison-layout). Use bento only if features are truly independent.

## Backgrounds

Solid neutral; a single radial spotlight tinted with the brand behind the product shot; fine dotted grid in a hero at low opacity.

## Borders and shadows

Radius 8–12px for containers, 6–8px for controls (keep the scale consistent). 1px alpha borders plus layered shadows for raised elements only.

## Components

- Buttons: primary brand fill, secondary white with border; 36–44px height.
- Nav: sticky top bar with blur only if content scrolls under it visibly; otherwise solid.
- Feature sections: alternating text + product UI, not icon-card grids.
- Pricing: comparison table with highlighted plan, not three identical cards with a gradient border.

## Motion

Smooth: 150–250ms `cubic-bezier(.2,.8,.2,1)`; product UI fragments animate to demonstrate real behaviour. Avoid floating/bobbing decorations.

## Common mistakes

- Violet-to-blue gradient hero with glowing orbs (the default this skill exists to question).
- Three icon cards for features.
- Fake dashboard screenshots with lorem data.
- Glassmorphism on every surface.
- Gradient text on every headline.

## Implementation guidance

Capture real UI (or build realistic fragments in HTML) for the hero. Keep shadow and radius tokens small in number. If using Tailwind, extend the theme with the tokens above rather than using default `indigo`/`violet` classes.

## CSS example

```css
.hero { position: relative; padding: 96px 24px 0; text-align: left; max-width: 1120px; margin: auto; }
.hero::before { content: ""; position: absolute; inset: 20% 10% auto; height: 60%; background: radial-gradient(closest-side, color-mix(in srgb, var(--brand) 18%, transparent), transparent); z-index: -1; filter: blur(8px); }
.hero h1 { font: 600 clamp(40px, 6vw, 72px)/1.04 "Geist", "Manrope", system-ui, sans-serif; letter-spacing: -.035em; max-width: 16ch; }
.hero p { color: var(--text-muted); font-size: 18px; max-width: 52ch; }
.shot { margin-top: 56px; background: var(--surface-raised); border: 1px solid var(--border); border-radius: 12px; box-shadow: var(--shadow-md); overflow: hidden; }
.btn { height: 40px; padding: 0 16px; border-radius: 8px; font-weight: 550; }
.btn--primary { background: var(--brand); color: #fff; box-shadow: var(--shadow-sm), inset 0 1px 0 rgb(255 255 255 / .15); }
.btn--secondary { background: var(--surface-raised); color: var(--text); border: 1px solid var(--border); }
.btn:focus-visible { outline: 2px solid var(--brand); outline-offset: 2px; }
```
