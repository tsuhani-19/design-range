---
name: design-range
description: Design intelligence for any user-interface work. ALWAYS use this skill. Use when you are about to write HTML, CSS, JSX, Vue, Svelte or Tailwind for anything a person will look at (web pages, landing pages, pricing pages, dashboards, app screens, forms, components, emails or design systems). Use it even when the request never says 'design' or 'style' (for example 'build a landing page for X', 'make a single HTML file', 'add a settings screen'). Also use it to restyle, polish or critique an existing UI, choose a visual style, layout, typography, palette or motion, or compare design directions. It produces a short Design Brief and a deliberate, non-default look before any code is written. Works inside React, Next.js, Vue, Svelte, plain HTML/CSS and Tailwind projects without replacing the stack.
license: MIT
compatibility: Core skill is Markdown only. Optional helper scripts need Python 3 (scanner, contrast, tokens), Node 22+ and a Chromium-based browser (rendered audit, screenshots).
metadata:
  version: "1.3.0"
  homepage: "https://github.com/tsuhani-19/design-range"
---

# DesignRange

DesignRange gives you a wider design vocabulary and a habit of choosing from it on purpose. The sameness in generated interfaces comes from skipping the decision, not from any one technique, so nothing is banned: gradients, glass and rounded cards are fine when they are chosen and the choice has a reason. It asks you to decide what the product needs, pick a coherent direction, build it with tokens, and check the result honestly.

## Ground rules

