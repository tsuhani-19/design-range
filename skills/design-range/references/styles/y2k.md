# Y2K

> Turn-of-the-millennium optimism: chrome, bubbles, acid lime and electric blue, pixel details and translucent plastic, used as a deliberate costume over a modern, usable base.

## Design philosophy

Y2K draws on late-1990s and early-2000s consumer tech: translucent gadgets, music players, early web portals, sci-fi club flyers. It promises a bright, slightly naive future. On a modern product it signals youth culture, music, fashion and fun. The risk is nostalgia without function. The rule: the costume (chrome type, bubbles, pixel badges) sits on the brand moments; the working UI underneath is clean, readable and modern. Retro-futurism looks back at the space age; Y2K looks back at consumer electronics and club culture, so it is glossier, more plastic and more playful.

## Visual characteristics

- Chrome or liquid-metal headline treatments, used on one or two words.
- Rounded "bubble" shapes and pill buttons; blobby stickers; star sparkles.
- Pixel accents: small pixel font labels, cursor icons, progress bars made of blocks.
- Electric blue, acid lime, bubblegum pink and silver-lilac neutrals.
- Translucent panels that suggest coloured plastic (tinted, not frosted).

## Suitable products

Music and audio apps, fashion and streetwear, creator tools, youth-focused social products, event and club sites, games-adjacent brands, campaign microsites, playful personal sites.

## Color direction

```css
:root {
  --surface: #eef1f8;       /* silver-lilac */
  --surface-alt: #ffffff;
  --text: #14142b;          /* 16.0:1 on surface */
  --text-muted: #4a4f6a;    /* 7.1:1 on surface */
  --accent: #2f2fe0;        /* electric blue, 7.1:1 on surface; white on it 8.1:1 */
  --lime: #c9f24a;          /* fills; dark text on it 14.0:1 */
  --bubblegum: #ff7ac8;     /* fills and stickers only */
  --chrome-1: #f7f8fb; --chrome-2: #9aa3b8; --chrome-3: #4b5268;
}
```

Dark expression: deep indigo `#0c0b24` ground, lime and electric blue as light sources, chrome headlines brighter. This is the natural "club" mode.

## Typography

- Display: **Unbounded** (wide and rounded), **Syne** for a sharper edge, **Michroma** for short labels.
- Pixel accents: **Silkscreen** or **VT323** for badges, counters and small labels only.
- Body: **Instrument Sans**, **Manrope** or **Figtree** at 16–17px.
- Chrome text: a vertical multi-stop gradient clipped to text, with a dark outline or shadow so it holds contrast. Always have a solid-colour fallback.

## Layout

[Typography-led hero](../layout-patterns.md#5-typography-led-hero), [Bento layout](../layout-patterns.md#20-bento-layout), [Horizontal scrolling sections](../layout-patterns.md#6-horizontal-scrolling-sections), [Product showcase](../layout-patterns.md#16-product-showcase). Centre-weighted compositions with floating stickers work here; the product UI itself should still sit on a regular grid.

## Backgrounds

Silver or lilac base with a soft radial glow behind the hero, a sparse star or sparkle pattern, or a tinted translucent panel. Gradients are allowed and expected in this direction: they represent chrome and plastic. Keep them behind content, never under body text.

## Borders and shadows

Fully rounded pills and bubbles (radius 999px or 28px+). Inner highlights (`inset 0 1px 0 rgba(255,255,255,.8)`) suggest plastic. Shadows are coloured and soft for floating stickers; buttons use a crisp 2px outline in `--text`.

## Components

- Buttons: pill, electric blue fill, white text, glossy top highlight.
- Cards: white or tinted translucent panel, 24px radius, coloured top highlight.
- Badges: pixel font on lime, square or pill.
- Media player style controls for anything audio or progress related.
- Cursor and window motifs (title bars, close dots) only as decoration.

## Motion

Playful and springy: 200–320ms with a light overshoot. Sparkles twinkle, stickers float a few pixels. Marquees only for non-essential text and paused on hover. All looping motion stops under `prefers-reduced-motion`.

## Common mistakes

- Chrome text for whole paragraphs or small sizes, where it becomes unreadable.
- Glitter, sparkles and gradients on every component at once.
- Pixel fonts for body text.
- Low-contrast pastel text on pastel backgrounds.
- Faking "old browser" UI so convincingly that real controls look like decoration.

## Implementation guidance

Put chrome and pixel treatments in a handful of utility classes (`.chrome`, `.pixel`, `.sticker`) and use them on brand moments only. Provide `@supports not (background-clip: text)` fallbacks with solid colour. Keep a strict 4.5:1 check on the working UI; the costume is allowed to be loud because the content is not.

## CSS example

```css
.y2k-hero { display: grid; place-items: center; text-align: center; min-height: 72vh; padding: 64px 24px; background: radial-gradient(60% 50% at 50% 40%, #ffffff 0%, transparent 70%), var(--surface); }
.chrome { font: 800 clamp(48px, 9vw, 128px)/.9 "Unbounded", sans-serif; letter-spacing: -.02em; color: var(--text); }
@supports (background-clip: text) { .chrome { background: linear-gradient(180deg, var(--chrome-1) 0%, var(--chrome-2) 48%, var(--chrome-3) 52%, var(--chrome-1) 100%); background-clip: text; color: transparent; -webkit-text-stroke: 1.5px var(--text); } }
.pixel { font: 400 14px/1 "Silkscreen", monospace; text-transform: uppercase; background: var(--lime); color: var(--text); padding: 6px 10px; }
.pill { border: 2px solid var(--text); border-radius: 999px; padding: 14px 28px; background: var(--accent); color: #fff; font: 600 16px/1 "Instrument Sans", sans-serif; box-shadow: inset 0 2px 0 rgba(255,255,255,.45); }
.bubble-card { border-radius: 28px; background: rgba(255,255,255,.72); border: 1px solid rgba(20,20,43,.12); box-shadow: inset 0 1px 0 #fff, 0 18px 40px -24px rgba(47,47,224,.45); padding: 24px; }
.sparkle { width: 28px; aspect-ratio: 1; background: var(--bubblegum); clip-path: polygon(50% 0, 61% 39%, 100% 50%, 61% 61%, 50% 100%, 39% 61%, 0 50%, 39% 39%); animation: twinkle 2.4s ease-in-out infinite; }
@keyframes twinkle { 50% { scale: .7; opacity: .6; } }
@media (prefers-reduced-motion: reduce) { .sparkle { animation: none; } }
```
