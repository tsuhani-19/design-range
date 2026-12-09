# Example: SaaS landing page

Reference example, not a production template. It shows how the decision engine changes the result for one brief, with three directions that differ structurally. Runnable versions are in the repository's `demos/saas-*` files.

## Brief

"Build a landing page for Relay, a hosted CI service for monorepos. It caches builds across branches so pipelines run in minutes. Audience: platform and staff engineers."

## What an unguided default usually produces

- Centred hero on a violet-to-blue gradient, headline with a gradient-text word, "Get started" + "Learn more".
- Floating dashboard screenshot with glow.
- Three rounded feature cards with icons in tinted circles.
- Logos row, testimonial cards, pricing with three identical cards.
- Inter throughout, soft shadows on everything.

None of these choices respond to the product (speed of builds, a technical audience that wants evidence).

## Shared decisions (steps 1–4)

- Product: CI for monorepos; value is speed via remote caching.
- Users: experienced engineers evaluating tooling; skeptical of marketing claims.
- Primary task: understand how it makes builds faster, then start a trial.
- Hierarchy: 1) claim + proof (a build timeline or benchmark), 2) how caching works, 3) setup effort, 4) pricing.
- Content shape: comparative (before/after timings) and sequential (pipeline steps).

## Direction A: Swiss editorial

```markdown
**Design Brief**
- Direction: Swiss International — engineers trust clarity; grid and numbers carry credibility. (Rejected: Neo-modern — too close to every CI vendor.)
- Layout: typography-led hero on 12 cols; numbered sections divided by rules; comparison table as proof
- Type: Schibsted Grotesk 700/400, JetBrains Mono for config · scale 14/16/24/40/72/128
- Tokens: surface #fff, text #111, muted #5c5c5c, rule #111, accent #e2231a (links, key figures)
- Background: solid; faint grid only behind hero numbers · radius 0 · no shadows
- Motion: underline wipes only · reduced-motion: none needed beyond transitions
- Responsive: columns collapse to 1; table scrolls with sticky first column
- Deliberate exceptions: none
```

```html
<section class="hero">
  <p class="hero__index">01 — Relay CI</p>
  <h1 class="hero__title">Monorepo builds in <span class="figure">4m 12s</span>, not 38 minutes.</h1>
  <p class="hero__dek">Relay caches every task across branches and machines. Your pipeline only runs what changed.</p>
  <a class="hero__cta" href="/signup">Start a 14-day trial →</a>
</section>
```

```css
.hero { display: grid; grid-template-columns: repeat(12, 1fr); column-gap: 24px; padding: 64px clamp(16px, 4vw, 64px); border-bottom: 1px solid var(--rule); }
.hero__index { grid-column: 1 / 4; font: 500 14px/1 var(--font-sans); text-transform: uppercase; letter-spacing: .06em; }
.hero__title { grid-column: 1 / 11; font: 700 clamp(44px, 8vw, 120px)/.95 var(--font-sans); letter-spacing: -.04em; margin: 48px 0 32px; }
.hero__title .figure { color: var(--accent); font-variant-numeric: tabular-nums; }
.hero__dek { grid-column: 1 / 7; font-size: 20px; line-height: 1.45; color: var(--text-muted); }
.hero__cta { grid-column: 9 / -1; align-self: end; justify-self: start; font-weight: 600; color: var(--text); text-underline-offset: 4px; }
```

## Direction B: Industrial technical

```markdown
**Design Brief**
- Direction: Industrial — the product is infrastructure; show the machine working. (Rejected: Terminal — too narrow for buyers who are not hands-on.)
- Layout: command-center hero with a live-looking pipeline panel; labelled panels for features; benchmark table
- Type: Barlow Condensed (labels), IBM Plex Sans (text), IBM Plex Mono (values)
- Tokens: surface #16181b, panel #1e2125, line #343a41, text #e3e6ea, muted #9aa3ad, signal #ff7a1a, ok #4cc38a
- Background: graphite with 8px grid in the hero only · radius 2px · no shadows; 1px panel gaps
- Motion: pipeline bars fill once on load (400ms), cache hits flash; reduced-motion shows final state
- Responsive: panels stack, pipeline becomes vertical list of steps
- Deliberate exceptions: dark surface — justified because the hero depicts a running system and the audience works in dark tools
```

