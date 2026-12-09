# Retro-futurism

> Yesterday's vision of tomorrow: wide type, horizons, chrome and glow used as material, not garnish.

## Design philosophy

Retro-futurism draws on 1960s–80s space-age optimism, sci-fi interfaces, synthwave and early computer graphics. It is one of the few directions where gradients, glow and grids are the material itself. The discipline is coherence: a consistent world (one era, one palette, one set of motifs), legible text, and effects that serve the theme rather than leak everywhere.

## Visual characteristics

- Extended or wide display type; sometimes outlined or chromed.
- Horizon lines, perspective grids, sun discs, orbit rings.
- Gradient as material: sunset bands, chrome reflections, CRT phosphor.
- HUD panels with chamfered corners and scanlines.
- Night palette with magenta, cyan and amber, or a warm space-age palette (orange, cream, brown).

## Suitable products

Games and game studios, music and events, creative coding tools, space and science outreach, AI products with a playful brand, hackathons, launches that want spectacle.

## Color direction

Two variants; pick one.

```css
/* Synth night */
:root {
  --surface: #0d0b1e;
  --surface-alt: #17123a;
  --text: #f4ecff;           /* 16.9:1 */
  --text-muted: #b9a9e6;     /* 9.1:1 */
  --neon-1: #ff4fd8;         /* magenta */
  --neon-2: #33e1ff;         /* cyan */
  --sun: linear-gradient(180deg, #ffd166 0%, #ff6b6b 55%, #c2185b 100%);
}
/* Space-age day (alternative) */
/* --surface: #f3e7d3; --text: #2a1d12; --accent: #e2611f; --accent-2: #2f6f73; */
```

Glow must never reduce text contrast; keep body text solid, apply glow to large display only.

## Typography

- Display: **Michroma**, **Syncopate**, **Orbitron** (sparingly, headlines only), **Audiowide**, **Unbounded**.
- Text: **Space Grotesk**, **Chakra Petch**; mono: **Space Mono**, **VT323** for pixel moments only.
- Display all caps with `letter-spacing: .08–.2em`. Body never in the display face.

## Layout

[Layered visual composition](../layout-patterns.md#23-layered-visual-composition), [Full-bleed image composition](../layout-patterns.md#4-full-bleed-image-composition) with a CSS horizon scene, [Horizontal scrolling sections](../layout-patterns.md#6-horizontal-scrolling-sections), [Interactive product walkthrough](../layout-patterns.md#25-interactive-product-walkthrough).

## Backgrounds

CSS perspective grids, sun discs with banded masks, star fields (small SVG or canvas), scanline overlays at 3–6% opacity. Canvas/WebGL is acceptable for the hero only, with a static fallback.

## Borders and shadows

Chamfered corners via `clip-path`; 1px neon borders with a matching low-blur glow (`0 0 12px`) on interactive elements only. No generic soft drop shadows.

## Components

- Buttons: chamfered, outlined neon, glow on hover/focus.
- Panels: HUD frame with corner ticks and a label tab.
- Navigation: horizontal, wide caps, active item underlined with a glowing bar.
- Data: segmented displays or mono readouts.

## Motion

Slow drift of grids (scroll or time-based), subtle flicker on load once, scanline shimmer. Pause or remove under reduced motion; never flash more than 3 times per second.

## Common mistakes

- Glow on body text, making it blurry.
- Applying the look to a serious B2B product as generic "AI vibes".
- Heavy WebGL backgrounds that drain batteries on every page.
- Mixing eras (pixel art, chrome, vaporwave statues) without a concept.

## Implementation guidance

Build the horizon scene with layered gradients and `transform: perspective() rotateX()`; it costs less than canvas. Gate animation behind `prefers-reduced-motion: no-preference` and pause off-screen with `IntersectionObserver`.

## CSS example

```css
.horizon { position: relative; min-height: 80svh; overflow: hidden; background: var(--surface); color: var(--text); isolation: isolate; }
.horizon__sun { position: absolute; left: 50%; bottom: 38%; width: min(52vw, 520px); aspect-ratio: 1; translate: -50% 0; border-radius: 50%; background: var(--sun); -webkit-mask: repeating-linear-gradient(180deg, #000 0 14px, transparent 14px 18px); mask: repeating-linear-gradient(180deg, #000 0 14px, transparent 14px 18px); z-index: -1; }
.horizon__grid { position: absolute; inset: auto -50% 0; height: 45%; background-image: linear-gradient(var(--neon-1) 1px, transparent 1px), linear-gradient(90deg, var(--neon-1) 1px, transparent 1px); background-size: 48px 48px; transform: perspective(300px) rotateX(60deg); transform-origin: top; opacity: .55; z-index: -1; }
@media (prefers-reduced-motion: no-preference) { .horizon__grid { animation: roll 4s linear infinite; } }
@keyframes roll { to { background-position: 0 48px, 0 0; } }
.horizon h1 { font: 400 clamp(32px, 6vw, 88px)/1 "Michroma", sans-serif; letter-spacing: .08em; text-transform: uppercase; text-shadow: 0 0 18px rgb(255 79 216 / .55); }
.hud-btn { color: var(--neon-2); background: transparent; border: 1px solid var(--neon-2); padding: 14px 24px; font: 600 13px/1 "Space Grotesk", sans-serif; letter-spacing: .14em; text-transform: uppercase; clip-path: polygon(12px 0, 100% 0, 100% calc(100% - 12px), calc(100% - 12px) 100%, 0 100%, 0 12px); }
.hud-btn:hover, .hud-btn:focus-visible { box-shadow: 0 0 14px rgb(51 225 255 / .6) inset; outline: none; background: rgb(51 225 255 / .08); }
```
