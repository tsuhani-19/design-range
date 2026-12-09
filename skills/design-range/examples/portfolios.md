# Example: Personal portfolio

Reference example. Runnable versions: `demos/portfolio-type.html` and `demos/portfolio-quiet.html` in the repository.

## Brief

"Portfolio for Mara Lindqvist, a product designer and front-end developer. Selected work (6 projects), about, contact."

(Fictional person used for illustration.)

## What an unguided default usually produces

"Hi, I'm Mara 👋" centred over a gradient blob, a grid of six rounded project cards with hover zoom, skill badges, a timeline of jobs in cards, and a contact form. It is indistinguishable from thousands of templates.

## Shared decisions

- Users: hiring managers and studio leads, skimming several portfolios quickly.
- Primary task: judge quality and fit in under a minute, open one or two case studies, find contact.
- Hierarchy: 1) who and what (one line), 2) selected work names with roles, 3) contact.
- Content shape: index of named projects (names matter) with visuals on demand.

## Direction A: Experimental typography

```markdown
**Design Brief**
- Direction: Experimental Typography — the portfolio is itself a design sample; the name and project titles are the image. (Rejected: Maximalist — would compete with the work.)
- Layout: typography-led hero; index list of projects with hover/focus axis change; preview image follows pointer on fine pointers only
- Type: Anybody (variable width 50–150) for display, Instrument Sans for text
- Tokens: surface #ecebe6, text #0b0b0b, muted #55544f, accent #ff4d00 (focus and one word)
- Background: plain · no radius · no shadows
- Motion: width axis transitions 400ms on hover/focus; none under reduced motion
- Responsive: display clamps to 56px min; index rows wrap metadata; previews disabled on touch
- Deliberate exceptions: none
```

```html
<ol class="index">
  <li><a href="/work/tidal">Tidal Ledger <span class="meta">2025 · Product design, front-end</span></a></li>
  <li><a href="/work/northwind">Northwind Atlas <span class="meta">2024 · Design system</span></a></li>
</ol>
```

```css
.index { list-style: none; padding: 0; margin: 0; counter-reset: p; }
.index a { display: grid; grid-template-columns: 3ch 1fr auto; align-items: baseline; gap: 16px; padding: 12px 0; border-top: 1px solid var(--text); color: var(--text); text-decoration: none; font: 400 clamp(32px, 7vw, 104px)/1 "Anybody", sans-serif; font-stretch: 70%; }
.index li { counter-increment: p; }
.index a::before { content: counter(p, decimal-leading-zero); font: 400 14px/1 "Instrument Sans", sans-serif; }
.index .meta { font: 400 14px/1.3 "Instrument Sans", sans-serif; color: var(--muted); }
@media (prefers-reduced-motion: no-preference) { .index a { transition: font-stretch .4s cubic-bezier(.2,.8,.2,1), font-weight .4s; } }
.index a:hover, .index a:focus-visible { font-stretch: 140%; font-weight: 700; outline: none; }
.index a:focus-visible { box-shadow: inset 0 -4px 0 var(--accent); }
@media (max-width: 640px) { .index a { grid-template-columns: 3ch 1fr; } .index .meta { grid-column: 2; } }
```

## Direction B: Japanese Minimalism

```markdown
**Design Brief**
- Direction: Japanese Minimalism — calm, precise, lets case-study images speak; signals care. (Rejected: Luxury Minimal — status signalling doesn't fit.)
- Layout: asymmetric single column offset right; vertical label on the left edge; gallery with irregular spacing
- Type: Shippori Mincho (headings), Zen Kaku Gothic New (text)
- Tokens: surface #f4f1ea, text #1f1d1a, muted #6a655c, rule #cfc8ba, accent #2d4a6b
- Background: washi solid · short 1px rules · no radius, no shadows
- Motion: 800ms fades; rules draw in once; none under reduced motion
- Responsive: vertical label becomes horizontal; gallery becomes single column with consistent spacing
- Deliberate exceptions: none
```

```css
.work { display: grid; grid-template-columns: 2fr 5fr 3fr; row-gap: 96px; }
.work figure { grid-column: 2; margin: 0; }
.work figure:nth-child(even) { grid-column: 2 / 4; justify-self: end; width: 80%; }
.work figcaption { margin-top: 12px; font: 400 13px/1.7 "Zen Kaku Gothic New", sans-serif; color: var(--muted); letter-spacing: .04em; }
.work img { width: 100%; height: auto; display: block; }
@media (max-width: 720px) { .work { grid-template-columns: 1fr; row-gap: 48px; } .work figure, .work figure:nth-child(even) { grid-column: 1; width: 100%; } }
```

## Takeaways

- Both use an index or gallery shaped by the content (named projects; images), not a card grid.
- No skill badges or invented testimonials; the work and a clear contact link carry the page.
