# Competitor and ecosystem research

Research date: 9 December 2026. Sources are public repositories and official documentation, read through their READMEs and docs pages. Nothing from these projects (code, prose, examples, theme files, images) was copied into DesignRange. Figures below are the projects' own stated numbers, not measurements we made.

## 1. Projects studied

### UI/UX Pro Max (`nextlevelbuilder/ui-ux-pro-max-skill`, MIT)

- **Shape.** A data-driven skill. A standard-library Python script (`search.py`) runs BM25 ranking over CSV databases plus JSON decision rules, and assembles a "design system" (pattern, style, palette, type, effects, anti-patterns, checklist) from roughly five parallel searches.
- **Library size (stated).** 80 searchable styles, 194 palettes, 194 product-type rules, 74 font pairings, 34 landing patterns, 25 chart types, 22 tech stacks, 141 UX guidelines.
- **Install.** Claude Code marketplace (`/plugin marketplace add …`, `/plugin install …`), `gh skill install`, and its own npm CLI (`uipro init --ai <platform>`) that renders platform-specific files from templates.
- **Outputs.** Can persist `design-system/<project>/MASTER.md`, page overrides, DTCG tokens, a preview HTML.
- **Stated limits.** Guidance only, does not rewrite the app; asks the user rather than installing Python; the full repo is too large to upload to claude.ai.
- **Takeaway.** Breadth through structured data and retrieval. The cost is that selection is keyword-driven and the agent receives a lot of rows; the reasoning about *why* a choice fits is thin compared with the size of the catalogue.

### Anthropic frontend-design skill (`anthropics/claude-code`, `plugins/frontend-design/skills/frontend-design/SKILL.md`)

- **Shape.** A single, short SKILL.md with no reference library. It frames the agent as a design lead, asks it to ground choices in the subject's own vernacular, plan a compact token system with an ASCII wireframe, check the plan against the brief for generic defaults, then build and self-critique.
- **Notable guidance.** One or two distinct families; deliberate scale; line length under ~80ch; names specific AI-default palettes to avoid; one orchestrated motion moment instead of scattered effects; explicit brief direction always wins.
- **Takeaway.** Strong on mindset and anti-default instincts, intentionally light on vocabulary. An agent that has absorbed it still needs concrete styles, layouts, pairings and tokens to draw from. DesignRange aims to be that vocabulary, while keeping the same "the brief wins" stance.

### Taste Skill (`Leonxlnx/taste-skill`, MIT, v2.5.1 at time of reading)

- **Shape.** One skill (`design-taste-frontend`) focused on company websites. The agent classifies the business into one of six kinds (`software`, `gaming`, `tech`, `product`, `service`, `place`); the kind drives palette, pairing, hero layout and whether effects are allowed.
- **Process.** Shared starter HTML/CSS, eleven hero layouts "dealt" per page, curated photography for non-software businesses, and a headless-Chrome checker at several widths with a finish gate (up to three rounds).
- **Install.** `npx skills add … --skill design-taste-frontend`, Claude Code plugin, Codex plugin, or `install.sh` symlinks.
- **Requirements.** Node 22+, a Chromium browser; network for fonts/photos.
- **Takeaway.** Excellent rendered verification loop. Scope is narrower (marketing sites) and the output is built on its own starter system rather than adapting to an existing app.

### Hallmark (`nutlope/hallmark`, MIT)

- **Shape.** `skills/hallmark/` with `references/themes/` (around fifty themes, each capped at 8 KB with a screenshot), a `direction.md` for custom builds, and Node scripts (`theme.mjs` deals three themes and draws a layout; `sloplint.mjs` lints and renders at eight widths).
- **Process.** Pre-flight reads existing fonts, palette, framework and any locked design file; asks once for real material; builds the hero first and reviews it alone; a fresh-context subagent reviews the result. Checks are tiered: *floor* gates never ship, *reflex* gates may be overridden with a recorded reason, *finish* checks never block.
- **Install.** `npx skills add nutlope/hallmark -g`, `--agent`, Claude Code marketplace, or `install.mjs`. Node 18+, optional `puppeteer-core` + Chrome.
- **Takeaway.** The "override with a recorded reason" idea is the right model for anti-slop rules. Output is self-contained HTML/CSS, so it is less suited to working inside an existing React/Vue codebase.

