# Background and composition techniques

Backgrounds set the material of a page. A solid colour is a complete, often superior, choice. Add texture, pattern or imagery only when it supports the direction and never at the cost of text contrast or performance.

## Contents

1. Decision rules
2. Techniques (15) with code
3. Performance, contrast and accessibility

## 1. Decision rules

- **Start solid.** Choose the surface colour first. Add anything else only if you can say what it contributes (material, orientation, brand, depth that clarifies layering).
- **Text sits on calm areas.** Pattern, image and noise go behind text only if contrast holds at the worst point. Otherwise put text on a solid panel.
- **One background idea per page,** varied by section if needed, not five different effects.
- **Match the direction.** Grid patterns suit Swiss/Industrial/Terminal; paper grain suits Editorial/Organic; geometric shapes suit Bauhaus/Art Deco; photography suits Luxury/Magazine/Architectural.
- **Gradients are a technique, not a default.** Valid uses: subtle light (a spotlight behind a product), material (chrome, sunset in Retro-futurism), data encoding, scrims for legibility.

## 2. Techniques

### 2.1 Solid surfaces

The strongest default. Vary by section with tonal steps (`--surface`, `--surface-alt`, an inverse section) to create rhythm.

```css
.section { background: var(--surface); }
.section--alt { background: var(--surface-alt); }
.section--inverse { background: var(--text); color: var(--surface); }
```

### 2.2 Noise / grain texture

Adds tactility to flat colour (Organic, Editorial, Luxury print feel). Keep opacity 3–8%.

```css
.grain { position: relative; isolation: isolate; }
.grain::before { content: ""; position: absolute; inset: 0; z-index: -1; pointer-events: none; opacity: .05;
  background: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='200' height='200'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.8' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E"); }
```

Performance: SVG turbulence is rasterised once per tile; on very large fixed overlays it can cost paint time on low-end devices. A 128px PNG tile is cheaper.

### 2.3 SVG patterns

Brand motifs (chevrons, fans, waves) as tiled SVG. Keep them light and below content.

```css
.pattern-chevron { background-color: var(--surface);
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='40' height='20'%3E%3Cpath d='M0 20 L20 0 L40 20' fill='none' stroke='%23c9a45c' stroke-opacity='.25'/%3E%3C/svg%3E"); }
```

### 2.4 Geometric backgrounds

Shapes as composition (Bauhaus, Neo-brutalist). Draw with CSS shapes or inline SVG positioned in a grid, not random absolute blobs.

```css
.geo { display: grid; grid-template-columns: repeat(4, 1fr); }
.geo__circle { aspect-ratio: 1; border-radius: 50%; background: var(--red); }
.geo__half { aspect-ratio: 2 / 1; border-radius: 999px 999px 0 0; background: var(--blue); align-self: end; }
```

### 2.5 Grid patterns

Technical and structural feel (Swiss, Industrial, docs heroes, canvases).

```css
.grid-bg { background-color: var(--surface);
  background-image: linear-gradient(var(--border) 1px, transparent 1px), linear-gradient(90deg, var(--border) 1px, transparent 1px);
  background-size: 32px 32px; background-position: -1px -1px; }
/* Fade toward content */
.grid-bg--fade { -webkit-mask-image: radial-gradient(ellipse at 50% 30%, #000 30%, transparent 75%); mask-image: radial-gradient(ellipse at 50% 30%, #000 30%, transparent 75%); }
```

### 2.6 Dots and lines

Quieter than grids; dots suit neo-brutalist, Scandinavian, product canvases; lines suit editorial and architectural.

```css
.dots { background: radial-gradient(var(--text-muted) 1px, transparent 1.2px) 0 0 / 20px 20px, var(--surface); }
.lines { background: repeating-linear-gradient(0deg, transparent 0 31px, var(--border) 31px 32px), var(--surface); }
```

### 2.7 Image-led backgrounds

Photography as the background (Luxury, Magazine, Architectural, hospitality). Requires real, specific imagery.

```html
<section class="cover">
  <picture><source srcset="hall-wide.avif" media="(min-width: 800px)"><img src="hall-tall.avif" alt="" width="1600" height="1000"></picture>
  <div class="cover__panel"><h1>…</h1></div>
</section>
```

```css
.cover { display: grid; } .cover > * { grid-area: 1 / 1; }
.cover img { width: 100%; height: 100%; object-fit: cover; }
.cover__panel { align-self: end; justify-self: start; margin: 24px; padding: 24px; background: var(--surface); max-width: 36ch; }
```

Decorative background images get `alt=""`; meaningful ones get descriptive alt text.

### 2.8 Split-colour sections

Two fields side by side or top/bottom create structure without effects.

