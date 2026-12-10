# Anti-repetition guide

The patterns below are the reflexes that make AI-generated interfaces look alike. None is banned. Each is allowed when the chosen direction justifies it and the reason is written in the Design Brief. When there is no reason, use one of the alternatives.

## Contents

1. How to use this guide
2. The reflexes (12), with justification, alternatives and detection
3. Repetition across projects
4. Self-check before delivery

## 1. How to use this guide

- After writing the Design Brief, scan this list. For each reflex present in your plan, write "X because Y" in the brief's "Deliberate exceptions" line.
- After implementing, scan the code (optionally with `scripts/scan_design.py`) and the render. Remove anything that slipped in without a reason.
- If the user explicitly asks for a reflex ("purple gradient hero, glassmorphism cards"), it is justified: the brief wins.

## 2. The reflexes

### 2.1 Gradient backgrounds and gradient text

- **Why it repeats:** gradients look "finished" with no design decision; violet→blue is the statistical default.
- **Justified when:** the direction uses gradient as material (Retro-futurism sunsets, chrome), as light (a single subtle spotlight in Neo-modern), as data (heatmaps, ramps), or as a scrim for legibility; or the brand is a gradient.
- **Alternatives:** solid surface with tonal sections; split-colour fields; one accent colour used precisely; texture (grain) for richness; photography.
- **Detect:** `linear-gradient`, `radial-gradient`, `conic-gradient` (excluding hard-stop patterns), `bg-gradient-to-*`, `background-clip: text`.

### 2.2 Glassmorphism

- **Why it repeats:** frosted panels look premium in screenshots.
- **Justified when:** controls sit over variable imagery, video or maps and need legibility while preserving context (media players, map overlays, OS-like chrome).
- **Alternatives:** solid raised surfaces; a solid bar that appears on scroll; strong scrim.
- **Detect:** `backdrop-filter`, `backdrop-blur`, translucent `rgba(255,255,255,.1)` panels.
- **Cost:** expensive to paint during scroll; check contrast at the worst background point.

### 2.3 Every section is a grid of rounded cards

- **Why it repeats:** cards are the easiest container to generate.
- **Justified when:** items are independent, parallel and actionable (products, files, people).
- **Alternatives:** list with rules; table; sticky storytelling for features; asymmetric grid with varied blocks; editorial text; product UI fragments.
- **Detect:** repeated `.card`, `rounded-xl/2xl` + `shadow` + `p-6` patterns; three-column feature grids with icons.

### 2.4 Large uniform border radius everywhere

- **Why it repeats:** "friendly" default; component libraries ship it.
- **Justified when:** the direction is soft (Organic, Scandinavian, Neo-modern at modest values) or the brand defines it.
- **Alternatives:** square corners for structural directions; a two-step radius scale (controls smaller than containers); nested radius math.
- **Detect:** `border-radius` ≥ 16px on most elements; `rounded-2xl`/`rounded-3xl` frequency.

### 2.5 Generic hero

The centred headline, subheading, two buttons (primary + "Learn more"), and a floating screenshot or illustration on a gradient.

- **Justified when:** the product genuinely has one message, one action and one image, and the brief says so.
- **Alternatives:** typography-led hero aligned to a grid; split-screen with real product; full-bleed photography; live interactive demo; a hero that starts with the product's actual output (code, chart, document).
- **Detect:** `text-center` hero with two buttons and an image below; "Get started" + "Learn more" pairs.

### 2.6 Decorative blobs, orbs and glows

- **Why it repeats:** fills empty space with "depth".
- **Justified when:** they carry brand (organic shapes in an Organic direction), signal state (a glow on an active element in Retro-futurism), or depict something real.
- **Alternatives:** whitespace; a meaningful visual (product, data, photo); a structural line or grid.
- **Detect:** absolutely positioned elements with large `blur()` filters, `blur-3xl`, radial gradients with transparency used as decoration.

### 2.7 Overused typography

- **Why it repeats:** Inter, Poppins, Roboto, Montserrat, Open Sans and system-ui are the most common defaults in generated code.
- **Justified when:** the project already uses them; or neutrality is the point (Swiss, Institutional) and hierarchy is carried by scale and weight.
- **Alternatives:** see [typography-systems.md](typography-systems.md) pairings by use case; one characterful family can be enough.
- **Detect:** `font-family` values and font imports.

### 2.8 Shadows on every surface

- **Why it repeats:** shadows create separation without thinking about structure.
- **Justified when:** elevation is semantic (menus, dialogs, popovers, dragged items, sticky bars over content) or the direction uses a specific shadow language (hard offset in Neo-brutalist).
- **Alternatives:** tonal steps; 1px borders; whitespace; rules.
- **Detect:** count of `box-shadow`/`shadow-*` relative to number of components.

### 2.9 Inconsistent spacing

- **Never justified.** Use a spacing scale and rhythm: small inside groups, larger between groups, largest between sections.
- **Detect:** many distinct pixel values for margin/padding/gap; arbitrary Tailwind values (`p-[13px]`).

### 2.10 No meaningful visual hierarchy

- **Never justified.** One dominant element per view; scale contrast between levels (at least 1.25× between adjacent heading levels, larger for display); weight and colour support it.
- **Detect:** headings close in size to body; everything bold; multiple competing primary buttons.

### 2.11 Default accent colour

- **Why it repeats:** violet/indigo and electric blue are framework defaults (Tailwind `indigo-600`, many templates).
- **Justified when:** it is the brand colour or the direction's palette.
- **Alternatives:** derive the accent from the product's subject (a forestry product might use moss; a legal tool, oxblood), or from the chosen style's tokens.
- **Detect:** `indigo-*`, `violet-*`, `purple-*`, hex values near #6366f1, #8b5cf6, #7c3aed.

### 2.12 Icon-and-emoji decoration

- **Why it repeats:** every feature gets an icon in a tinted circle; headings get emoji.
- **Justified when:** icons aid scanning in a dense UI, or represent real actions.
- **Alternatives:** numbers, product UI crops, typographic markers, nothing.
- **Detect:** icon containers repeated in feature grids; emoji in headings.

## 3. Repetition across projects

An agent has no memory of other users' projects, but within a conversation or a codebase it can avoid repeating itself:

- If you already proposed or built a direction in this conversation, do not propose the same one for an unrelated product unless it is clearly the best fit; say why if you do.
- Record the chosen direction in `DESIGN.md` (when the user agrees) so future sessions stay consistent within the project and can deliberately vary between projects.
- When two candidates fit equally, choose the one whose type classification and layout pattern differ from your previous choice.
- Watch for the two gravity wells: Neo-modern SaaS and dark technical. Choose them only with a written reason.

A second source of repetition is the product matrix itself: always taking the first listed candidate for a category swaps one default for another. Name two finalists and pick on the score; see the direction rules in SKILL.md.

## 4. Self-check before delivery

1. Could this page belong to a different product if the logo were swapped? If yes, the direction is not specific enough.
2. Is there one dominant element in each view?
3. Does every reflex present have a written reason?
4. Do type, colour and layout all come from the same direction?
5. Would a squint test (blur the screenshot) still show clear hierarchy?