### Impeccable (`pbakaus/impeccable`, Apache-2.0; started from Anthropic's frontend-design skill)

- **Shape.** A large multi-surface project: per-agent built copies (`.claude/`, `.cursor/`, `.codex/`, …), a CLI, Rust crates, a VS Code extension, a Chrome extension, demos.
- **Commands.** 24 commands in groups (steer: bolder, quieter, distill, colorize, typeset, layout, animate…; review: critique, audit; finish: polish, harden, adapt, optimize…; plus live iteration and setup that writes `PRODUCT.md` / `DESIGN.md`).
- **Detector.** 62 deterministic rules for AI-design tells (overused fonts, purple-blue gradients, nested cards, low-contrast grey text, cramped padding, skipped heading levels), available as an agent hook, a CLI with SARIF output, and a browser overlay.
- **Supported agents (stated).** Around twenty, including Claude Code, Cursor, Codex CLI, Copilot, Gemini CLI, OpenCode.
- **Stated limits.** Best on existing interfaces; some rules need a rendered page; the detector is web-only; live mode is for local checkouts only.
- **Takeaway.** The most complete tool. Also the heaviest: many moving parts, telemetry, and a command vocabulary to learn.

## 2. Platform conventions verified

| Topic | What the official docs say | Source |
| --- | --- | --- |
| Skill locations (Claude Code) | Personal `~/.claude/skills/<name>/SKILL.md`; project `.claude/skills/<name>/SKILL.md`; plugin `<plugin>/skills/<name>/SKILL.md`, invoked as `/plugin-name:skill-name`. | code.claude.com/docs/en/skills |
| Skill size | Keep SKILL.md under 500 lines; move detail into supporting files and link them so Claude knows when to load them. Description + `when_to_use` truncated at 1,536 chars in the listing. | code.claude.com/docs/en/skills |
| Live reload | Claude Code watches skill directories; `/reload-skills` if a new skill does not appear. | code.claude.com/docs/en/skills |
| Agent Skills spec | `name` required, 1–64 chars, lowercase a–z, 0–9 and single hyphens, must match the directory; `description` required, ≤1024 chars; optional `license`, `compatibility` (≤500), `metadata` (string→string), `allowed-tools`. Body < 5,000 tokens recommended; references one level deep. | agentskills.io/specification |
| Plugin manifest | `.claude-plugin/plugin.json`; only `name` is required (kebab-case). Components live at the plugin root, not inside `.claude-plugin/`. `skills/` is scanned by default. Names starting `claude-`/`anthropic-` are reserved. | code.claude.com/docs/en/plugins-reference |
| Marketplace | `.claude-plugin/marketplace.json` with `name`, `owner.name`, `plugins[]` (`name`, `source`). Relative sources start with `./`; `"./"` or `"."` can point at the marketplace root itself. | code.claude.com/docs/en/plugins/marketplace-reference |
| Plugin CLI | `claude plugin validate <path> [--strict]`, `claude plugin marketplace add <source>`, `claude plugin install <plugin>@<marketplace> [--scope]`, `claude plugin update`, `claude plugin uninstall`, `claude plugin marketplace update/remove`; in-session `/plugin …`. `claude --plugin-dir <path>` loads a plugin for one session. | code.claude.com/docs/en/plugins/cli-reference |
| skills CLI (skills.sh) | `npx skills add <owner/repo or path>` with `-s/--skill`, `-a/--agent`, `-g/--global`, `-y`, `-l/--list`, `--copy`; `npx skills list`, `update`, `check`, `remove`. Discovery scans the repo root, `skills/`, agent folders such as `.claude/skills/`, and skills declared in `.claude-plugin/marketplace.json` / `plugin.json`. Claude Code target paths: `.claude/skills/` (project) and `~/.claude/skills/` (global). | github.com/vercel-labs/skills (README, docs/commands.md, docs/agents.md, docs/creating-skills.md) |

