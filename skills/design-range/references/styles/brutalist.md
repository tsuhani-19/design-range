# Brutalist

> Raw structure on display. Defaults used on purpose, nothing hidden, nothing polished for its own sake.

## Design philosophy

Web brutalism borrows its name from béton brut, raw concrete. It rejects the smoothed-over sameness of template sites and lets the medium show: HTML document flow, default-looking type, visible borders, blue underlined links, honest system fonts. Done well it is fast, readable and memorable; done badly it is merely broken. The discipline is that every rough edge is chosen.

## Visual characteristics

- System or monospace fonts, often at default-ish sizes, with occasional huge type.
- Visible structure: borders around regions, tables used as layout grids for data, raw lists.
- High contrast; colours are flat and sometimes "wrong" on purpose (pure #0000ff links, yellow highlights).
- Little or no imagery; when used, unprocessed and full-size.
- Text-heavy, document-like pages with explicit labels ("INDEX", "ABOUT", "[x] close").

## Suitable products

Indie developer tools, personal sites, art and culture projects, zines, experimental product launches, manifesto pages, internal tools that value speed. Wrong for consumer finance, healthcare or anything where users need reassurance.

## Color direction

Default-adjacent: white or light grey page, black text, pure blue links, one loud highlight.

```css
:root {
  --surface: #ffffff;
  --surface-alt: #ececec;
  --text: #000000;
  --link: #0000ee;          /* the browser default, intentionally */
  --link-visited: #551a8b;
  --highlight: #ffff00;     /* use behind black text only */
  --border: #000000;
}
```

Dark expression: black page, `#e6e6e6` text, `#7fb2ff` links (pure blue fails on black).

## Typography

- System stacks: `ui-monospace, "SFMono-Regular", Menlo, Consolas, monospace` or `"Times New Roman", Times, serif` or `Arial, sans-serif`.
- Free display contrast: **Archivo Black** or **Space Mono** at large sizes.
- Scale: few sizes, big jumps (16px body, 64–200px headline). Line-height 1.3–1.5 for body.
- Uppercase labels with no tracking; default letter spacing elsewhere.

## Layout

[Minimalist single-column](../layout-patterns.md#22-minimalist-single-column-layout), [Data-dense table layout](../layout-patterns.md#8-data-dense-table-layout), [Index / list layout](../layout-patterns.md#28-index-list-layout). Document flow, left aligned. Grids are visible tables or bordered boxes, never subtle.

## Backgrounds

Solid. A single raw image or a repeated tiled GIF/PNG pattern can be on-brand, but never under body text.

## Borders and shadows

1–3px solid black borders around regions and inputs. `border-radius: 0`. No shadows, or a crude hard shadow if it is a deliberate gesture.

## Components

- Buttons: native-looking or bordered rectangles with plain labels like `[ Download ]`.
- Links: underlined, default blue, visited purple.
- Navigation: a plain list of links, possibly in a bordered box at the top.
- Forms: visible borders, labels above, monospace input text.
- Tables: borders on every cell, header row in bold.

## Motion

None, or abrupt state swaps. Hover may invert colours instantly. No easing curves.

## Common mistakes

- Unreadable contrast or tiny type in the name of rawness; brutalism is still accessible.
- Broken layouts on mobile mistaken for style.
- Mixing in soft shadows, gradients or rounded corners, which reads as unfinished, not brutalist.
- Using it for a product whose users need trust and guidance.

## Implementation guidance

Start from semantic HTML with almost no CSS and add only what is intentional. Keep pages light (this style should be the fastest on the web). Make focus outlines thick and obvious; they fit the aesthetic.

## CSS example

```css
body { margin: 0; padding: 16px; background: var(--surface); color: var(--text); font: 16px/1.45 ui-monospace, Menlo, Consolas, monospace; }
h1 { font: 400 clamp(48px, 12vw, 180px)/.9 "Times New Roman", Times, serif; margin: 0 0 16px; text-transform: uppercase; }
a { color: var(--link); text-decoration: underline; }
a:visited { color: var(--link-visited); }
a:hover { background: var(--text); color: var(--surface); }
.box { border: 2px solid var(--border); padding: 12px; margin-bottom: -2px; }
.box__label { display: inline-block; background: var(--text); color: var(--surface); padding: 0 6px; font-weight: 700; }
mark { background: var(--highlight); color: #000; }
:focus-visible { outline: 3px solid var(--text); outline-offset: 2px; }
table { border-collapse: collapse; width: 100%; }
td, th { border: 1px solid var(--border); padding: 4px 8px; text-align: left; }
```
