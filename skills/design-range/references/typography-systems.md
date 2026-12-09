# Typography systems

Typography does most of the work in most interfaces. Choose families for the direction, set a scale on purpose, and control line height, tracking and measure. All fonts named here are available free for web use from Google Fonts and/or Fontsource unless marked otherwise.

## Contents

1. Choosing fonts: rules
2. Classifications and when to use them
3. Pairings by use case
4. Type scale
5. Line height, letter spacing, measure
6. Heading hierarchy
7. Responsive and fluid type
8. Variable fonts
9. Loading fonts well
10. Framework snippets

## 1. Choosing fonts: rules

1. **Use what the project already loads** unless the user asked for a new direction. Consistency beats novelty inside an existing product.
2. **Do not default to Inter or Poppins.** They are good fonts and the most common AI defaults. Use them when the project already does, or when neutrality is the explicit point and hierarchy comes from scale and weight.
3. **One family can be enough.** Many strong systems use a single family with a wide weight range. Two is typical. Three only with clear roles (display, text, mono).
4. **Pair by contrast, not similarity.** Pair a serif with a sans, a condensed with a regular width, a geometric with a humanist. Two similar sans-serifs look like a mistake.
5. **Check language coverage** (Latin Extended, Cyrillic, Greek, CJK) for the product's users.
6. **Respect licensing.** Commercial fonts (e.g. Söhne, GT America, Berkeley Mono, Neue Haas) only if the project already licenses them. Never link to unlicensed copies.

## 2. Classifications and when to use them

| Classification | Character | Good for | Free examples |
| --- | --- | --- | --- |
| Grotesque / neo-grotesque | Neutral, objective, slightly irregular | Swiss, Industrial, product UI, data | Schibsted Grotesk, Hanken Grotesk, Archivo, Instrument Sans, Public Sans, Work Sans |
| Geometric sans | Circles and straight lines, modern, friendly or formal | Bauhaus, Art Deco UI text, neo-modern, brands | Jost, Outfit, League Spartan, Manrope, Plus Jakarta Sans, Red Hat Display |
| Humanist sans | Calligraphic roots, warm, very readable | Institutional, Scandinavian, healthcare, long UI text | Source Sans 3, Nunito Sans, Figtree, Karla, Albert Sans, Noto Sans, IBM Plex Sans |
| Condensed sans | Space-efficient, urgent, technical | Industrial labels, data, sports, posters | Barlow Condensed, Saira Condensed, Oswald, IBM Plex Sans Condensed, Big Shoulders Display |
| Monospace | Grid-aligned, technical | Terminal, code, data values | JetBrains Mono, IBM Plex Mono, Fira Code, Geist Mono, DM Mono, Space Mono, Commit Mono |
| Editorial / text serif | Readable at length, literary | Editorial, reading apps, institutional authority | Newsreader, Source Serif 4, Literata, Merriweather, Lora, Fraunces (text settings) |
| Display serif | High contrast, expressive at large sizes | Luxury, magazine, Art Deco | Bodoni Moda, Playfair Display, Instrument Serif, DM Serif Display, Gloock, Cormorant Garamond |
| Display / experimental | Personality at large sizes only | Experimental, Maximalist, Retro-futurism | Anybody, Unbounded, Syne, Bricolage Grotesque, Michroma, Limelight |
| Mincho / CJK | East Asian serif and gothic | Japanese Minimalism, CJK products | Shippori Mincho, Zen Old Mincho, Noto Serif JP, Zen Kaku Gothic New, Noto Sans JP |

## 3. Pairings by use case

| Use case | Display / headings | Text | Mono / extra | Why it works |
| --- | --- | --- | --- | --- |
| Developer tool site | Schibsted Grotesk 700 | Schibsted Grotesk 400 | JetBrains Mono | Single grotesque with a mono partner; technical, not cold |
| Developer tool, terminal brand | JetBrains Mono 700 | IBM Plex Sans | JetBrains Mono | Mono identity, sans for paragraphs keeps prose readable |
| Product SaaS (deliberate neo-modern) | Geist 600 | Geist 400 | Geist Mono | Coherent superfamily, crisp at UI sizes |
| Analytics / BI | Hanken Grotesk 600 | Hanken Grotesk 400 | IBM Plex Mono (numbers) | Neutral grotesque, mono figures align |
| Ops / industrial console | Barlow Condensed 600 (labels) | IBM Plex Sans | IBM Plex Mono | Condensed labels save space; Plex family coherence |
| Editorial / publication | Newsreader 600 | Newsreader 400 | Public Sans (UI) | Text serif with optical sizes; sans for interface chrome |
| AI writing product | Fraunces 500 (low SOFT) | Source Serif 4 | Instrument Sans (UI) | Warm literary voice without being precious |
| Magazine / culture | Instrument Serif 400 (+italic) | Instrument Sans | — | Designed as a pair; dramatic display, clean text |
| Luxury | Bodoni Moda 500 | Jost 300–400 | — | High-contrast didone vs. geometric light sans |
| Institutional / government | Source Sans 3 700 | Source Sans 3 400 | Source Serif 4 (long reading) | Highly legible, broad language support |
| Banking (premium) | Source Serif 4 600 | Public Sans | — | Serif authority, humanist clarity |
| Consumer fintech (friendly) | Plus Jakarta Sans 700 | Plus Jakarta Sans 400 | DM Mono (amounts, optional) | Rounded geometric warmth |
| Scandinavian app | Albert Sans 600 | Nunito Sans | — | Soft but precise |
| Organic / food | Fraunces 600 (SOFT 100) | Figtree | — | Soft wonky serif with a friendly sans |
| Bauhaus / education | Jost 800 | Jost 400 | — | Futura-like geometry throughout |
| Art Deco | Limelight or Marcellus | Josefin Sans | — | Period display with geometric companion |
| Retro-futurism | Michroma or Unbounded | Space Grotesk | Space Mono | Extended display, technical text |
| Designer portfolio | Anybody (variable) | Instrument Sans | — | Width axis gives a signature without extra fonts |
| Engineer portfolio | Instrument Serif | Instrument Sans | JetBrains Mono | Unexpected serif voice, technical details in mono |
| Japanese minimal | Shippori Mincho | Zen Kaku Gothic New | — | Mincho elegance, gothic clarity |
| Architecture firm | Hanken Grotesk 300 | Hanken Grotesk 400 | — | Light, wide-tracked structure |

