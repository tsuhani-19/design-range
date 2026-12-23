# DesignRange

**Give AI agents a better design vocabulary.**

DesignRange is an open-source [Agent Skill](https://agentskills.io) for Claude Code. It helps an agent pick a visual direction on purpose instead of falling back to the same look every time, build that direction inside your existing stack, and review the result honestly.

![Relay CI demo in the Swiss International direction: a large flush-left headline with one red figure on a white grid](docs/screenshots/saas-swiss.jpg)

```text
/plugin marketplace add tsuhani-19/design-range
/plugin install design-range@design-range
```

> Status: v1.3.0. Tested with Claude Code only. A first baseline-versus-skill pilot is in [docs/baseline-comparison](docs/baseline-comparison/README.md). See [Known limitations](#known-limitations).

---

## The problem

Ask a coding agent for a landing page and you usually get the same page: centred hero, gradient headline, two buttons, three rounded feature cards, an Inter font, a violet accent, a soft shadow. Each part is fine. Chosen by habit, every time, the result looks generic and says nothing about the product.

The sameness comes from skipping the decision, not from the gradient. Banning those techniques doesn't fix it. A gradient is right for some products. What helps is a **range of options** to choose from, a **process** for choosing, and a **check** that the choice was made for a reason.

## What DesignRange gives the agent

| Part | What it is |
| --- | --- |
| **Decision engine** | 12 steps from product type and audience to layout, type, colour, motion and accessibility. It produces a short written Design Brief before any code. |
| **26 visual styles** | From Swiss International and Terminal to Memphis, Y2K, Risograph Print and Dense Utility. Each style file has 13 sections, a token block with checked contrast and a working CSS example. |
| **39 layout patterns** | Each with when to use it, when not to, hierarchy, responsive behaviour and structure. Covers marketing pages, dashboards, editors, wizards, boards, canvases, shops, settings, onboarding, chat and spreadsheet editors. |
| **Design libraries** | Typography (about 20 pairings, scale, fluid type, loading), colour (token architecture, 11 strategies, OKLCH, dark mode), backgrounds (15 techniques), motion (tokens, 10 patterns, reduced motion), components, responsive design and accessibility. |
| **Boldness dial** | Quiet, balanced or bold, read from the request and written into the brief. Bold comes from scale, colour blocking, type and structure (never added glow), needs one named signature move and keeps the accessibility floor. |
| **Design memory** | The first brief is saved to a `DESIGN.md` in your project. Later pages and later sessions read it and extend it with a short page-level brief instead of picking a new style, so a site keeps one direction. |
| **Explore mode** | Three directions that differ on structure, not only colour, each with a brief and a recommendation. |
| **Anti-repetition check** | A table of common reflexes (gradient text, glass, big radii, card grids, default accent...). The agent may use any of them if it names why. |
| **Critique mode** | A rubric and report format that states the level of verification: rendered and inspected, or code only. |
| **Rendered audit** | `audit_render.mjs` opens the page in headless Chrome at desktop and mobile widths and measures what code review can't see: contrast against what is really painted behind each line (a decorative disc behind body text counts, and so does text faded with opacity), sideways overflow, text drawn over text or squeezed by a collapsed grid, tap targets under 44px on phones, focus visibility, heading order, unlabelled controls, missing fonts, animation that ignores reduced motion, and how many font sizes, colours and radii actually render. `--scheme both` checks light and dark mode. No npm packages; Node 22+ and Chrome. |
| **States, forms and copy** | A state matrix (empty, loading, error, disabled, offline...), form rules, interface copy rules, and how each state looks in each direction. |
| **Token export** | `tokens.py` turns a direction's CSS variables into W3C design tokens JSON, a Tailwind v4 `@theme inline` block or SCSS, and checks every text token against its surfaces. |
| **Framework adaptation** | Works with what you have: plain CSS, CSS Modules, Tailwind v3 and v4, CSS-in-JS, MUI, Chakra, Mantine, shadcn/ui, Ant Design, Vuetify. It never adds Tailwind or a component library just to apply a style. |
| **Helper scripts (optional)** | `audit_render.mjs` and `tokens.py` (above), `contrast.py` (WCAG ratios), `scan_design.py` (heuristic source scan for generic patterns, accessibility gaps and CSS the browser will silently drop; deliberate exceptions can be declared with `dr-allow`), `check_render.py` (a second rendered check for machines with Playwright), `screenshot.sh` (screenshots only). |

## How it works

```text
your request ──► Step 0: read the project (framework, tokens, components, brand)
                 │
                 ▼
            Decision engine (12 steps) ──► Design Brief (10–15 lines)
                 │                              │
                 │                  Explore mode: 3 briefs, 1 recommended
                 ▼
            references/ loaded on demand: one style file, the layout
            patterns, type, colour, motion... (not the whole library)
                 │
                 ▼
            Build in your stack, tokens first
                 │
                 ▼
            Rendered audit + anti-repetition check + critique
                 │                       ──► report states what was verified
                 ▼
            DESIGN.md keeps the direction for the next page and session
```

`SKILL.md` stays short (under 200 lines). Everything else lives in `references/` and is read only when a step needs it, so the skill costs little context until it is used.

## Modes

| Mode | Say something like | You get |
| --- | --- | --- |
| Build | "Build the pricing page" | A Design Brief, then the implementation |
| Explore | "Show me three directions for the homepage" | Three structurally different briefs (and optional prototypes), one recommended |
| Critique | "Review the dashboard UI" | A scored report with fixes, and a statement of how it was verified |
| Extend | "Add a settings page" (in a project with a `DESIGN.md`) | A short page-level brief in the existing direction, then `DESIGN.md` updated |
| Refine | "Make this feel less generic" | Targeted changes that keep what works |
| Quick | "Style this settings form" | Minimal brief, straight to code |

If you name a style, a brand, a reference site or a design system, DesignRange follows it and fills only the gaps.

## Install

Three routes. Use one. Full steps, updates, uninstall and troubleshooting are in [docs/INSTALLATION.md](docs/INSTALLATION.md).

**Claude Code plugin**

```text
/plugin marketplace add tsuhani-19/design-range
/plugin install design-range@design-range
```

**skills CLI ([skills.sh](https://skills.sh))**

```bash
npx skills add tsuhani-19/design-range --skill design-range -a claude-code
```

**Manual**

```bash
git clone https://github.com/tsuhani-19/design-range.git
cp -R design-range/skills/design-range ~/.claude/skills/design-range
```

### Make it load every time

Agents decide whether to load a skill from its description, so it can be skipped on a short prompt such as "build a landing page". In testing with Claude Code, a plain landing-page prompt did not load the skill by itself, while `/design-range <prompt>` did. To make it reliable, add this line to your project's `CLAUDE.md` (or `AGENTS.md`):

```markdown
For any request to build, restyle or review a user interface (web page, landing page, dashboard, screen, component), load the design-range skill first and write its Design Brief before writing any code.
```

Or call it directly: `/design-range Build a pricing page for ...`

**Plugin route: automatic reminder.** If you install DesignRange as a plugin (`/plugin install design-range@design-range`), it also ships a small `UserPromptSubmit` hook. When a prompt looks like UI work, the hook adds a one-line reminder to load the skill and write its Design Brief. It only adds context, never blocks a prompt, and does nothing with the `npx skills add` route. Turn it off with `export DESIGN_RANGE_HOOK=off`. Run `/hooks` in Claude Code to confirm it is registered.

### Does the direction carry across pages and sessions?

Yes, through a file, not through the agent's memory. After the first Design Brief in a real project, the skill writes it to `DESIGN.md` (direction, tokens, type, layout rules, pages built, and a short log). On the next page or in a new session, the agent reads that file first, keeps the direction, writes only a short brief for the new page, and updates the file afterwards. A bare folder with one file gets an offer instead of a write, and "just a quick mock" skips it. The file is plain Markdown you can edit, commit and review. If you ask for a different look, the agent changes direction on purpose and logs why. Details: [design-memory.md](skills/design-range/references/design-memory.md).

## Usage examples

```text
Build a landing page for Relay, a CI service for monorepos. Audience: staff engineers.

Explore three directions for my portfolio. I'm a type designer.

Critique src/app/(dashboard)/page.tsx. Focus on hierarchy and density.

Restyle the settings screen. We use MUI; keep it.

Use a Swiss International style for the docs homepage.
```

### Invoking it directly

Claude can pick DesignRange on its own for design requests, but that is not guaranteed: skill selection depends on the wording, and other installed design skills can win. In our tests it happened for about half of plain-language requests. When you want DesignRange, call it explicitly:

```text
/design-range:design-range Build a distinctive SaaS landing page for my AI developer tool.
```

This is the reliable way to activate it. The command above is for the Claude Code plugin install; with a manual or skills CLI install, the skill is not namespaced, so use `/design-range` instead.

## Styles

Swiss International · Editorial · Brutalist · Neo-brutalist · Luxury Minimal · Japanese Minimalism · Bauhaus · Art Deco · Industrial · Retro-futurism · Organic · Maximalist · Monochromatic · Corporate Institutional · Neo-modern SaaS · Terminal · Scandinavian · Contemporary Magazine · Experimental Typography · Architectural Minimalism · Memphis · Y2K · Swiss Punk · Dense Utility · Mid-century Modern · Risograph Print

Each lives in [`skills/design-range/references/styles/`](skills/design-range/references/styles/). [`visual-styles.md`](skills/design-range/references/visual-styles.md) maps product categories to strong, risky and usually-wrong styles.

## Demos

Seventeen static pages built from eight briefs show what "different directions" means in practice: the same product rendered in structurally different ways, and new product types in directions that suit them. Open [`demos/index.html`](demos/index.html), or:

```bash
python3 -m http.server 8000 --directory demos
```

| | | |
| --- | --- | --- |
| ![Swiss International SaaS landing page](docs/screenshots/saas-swiss.jpg) | ![Industrial SaaS landing page](docs/screenshots/saas-industrial.jpg) | ![Brutalist SaaS landing page](docs/screenshots/saas-brutalist.jpg) |
| SaaS · Swiss International | SaaS · Industrial | SaaS · Brutalist |
| ![Command-center dashboard](docs/screenshots/dashboard-command-center.jpg) | ![Calm Scandinavian dashboard](docs/screenshots/dashboard-calm.jpg) | ![Dense support console in light mode](docs/screenshots/admin-dense.jpg) |
| Dashboard · Industrial | Dashboard · Scandinavian | Admin · Dense Utility |
| ![Terminal-style developer tool](docs/screenshots/devtool-terminal.jpg) | ![Documentation-style developer tool](docs/screenshots/devtool-docs.jpg) | ![Dense support console in dark mode](docs/screenshots/admin-dense-dark.jpg) |
| Dev tool · Terminal | Dev tool · Swiss + Editorial | Admin · Dense Utility, dark |
| ![Institutional fintech](docs/screenshots/fintech-institutional.jpg) | ![Premium fintech](docs/screenshots/fintech-premium.jpg) | ![Mid-century furniture shop](docs/screenshots/shop-midcentury.jpg) |
| Fintech · Institutional | Fintech · Luxury Minimal | Shop · Mid-century Modern |
| ![Risograph print shop](docs/screenshots/shop-riso.jpg) | ![Typographic portfolio](docs/screenshots/portfolio-type.jpg) | ![Quiet portfolio](docs/screenshots/portfolio-quiet.jpg) |
| Shop · Risograph Print | Portfolio · Experimental Type | Portfolio · Japanese Minimalism |
| ![Design festival programme](docs/screenshots/festival-swiss-punk.jpg) | ![Mixtape music app](docs/screenshots/music-y2k.jpg) | ![Creative coding club for kids](docs/screenshots/learn-memphis.jpg) |
| Festival · Swiss Punk | Music app · Y2K | Learning · Memphis |

All products, people and figures in the demos are fictional. The demos were written by hand while developing the skill. They show the intended range; they are not unedited agent output. Every demo passes the rendered audit with no findings at 1440px and 390px (the admin demo in light and dark), including the 44px tap-size rule on phones, and `check_render.py` reports nothing either. Tests enforce both.

## Repository layout

```text
design-range/
├── .claude-plugin/          plugin.json + marketplace.json (Claude Code plugin)
├── skills/design-range/     the skill itself; this folder is what gets installed
│   ├── SKILL.md             entry point: modes, decision engine, rules
│   ├── references/          styles/, layouts, type, colour, motion, critique...
│   ├── examples/            8 worked cases: briefs + code (landing, pricing, bold, shop...)
│   └── scripts/             optional helpers (Python 3, Chrome)
├── hooks/                   optional prompt hook that reminds the agent to load the skill
├── demos/                   17 runnable HTML demos
├── docs/                    installation, testing, research, publishing, roadmap,
│                            baseline-comparison/ (the with/without-skill pilot)
├── validation/              pages and screenshots from the 1.0 validation run
└── tests/                   repo validator, script tests, brief fixtures
```

## Testing

```bash
./tests/run_all.sh
```

This runs the repository validator (structure, metadata, links, style and layout completeness, CSS and HTML sanity, scripts, install docs), unit tests for the helper scripts (including rendering test fixtures in Chrome when it is installed), and `claude plugin validate` if the Claude CLI is installed. `DR_FULL=1 ./tests/run_all.sh` also renders every demo and fails on any audit finding. What was tested, what was found, and what was not tested are in [docs/TESTING.md](docs/TESTING.md).

## Known limitations

- **Only a small pilot benchmark.** One baseline-versus-skill run of five briefs, plus three skill-only variety pages, is in [docs/baseline-comparison](docs/baseline-comparison/README.md): one generation per cell, not blind, same session and model. The protocol for a fuller test (three or more runs per brief, scored blind) is in [`tests/fixtures/briefs/`](tests/fixtures/briefs/). Read the pilot as encouraging, not as a measured improvement.
- **The hook is new.** It is unit-tested as a script, but it has not yet been exercised end to end inside Claude Code. Automatic loading is not guaranteed on any route.
- **Automatic loading is not guaranteed.** The skill can be skipped on short prompts. Use the `CLAUDE.md` line under [Install](#install) or invoke it with `/design-range`.
- **Tested with Claude Code only.** Other agents that read Agent Skills may work; they have not been tried.
- **The scanner is heuristic.** `scan_design.py` counts patterns with regular expressions. It is a prompt for review, not a verdict, and it will flag deliberate choices.
- **Visual verification needs a browser.** Without Chrome or Chromium (and Node 22+ for the audit), critique falls back to code review, and the report says so. The audit measures; it does not judge taste. `check_render.py` additionally needs `pip install playwright`.
- **The contrast check has blind spots.** Text over images and gradients is reported as not measured, and shapes drawn with `::before` or `::after` are invisible to it. Look at the screenshots for those.
- **Demos** were checked in headless Chrome only, not Safari or Firefox, and load fonts from Google Fonts.

## Related projects

DesignRange was designed after reading these projects; see [docs/COMPETITOR_RESEARCH.md](docs/COMPETITOR_RESEARCH.md) for what each does well and where DesignRange differs. No code, text or assets were copied.

- Anthropic's frontend-design skill (mindset and anti-default instincts)
- UI/UX Pro Max (large searchable design database)
- Taste Skill (rendered verification for company websites)
- Hallmark (curated themes with lint and multi-width render checks)
- Impeccable (design commands and a deterministic detector for AI-design tells)

## Contributing

New styles, layout patterns, framework notes and test results are welcome. See [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md). Ideas for v2 are in [docs/ROADMAP.md](docs/ROADMAP.md).

## License

[MIT](LICENSE) © 2026 Suhani