```html
<section class="pipeline panel" aria-label="Example pipeline run">
  <header class="panel__head"><span>PIPELINE · main · #4821</span><span class="status status--ok">Passed</span></header>
  <ol class="steps">
    <li><span class="step__name">install</span><span class="step__bar" style="--w: 6%"></span><span class="step__time">0:14 <em>cached</em></span></li>
    <li><span class="step__name">build:web</span><span class="step__bar" style="--w: 22%"></span><span class="step__time">0:52 <em>cached</em></span></li>
    <li><span class="step__name">test:api</span><span class="step__bar" style="--w: 64%"></span><span class="step__time">2:31</span></li>
  </ol>
</section>
```

```css
.steps { list-style: none; margin: 0; padding: 12px; display: grid; gap: 8px; font: 500 13px/1 var(--font-mono); }
.steps li { display: grid; grid-template-columns: 120px 1fr 110px; align-items: center; gap: 12px; }
.step__bar { height: 8px; background: var(--line); position: relative; }
.step__bar::after { content: ""; position: absolute; inset: 0 auto 0 0; width: var(--w); background: var(--signal); }
@media (prefers-reduced-motion: no-preference) { .step__bar::after { animation: fill .5s cubic-bezier(.2,.8,.2,1) both; } }
@keyframes fill { from { width: 0; } }
.step__time em { color: var(--ok); font-style: normal; margin-left: 6px; }
```

## Direction C: Brutalist experimental

```markdown
**Design Brief**
- Direction: Brutalist — for a contrarian brand voice that wants to look like it was built by engineers, not marketers. (Rejected: Neo-brutalist — too playful for the claim.)
- Layout: document flow; giant headline; the benchmark table *is* the hero; plain link list navigation in a bordered box
- Type: Times New Roman (display, system), ui-monospace (everything else)
- Tokens: surface #fff, text #000, link #0000ee, highlight #ffff00, border #000
- Background: solid white · borders 2px black · radius 0 · no shadows
- Motion: none; hover inverts links
- Responsive: single column by nature; table scrolls horizontally
- Deliberate exceptions: default blue links — intentional, part of the direction
```

```html
<h1>Your CI is slow.<br>Ours isn't.</h1>
<table class="bench">
  <caption>Median pipeline time, 1,200-package monorepo (illustrative numbers — replace with your measured data)</caption>
  <thead><tr><th>Setup</th><th class="num">Cold</th><th class="num">Warm</th></tr></thead>
  <tbody><tr><td>Typical hosted CI</td><td class="num">38:20</td><td class="num">31:05</td></tr>
         <tr><td><mark>Relay</mark></td><td class="num">12:40</td><td class="num">4:12</td></tr></tbody>
</table>
<p><a href="/signup">[ start trial ]</a> <a href="/docs">[ read the docs ]</a></p>
```

## Why these are genuinely different

| Axis | A | B | C |
| --- | --- | --- | --- |
| Layout | Typography-led, grid | Command-center panels | Document flow |
| Type | Grotesque + mono | Condensed + sans + mono | System serif + mono |
| Colour | White, ink, red | Graphite, orange signal | White, black, default blue, yellow |
| Background | Solid + hero grid | Graphite + grid | Solid |
| Components | Square, rules | Labelled panels, LEDs | Bordered boxes, bracket links |
| Navigation | Text row on grid | Top bar, environment look | Bordered link list |
| Hierarchy lead | Headline with figure | Pipeline visual | Benchmark table |

Note on content: the numbers above are placeholders for a fictional product. For a real product, use measured data or label figures as illustrative.