## 4. Type scale

Pick a ratio that fits the density of the product:

| Ratio | Name | Use |
| --- | --- | --- |
| 1.125 | Major second | Dense apps, dashboards |
| 1.2 | Minor third | General apps, docs |
| 1.25 | Major third | Marketing + app hybrids, editorial |
| 1.333 | Perfect fourth | Marketing, expressive |
| 1.5–1.618 | Perfect fifth / golden | Posters, Swiss, typographic heroes |

Hand-tuned scales are fine; the point is a small, consistent set. Example tokens (base 16px, ratio 1.25):

```css
:root {
  --text-xs: 0.8rem;    /* 12.8 */
  --text-sm: 0.875rem;  /* 14 */
  --text-base: 1rem;    /* 16 */
  --text-lg: 1.25rem;   /* 20 */
  --text-xl: 1.563rem;  /* 25 */
  --text-2xl: 1.953rem; /* 31 */
  --text-3xl: 2.441rem; /* 39 */
  --text-4xl: 3.052rem; /* 49 */
  --text-display: clamp(3rem, 2rem + 5vw, 7rem);
}
```

## 5. Line height, letter spacing, measure

- **Line height decreases as size increases.** Body 1.5–1.65; UI labels 1.2–1.4; headings 1.05–1.2; display 0.85–1.0.
- **Tracking:** body 0; large headings negative (`-0.01em` to `-0.04em`); small uppercase labels positive (`0.04em` to `0.12em`); never track lowercase body text loosely.
- **Measure:** 45–75 characters for body (`max-width: 66ch` is a good default). Narrow columns (captions, sidebars) 30–45ch.
- **Paragraph spacing:** 0.75–1em between paragraphs; headings get more space above than below (proximity binds them to their content).
- **Numbers:** `font-variant-numeric: tabular-nums` in tables and changing values; `oldstyle-nums` in serif prose if the font supports it.
- **Wrapping:** `text-wrap: balance` for headings, `text-wrap: pretty` for paragraphs (progressive enhancement).

## 6. Heading hierarchy

- One `h1` per page; levels in order (no `h2` → `h4` skip). Visual size can differ from level; use classes, not wrong levels.
- Create distinction through at least two of: size, weight, case, family, colour, spacing. Size alone with small steps creates mush.
- Eyebrows/kickers are optional; do not put an uppercase label above every heading (a common AI tic).
- Keep headings short; a headline over two lines at desktop size usually wants editing.

## 7. Responsive and fluid type

- Use `clamp(min, preferred, max)` with a `rem` + `vw` preferred value so text respects user zoom: `clamp(2rem, 1.2rem + 3.5vw, 4.5rem)`.
- Never set body text in `vw` only (breaks zoom). Body usually steps 16 → 17/18px on large screens, not more.
- Reduce display sizes more aggressively than body on small screens; check long words at 320px wide.
- Container queries (`cqi` units) for components that appear in different column widths.

## 8. Variable fonts

- One file can replace several weights; load the axis range you use (Google Fonts: `family=Fraunces:opsz,wght@9..144,300..800`).
- Use standard properties where possible (`font-weight: 650`, `font-stretch: 85%`, `font-optical-sizing: auto`); use `font-variation-settings` for custom axes (`"SOFT" 50, "WONK" 1`).
- Animating axes is cheap compared with layout animations but still triggers text re-layout; keep it to hover/focus on short text and respect reduced motion.

## 9. Loading fonts well

- Prefer self-hosting via the framework (`next/font`, `@fontsource/<family>`, Nuxt Fonts) or Google Fonts with `preconnect`.
- `font-display: swap` for text; `optional` for decorative display if layout shift matters.
- Subset (`&text=` for a logo, `unicode-range` for languages). Limit to 2–4 files on first load.
- Provide metric-compatible fallbacks; `size-adjust`/`ascent-override` on a fallback `@font-face` reduces layout shift.

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,400..700&family=Public+Sans:wght@400;600&display=swap" rel="stylesheet">
```

## 10. Framework snippets

Next.js (App Router):

```tsx
import { Newsreader, Public_Sans } from "next/font/google";
const serif = Newsreader({ subsets: ["latin"], variable: "--font-serif", display: "swap" });
const sans = Public_Sans({ subsets: ["latin"], variable: "--font-sans", display: "swap" });
export default function RootLayout({ children }: { children: React.ReactNode }) {
  return <html lang="en" className={`${serif.variable} ${sans.variable}`}><body>{children}</body></html>;
}
```

Tailwind (v3 config; in v4 use `@theme { --font-serif: …; }` in CSS):

```js
// tailwind.config.js
module.exports = { theme: { extend: { fontFamily: {
  serif: ["var(--font-serif)", "Georgia", "serif"],
  sans: ["var(--font-sans)", "system-ui", "sans-serif"],
} } } };
```

Vite / Vue / Svelte with Fontsource:

```js
// main.ts
import "@fontsource-variable/hanken-grotesk";
import "@fontsource/jetbrains-mono/400.css";
```