```css
.split { background: linear-gradient(90deg, var(--surface) 0 50%, var(--accent) 50% 100%); }
@media (max-width: 800px) { .split { background: linear-gradient(180deg, var(--surface) 0 55%, var(--accent) 55% 100%); } }
```

(A hard-stop gradient is a two-colour fill, not a gradient effect.)

### 2.9 Layered shapes

Overlapping planes for depth (Organic, Maximalist, Layered composition). Keep shapes few, aligned, and behind content.

```css
.layers { display: grid; } .layers > * { grid-area: 1 / 1; }
.layers__back { background: var(--fill-sage); border-radius: 48% 52% 40% 60% / 55% 45% 55% 45%; translate: -6% 4%; }
.layers__mid { background: var(--fill-ochre); border-radius: 40% 60% 55% 45% / 45% 55% 45% 55%; translate: 8% -6%; }
```

### 2.10 Monochrome compositions

Tonal blocks of one hue create hierarchy and depth with no extra colour.

```css
.mono-stack { background: var(--mono-100); } .mono-stack > .panel { background: var(--mono-50); } .mono-stack > .panel--deep { background: var(--mono-800); color: var(--mono-50); }
```

### 2.11 Paper textures

Warm, printed feel for Editorial and Organic. Combine a warm off-white with faint fibre noise and optional deckled edges via SVG masks.

```css
.paper { background-color: #f6f1e7; background-image: url("paper-fibres-256.png"); background-size: 256px; }
```

Use a small seamless tile (≤ 30 KB). Do not scale a large photograph of paper.

### 2.12 Subtle borders as background structure

Hairline rules that frame regions can replace fills entirely (Swiss, Editorial, Architectural).

```css
.framed { border-block: 1px solid var(--rule); } .framed + .framed { border-top: 0; }
.columns-ruled { column-rule: 1px solid var(--rule); }
```

### 2.13 Architectural patterns

Plan- or section-drawing linework, long structural lines across sections.

```css
.structure { position: relative; }
.structure::before, .structure::after { content: ""; position: absolute; top: 0; bottom: 0; width: 1px; background: var(--line); opacity: .2; }
.structure::before { left: 38.2%; } .structure::after { left: 76.4%; }
```

### 2.14 CSS-generated visuals

Gradients, conic shapes and masks to draw illustrations without images: sun discs, rings, charts, checkerboards.

```css
.ring { width: 240px; aspect-ratio: 1; border-radius: 50%; background: conic-gradient(var(--accent) 0 72%, var(--surface-alt) 0); -webkit-mask: radial-gradient(farthest-side, transparent 72%, #000 73%); mask: radial-gradient(farthest-side, transparent 72%, #000 73%); }
.checker { background: repeating-conic-gradient(var(--text) 0 25%, var(--surface) 0 50%) 0 0 / 24px 24px; }
```

### 2.15 Canvas-based effects (where appropriate)

Particles, flow fields, generative art, WebGL shaders. Appropriate for a hero on creative, gaming, scientific or retro-futurist products, when it expresses the product. Requirements:

- Render only when visible (`IntersectionObserver`), pause on `visibilitychange`.
- Cap device pixel ratio (`Math.min(devicePixelRatio, 2)`) and frame rate if heavy.
- Static fallback image or CSS background for reduced motion, no-JS, and low-power devices.
- `aria-hidden="true"` on decorative canvases; never put essential information only in a canvas.

```js
const canvas = document.querySelector("canvas.hero-fx");
const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
if (canvas && !reduce) {
  const ctx = canvas.getContext("2d");
  let running = false, raf = 0;
  const io = new IntersectionObserver(([e]) => { running = e.isIntersecting; if (running) raf = requestAnimationFrame(draw); else cancelAnimationFrame(raf); });
  io.observe(canvas);
  function draw(t) { /* draw frame using t */ if (running) raf = requestAnimationFrame(draw); }
}
```

## 3. Performance, contrast and accessibility

| Concern | Guidance |
| --- | --- |
| Paint cost | `backdrop-filter`, large `filter: blur()`, big fixed overlays and many box-shadows are expensive on scroll. Use sparingly; avoid on scrolling containers. |
| Layout shift | Give media `width`/`height` or `aspect-ratio`. |
| Image weight | AVIF/WebP, responsive `srcset`, lazy-load below the fold, preload only the hero image. |
| Contrast | Measure text against the busiest area behind it. Use solid panels or scrims (`linear-gradient(rgb(0 0 0 / .55), rgb(0 0 0 / .55))`) when needed. |
| Motion | Animated backgrounds respect `prefers-reduced-motion`; provide a pause control for anything that moves for more than 5 seconds (WCAG 2.2.2). |
| Forced colours | In Windows High Contrast (`forced-colors: active`) backgrounds are removed; ensure borders/outlines still define controls. |
| Print | Backgrounds usually don't print; avoid encoding meaning in them. |