1. **The brief wins.** If the user names a style, brand, reference site, design system or component library, follow it. Use this library only to fill what the user left open.
2. **Fit the project.** Keep the existing framework, styling approach, component library, naming and file layout. Never add Tailwind, shadcn/ui or any dependency just to apply a style. See [framework-adaptation.md](references/framework-adaptation.md).
3. **No questionnaires.** Infer from the request and the codebase. Ask at most one question, and only when a wrong guess would waste substantial work (for example: "public marketing site or internal tool?"). Otherwise state your assumption and proceed.
4. **Reasons, not reflexes.** Gradients, glass, rounded cards, shadows and glow are allowed when the direction calls for them. The problem is using them out of habit, not using them. Name the reason. See [Anti-repetition check](#anti-repetition-check).
5. **Accessibility is the floor.** Every direction must meet [accessibility.md](references/accessibility.md): 4.5:1 body contrast, visible focus, keyboard reach, reduced motion, 44px touch targets on touch layouts.
6. **Say what you verified.** Never claim a visual review you did not perform. A clean scanner run is not a visual review: layout bugs (collapsed grids, overflow, invalid CSS that the browser silently drops) only show up when the page is rendered.

## Pick a mode

| Mode | Trigger | What you do |
| --- | --- | --- |
| **Build** (default) | "build / make / design / create a page, screen, app, component" | Run the decision engine, write a short Design Brief, implement, then critique. |
| **Explore** | "show me options", "a few directions", "explore", "moodboard", "which style" | Propose three meaningfully different directions and let the user choose before major implementation. Load [exploration-mode.md](references/exploration-mode.md). |
| **Critique** | "review / critique / audit / what's wrong with this UI" | Inspect (rendered if possible) and report with fixes. Load [design-critique.md](references/design-critique.md). Implement fixes only if asked or clearly expected. |
| **Extend** | A new page or screen in a project that already has a `DESIGN.md` | Reuse its direction and tokens. Write a short page delta (task, hierarchy, layout, new components), build, then update `DESIGN.md`. Load [design-memory.md](references/design-memory.md). |
| **Refine** | "make it bolder / calmer / more premium / fix the spacing / better typography" | Skip the full brief. Identify the current direction, load only the relevant reference, change that dimension, keep everything else. |
| **Quick** | Small component, single fix, or the user says "just do it" | Collapse the brief to two lines (direction + key tokens) and build. Still match existing tokens. |

If the skill was invoked with an argument such as `explore`, `critique` or `refine`, use that mode.

## Step 0: Read the project first

Before deciding anything, spend a minute looking:

- Framework and styling: `package.json`, config files (`tailwind.config.*`, `postcss.config.*`, `vite.config.*`, `next.config.*`, `svelte.config.*`, `nuxt.config.*`), global CSS.
- Existing tokens: CSS custom properties, Tailwind theme, theme objects, `DESIGN.md` or design-system docs.
- Fonts already loaded (`<link>` tags, `next/font`, `@font-face`, `@fontsource/*`).
- Component library in use (MUI, Chakra, Mantine, Radix, shadcn/ui, Vuetify, Skeleton, Bits UI, etc.).
- If a `DESIGN.md` or prior Design Brief exists, it is the direction. Read it first, do not re-pick a style, and extend it with a page-level brief (Extend mode). See [design-memory.md](references/design-memory.md).

If the project already has a strong visual system, you are in Refine mode within that system, even for new pages.

## The decision engine

Work through these twelve steps quickly. Most take one sentence. Write the result as a Design Brief (template below) before writing UI code.

1. **Product.** What is it, in one line? What category (see the matrix in [visual-styles.md](references/visual-styles.md))?
2. **Users.** Who uses it, how often, in what state of mind? (Scanning on call at 3am is different from browsing a portfolio on a Sunday.)
3. **Primary task.** The one thing a user must accomplish on this screen. Everything else is secondary.
4. **Information hierarchy.** Rank the content: one dominant element, two or three secondary, the rest supporting. Note the content shape: narrative, comparative, sequential, dense-tabular, gallery, conversational.
5. **Visual direction.** Choose one style from [visual-styles.md](references/visual-styles.md), then read that style's file in `references/styles/`. Record why it fits and which alternative you rejected.
6. **Layout system.** Choose one or two patterns from [layout-patterns.md](references/layout-patterns.md) that match the content shape from step 4. Cards, bento and three-column grids are options, not defaults.
7. **Typography.** Choose families and a scale from [typography-systems.md](references/typography-systems.md). Prefer fonts already in the project; otherwise choose a pairing that suits the direction and can actually be loaded. Do not default to Inter or Poppins.
8. **Colour and tokens.** Build a semantic token set from [color-theory.md](references/color-theory.md): surfaces, text, border, accent, states. Components reference tokens, never raw hex.
9. **Background.** Choose from [background-techniques.md](references/background-techniques.md). A solid surface is a valid choice and often the best one.
10. **Interaction and motion.** Decide hover, focus, loading and feedback behaviour from [motion-design.md](references/motion-design.md). One purposeful motion idea beats many decorative ones. Always include `prefers-reduced-motion`.
11. **Responsive behaviour.** Decide how the layout reflows at narrow widths using [responsive-design.md](references/responsive-design.md). Name what collapses, what stacks, what hides.
12. **Implement.** Build with [component-design.md](references/component-design.md) and [framework-adaptation.md](references/framework-adaptation.md). Then run the anti-repetition check and the critique.

### Design Brief template

Keep it short. Put it in your reply before the code. In a real project, then write it to `DESIGN.md` so the next page and the next session start from the same direction; rules, the file template and the bare-folder exception are in [design-memory.md](references/design-memory.md).

```markdown
**Design Brief**
- Product / users / primary task: …
- Hierarchy: 1) … 2) … 3) … · content shape: …
- Direction: <style> — because … (rejected: <style>, because …)
- Boldness: quiet | balanced | bold — because … · signature move (bold only): … · domain cap: …
- Layout: <pattern(s)> · navigation: …
- Type: <display> / <text> / <mono?> · scale: … · measure: …
- Tokens: surface …, text …, accent … (roles, not just hex)
- Background: … · Borders/radius/shadow: …
- Motion: … (reduced-motion: …)
- Responsive: …
- Deliberate exceptions to the reflex list: … (or "none")
```

## Choosing a direction when the user did not

Use the product-to-direction matrix in [visual-styles.md](references/visual-styles.md). It gives two to four candidates per product category. Then:

- **The first entry is not the answer.** Candidates are ordered by general fit, so taking the first one every time rebuilds a default. Name two finalists, score each against users, primary task, content shape and brand tone, and pick on the score. Put both in the brief's Direction line.
- **Score each candidate** against users, primary task and content shape. Pick the best fit, not the most fashionable.
- **Avoid the gravity wells.** For unrelated projects, agents drift to the same two looks: "Neo-modern SaaS" (soft gradients, rounded cards, Inter) and "dark technical" (near-black, neon accent, mono labels). If your top pick is one of these, confirm the product genuinely calls for it, and write the reason in the brief.
- **Vary across projects, stay consistent within one.** If two candidates fit equally for a new, unrelated project, prefer the one with a different type classification and layout pattern from the direction you used most recently elsewhere. Inside one project that already has a `DESIGN.md`, do the opposite: keep its direction.
- **Respect the domain.** A bank, a hospital portal or a government form needs trust and clarity before novelty; choose experimental styles only when the brand and audience support them.
- **Adapt, don't paste.** A style is a starting system. Adjust it to the product's content and brand, and keep the accessibility floor.

## Boldness

Style says what the interface looks like; boldness says how far it goes: **quiet**, **balanced** (default) or **bold**. Read it from the request ("clean, professional" is quiet; "bold, crazy, memorable" is bold; no signal is balanced) and write it in the brief. Bold comes from scale, colour blocking, typography and structure, never from added glow or gradients, needs one named signature move, and never lowers the accessibility floor. Banks, health, government and legal products cap at balanced unless the user says otherwise. Full rules, a dimension table and a worked case: [boldness.md](references/boldness.md) and [examples/bold.md](examples/bold.md).

## Anti-repetition check

Run this after drafting the brief and again after implementing. Each row is a reflex that is fine when justified. If it is present, you must be able to complete the sentence in the last column; if you cannot, change it. Details, alternatives and detection hints: [design-anti-patterns.md](references/design-anti-patterns.md).

| Signal | Justified when… | Write the reason as… |
| --- | --- | --- |
| Gradient backgrounds or gradient text | The direction uses gradient as material (Retro-futurism, some Maximalist), or it encodes data/state | "Gradient because …" |
| Glassmorphism / `backdrop-filter` | Controls float over variable imagery or video and need legibility | "Frosted because content behind varies" |
| Every section is a grid of rounded cards | Items are genuinely parallel, independent and comparable | "Cards because items are independent units" |
| Large uniform `border-radius` everywhere | The direction is soft/organic or the brand radius says so | "Radius N because …" |
| Centred hero + headline + two buttons + screenshot | The product truly is one action and one image; otherwise choose a pattern that shows the product's shape | "Classic hero because …" |
| Decorative blobs, glows, orbs | They carry brand or meaning (and pass contrast) | "Glow signals …" |
| Inter, Poppins, Roboto, system-ui as the only typeface | The project already uses it, or neutrality is the point (Swiss, Corporate) and scale/weight carry hierarchy | "Neutral sans because …" |
| Soft shadow on every surface | Elevation is semantic (menus, dialogs, dragged items) | "Shadow marks elevation of …" |
| Purple/blue accent | It is the brand colour or the direction's palette | "Violet because brand …" |
| Emoji or generic icon set as section decoration | Icons aid scanning in a dense UI | "Icons aid scanning in …" |
| Same spacing value everywhere / inconsistent spacing | Never justified. Use a spacing scale with rhythm (tight inside groups, generous between). | — |
| No dominant element per view | Never justified. One thing must lead. | — |

Optional: run `python3 scripts/scan_design.py <files or dirs>` (path relative to this skill's directory) for a heuristic count of these signals. It reports signals to justify, not errors, plus a few correctness checks (CSS the browser will silently drop) that are errors. When an exception is deliberate, record it where the next reader will see it: add `dr-allow: gradient, gradient_text` (signal names from the report) to the Design Brief's "Deliberate exceptions" line in a code comment, and the scanner reports those signals as justified. Accessibility and correctness signals cannot be allowed.
## When the user asks for a reflex on purpose

If the brief names glass, a gradient, big radii, Poppins or a purple accent, build exactly that. Do not substitute a "better" direction and do not lecture. The accessibility floor still applies, so meet it by adjusting the material, not by changing the style:

- **Glass:** raise the backing opacity (start at 70% white or 70% ink) until body text reaches 4.5:1 at the worst point behind the card, then pick dark or light text to match. Check the purple end, the middle and the pink end of the background, not just one.
- **Gradient backgrounds:** test text contrast at both ends and the middle. Keep gradient behind surfaces that carry text, not directly behind small copy.
- **Rounded everything, glow, shadows:** fine as requested. Keep one radius scale and make sure focus rings stay visible.
- Record the items in the brief as "Deliberate exceptions: requested by user" and mention any contrast adjustment in one short sentence. See [examples/pricing.md](examples/pricing.md) for a worked case.

## Implementation rules

- **Tokens first.** Define semantic tokens (CSS custom properties, Tailwind theme extension, or the theme object the project already uses) before components. Name by role: `--surface`, `--surface-raised`, `--text`, `--text-muted`, `--border`, `--accent`, `--accent-contrast`, `--danger`, `--focus-ring`. No raw hex in components.
- **Scale everything.** Type scale, spacing scale, radius scale, shadow scale. Pick ratios on purpose (see typography and component references).
- **Load fonts properly.** Use the project's mechanism (`next/font`, `@fontsource`, `<link>` with `display=swap` and `preconnect`). Always provide a fallback stack with similar metrics. Only use fonts with licences that allow web use (Google Fonts, Fontsource, system, or fonts the project already licenses).
- **Semantic HTML.** Real `<button>`, `<a>`, `<nav>`, `<main>`, `<header>`, heading levels in order, labels on inputs, `alt` text that describes purpose.
- **Every interactive element gets hover, focus-visible, active and disabled states.** Every data region gets empty, loading and error states. Use the state matrix in [interaction-states.md](references/interaction-states.md), and write specific interface copy, not filler.
- **Motion is optional, reduced motion is not.** Wrap non-essential animation in `@media (prefers-reduced-motion: no-preference)` or provide a reduced variant.
- **Keep functionality.** Restyling must not remove features, routes, handlers, analytics hooks or test IDs.
- **Pre-render pitfalls.** These shipped as real bugs in testing, and none of them show up in a read-through:
  - Never write `font: 600 17px/1 inherit`; `inherit` is only valid as the sole value, so the browser drops the whole line. Set `font-family`, `font-size`, `font-weight` separately.
  - A `display: contents` wrapper between a grid and its children breaks `subgrid` and `grid-column` placement and collapses the layout. Make the wrapper the grid, or place the children directly.
  - Give grid and flex children that hold text `min-width: 0`, and put wide tables in their own `overflow-x: auto` wrapper, so nothing forces horizontal scroll at 390px.
  - Derive hover and active colours from tokens (`color-mix(in srgb, var(--accent), black 12%)` or an `--accent-hover` token). No raw hex in component rules.
  - On touch layouts every control, including nav links and text links in flex rows, is at least 44px tall: `min-height: 44px; display: inline-flex; align-items: center`.
  - Amounts, table numbers and timers get `font-variant-numeric: tabular-nums`. Status always has a text label (plus shape); red and green are for meaning only.
  - Web fonts that fail to load fall back silently. When you review, confirm the intended families loaded.
- **Real content.** Use realistic copy and data shapes. Do not invent statistics, customer logos, testimonials or awards for a real product; use clearly marked placeholders instead.

## Critique after building

After implementing, review against the rubric in [design-critique.md](references/design-critique.md): identity, typography, hierarchy, colour, spacing, components, background, accessibility, responsive, interaction, performance.

- **If a browser is available**, run `node scripts/audit_render.mjs <url-or-file> --shots <dir>` (Node 22+, Chrome); add `--scheme both` when the page has a dark mode. It renders at 1440px and 390px and measures contrast against what is really painted behind each line (decorative shapes and faded text included), sideways overflow, text drawn over text or squeezed by a collapsed grid, tap targets under 44px on phones, heading order, focus visibility, labels, missing fonts, animation that ignores reduced motion, and how many distinct sizes, colours and radii actually render. Then look at the screenshots it saved: the audit measures, it does not judge taste. Browser automation, Playwright, `scripts/check_render.py` (a second opinion if Playwright is installed) or `scripts/screenshot.sh` also count as rendering.
- **If no rendering tool is available**, review the code and end with: "Visual verification not performed: reviewed code only."
- Fix clear problems directly (contrast failures, broken hierarchy, overflow, missing focus states), then render again to confirm. List judgement calls as suggestions.

## Reference map

Load a file only when its step needs it.

| File | Load when |
| --- | --- |
| [visual-styles.md](references/visual-styles.md) | Choosing a direction (step 5). Contains the product matrix and comparison of all 26 styles. |
| `references/styles/<style>.md` | After choosing; read only the chosen style (or three, in Explore mode). |
| [layout-patterns.md](references/layout-patterns.md) | Choosing structure (step 6). 39 patterns with when/when-not, hierarchy, responsive and component structure. |
| [typography-systems.md](references/typography-systems.md) | Choosing fonts, scale, line height, measure (step 7). |
| [color-theory.md](references/color-theory.md) | Building palettes and semantic tokens (step 8). |
| [background-techniques.md](references/background-techniques.md) | Choosing surfaces, textures, patterns (step 9). |
| [motion-design.md](references/motion-design.md) | Interaction, feedback, transitions, reduced motion (step 10). |
| [responsive-design.md](references/responsive-design.md) | Breakpoints, reflow, container queries, fluid type (step 11). |
| [component-design.md](references/component-design.md) | Buttons, inputs, navigation, tables, cards, dialogs, empty states (step 12). |
| [framework-adaptation.md](references/framework-adaptation.md) | Applying tokens in React, Next.js, Vue, Svelte, Tailwind, CSS-in-JS, component libraries. |
| [accessibility.md](references/accessibility.md) | Always applies; read when unsure about a floor requirement. |
| [design-anti-patterns.md](references/design-anti-patterns.md) | Anti-repetition detail, with alternatives for each reflex. |
| [design-critique.md](references/design-critique.md) | Critique mode and the post-build review. |
| [boldness.md](references/boldness.md) | Choosing how far to push the design (quiet, balanced, bold), or when the user says bolder, calmer, crazy, safe. |
| [design-memory.md](references/design-memory.md) | A project has, or should get, a `DESIGN.md`: writing it after the first brief, and extending it for later pages. |
| [exploration-mode.md](references/exploration-mode.md) | Explore mode: three directions, how to present them, how to proceed. |
| [interaction-states.md](references/interaction-states.md) | State matrix (empty, loading, error, disabled…), forms, interface copy, states per direction. |
| `examples/*.md` | Worked cases: [landing pages](examples/landing-pages.md), [dashboards](examples/dashboards.md), [developer tools](examples/developer-tools.md), [fintech](examples/fintech.md), [portfolios](examples/portfolios.md), [pricing pages](examples/pricing.md), [a bold landing page](examples/bold.md), [e-commerce](examples/ecommerce.md). Read one when the product matches. |

The 26 style files: [swiss-international](references/styles/swiss-international.md), [editorial](references/styles/editorial.md), [brutalist](references/styles/brutalist.md), [neo-brutalist](references/styles/neo-brutalist.md), [luxury-minimal](references/styles/luxury-minimal.md), [japanese-minimalism](references/styles/japanese-minimalism.md), [bauhaus](references/styles/bauhaus.md), [art-deco](references/styles/art-deco.md), [industrial](references/styles/industrial.md), [retro-futurism](references/styles/retro-futurism.md), [organic](references/styles/organic.md), [maximalist](references/styles/maximalist.md), [monochromatic](references/styles/monochromatic.md), [corporate-institutional](references/styles/corporate-institutional.md), [neo-modern](references/styles/neo-modern.md), [terminal](references/styles/terminal.md), [scandinavian](references/styles/scandinavian.md), [contemporary-magazine](references/styles/contemporary-magazine.md), [experimental-typography](references/styles/experimental-typography.md), [architectural-minimalism](references/styles/architectural-minimalism.md), [memphis](references/styles/memphis.md), [y2k](references/styles/y2k.md), [swiss-punk](references/styles/swiss-punk.md), [dense-utility](references/styles/dense-utility.md), [mid-century-modern](references/styles/mid-century-modern.md), [risograph](references/styles/risograph.md).

## Optional helper scripts

All live in `scripts/` next to this file and are safe to skip. They need Python 3, or Node 22+ and a Chromium browser for the rendered audit; only `check_render.py` needs a package (Playwright).

- `scripts/audit_render.mjs <url-or-file> [--shots DIR] [--scheme light|dark|both] [--json] [--fail-on error|warn]`: the rendered audit in headless Chrome (Node 22+, no npm packages). Exit 3 means no browser: say visual verification was not performed.
- `scripts/scan_design.py <paths…>`: counts anti-repetition signals in HTML/CSS/JSX/TSX/Vue/Svelte files, plus consistency, accessibility and correctness checks. Add `--json` for machine output, `--fail-on correctness` for CI, `--allow <signals>` for exceptions agreed outside the code.
- `scripts/contrast.py`: WCAG contrast ratio for two hex colours, passed as **two separate arguments**: `python3 <skill-dir>/scripts/contrast.py "#5f5a52" "#fbf8f3"` (not one string like `"5f5a52 fbf8f3"`). `python3 <skill-dir>/scripts/contrast.py --tokens path/to/tokens.css` checks common text/surface pairs in a token file. `<skill-dir>` is the folder containing this file.
- `scripts/tokens.py <file> --format dtcg|tailwind|scss|check`: exports `:root` tokens as W3C design tokens JSON, a Tailwind v4 `@theme inline` block or SCSS, or checks every text token against every surface token.
- `scripts/check_render.py <file-or-url> [--widths 1440,390] [--shots dir]`: an alternative rendered check for machines with `pip install playwright`. Reports horizontal overflow, text overlap or spill, touch targets under 44px, fonts that did not load, console errors and images without alt. Exit 1 on errors; exit 2 if no browser is available.
- `scripts/screenshot.sh <url-or-file> [out-dir]`: headless Chrome screenshots at 1440px and 390px, when nothing else is available.