## 3. Gaps and how DesignRange differentiates

| Observed gap | DesignRange response |
| --- | --- |
| Catalogues are large but reasoning is thin, or reasoning is strong but vocabulary is thin. | A small, deep library: 20 styles that each carry philosophy, tokens, type, layout, borders, motion, mistakes and CSS, plus a selection matrix that explains *why* a direction fits a product. |
| Several tools generate their own starter pages instead of adapting to the user's stack. | A framework-adaptation reference that maps decisions into CSS variables, Tailwind config, CSS-in-JS and existing component libraries, and a rule to preserve project conventions. |
| Anti-slop rules are often bans. | Anti-repetition is framed as "reflexes that need a reason": each signal is allowed when the chosen direction justifies it, and the reason is written down. |
| Rendered verification is either required (heavy dependencies) or absent. | Critique is tiered: rendered review when a browser or screenshot tool is available, an optional headless-Chrome helper script, and an explicit "not visually verified" statement otherwise. |
| Exploration modes that vary only palette. | Exploration mode requires three directions that differ on seven axes (layout, type, colour, background, components, navigation, hierarchy), with a check that rejects colour-only variants. |
| Heavy runtimes (Node 18/22, Rust, extensions). | Core skill is Markdown only. Optional helpers are dependency-free Python 3 and a shell script; nothing runs unless the agent chooses to. |

## 4. What DesignRange deliberately does not attempt (v1)

- A deterministic linter with dozens of rules and SARIF output (Impeccable does this well). DesignRange ships a small heuristic scanner that reports signals for the agent to justify, not a CI gate.
- Bundled photography or theme screenshots inside the skill (keeps the skill small and avoids licensing questions).
- Per-agent build pipelines. DesignRange is one Agent Skills folder plus a Claude Code plugin manifest; other agents use it through the skills CLI where they support the Agent Skills format.

## Update, 15 December 2026: what the wider field does, and what 1.1 added

A second round looked at roundups and test write-ups that compare many design skills side by side. They name the gaps more clearly than the projects' own READMEs do. Figures and verdicts below are those authors' statements, not our measurements.

| Gap reported | Where it was reported | DesignRange 1.1 response |
| --- | --- | --- |
| Anthropic's frontend-design plan "is not saved between runs" and does not address design systems | [kite.new comparison of 14 design skills](https://kite.new/alternatives/design-skills) | `design-memory.md`: read `DESIGN.md` at Step 0, offer to write it after a direction is accepted, change it only on purpose |
| Vercel's web-design-guidelines checks code "but never sees the page"; Impeccable's contrast checks need a rendered address; UI UX Pro Max has no rendered check | same page | `audit_render.mjs`: zero-dependency rendered audit at two widths, with computed contrast, overflow, target size, focus and system-consistency counts |
| In a Haiku test, UI UX Pro Max's accessibility checks went unmeasured because its Python step could not run; one skill's chart rendered as "black blobs" that nobody caught | [agentcraft.dev, 8 skills tested](https://agentcraft.dev/en/blog/claude-design-skills-tested/) | The audit exits with code 3 and the exact sentence "Visual verification not performed" when it cannot run, so the critique cannot pretend; console errors on the page are reported |
| Design tokens should come first, recorded in a DESIGN.md that later sessions read, or screens drift apart | [The AI design stack, DEV](https://dev.to/stevengonsalvez/the-ai-design-stack-three-skills-and-a-workflow-that-stops-the-slop-5a07) | `tokens.py` exports the chosen tokens to W3C design tokens JSON, a Tailwind v4 `@theme inline` block or SCSS, and checks text against matching surfaces |
| Motion-only and rules-only skills (Emil Kowalski's set, LottieFiles motion-design, baseline-ui) each cover one layer | kite.new | Already covered by the motion and component references; 1.1 adds `interaction-states.md` for empty, loading, error, disabled and form states and interface copy, which none of the reviewed skills documents per visual direction |

What we deliberately still do not do: ship a large searchable database, generate images, depend on a specific design tool (Figma, Stitch) or download a binary.
