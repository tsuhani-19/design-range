# Terminal-inspired

> The command line as a design language: monospace grid, panes, prompts and keyboard-first interaction.

## Design philosophy

Terminal-inspired design speaks directly to developers by borrowing the medium they live in. Characters align to a grid, structure is drawn with box characters or 1px lines, and interaction favours the keyboard. It works because it is honest about the product (a CLI, an API, a dev tool) and dense without clutter. It fails when it becomes cosplay: green-on-black text with fake typing effects and nothing else.

## Visual characteristics

- Monospace for everything, or monospace for most with one sans for long prose.
- Character-grid alignment: widths in `ch`, spacing in line heights.
- Prompts (`$`, `>`, `❯`), flags, key hints (`⌘K`, `[q] quit`).
- ANSI-like accent palette used semantically (green ok, yellow warn, red error, cyan info).
- Panes and status bars; tables aligned with spaces or box-drawing characters.

## Suitable products

CLIs and their docs, developer tools, API products, infrastructure, open-source project sites, engineering portfolios, hacker-news-style community sites.

## Color direction

Two good options: dark terminal or "paper terminal" (light). Avoid pure #00ff00 on black.

```css
/* Dark */
:root {
  --surface: #0e1111;
  --pane: #141818;
  --line: #2a3131;
  --text: #d6dbd6;        /* 13.5:1 */
  --text-muted: #8c968f;  /* 6.2:1 */
  --green: #8bd49c; --yellow: #e5c07b; --red: #f07178; --cyan: #7fd1d8; --magenta: #c792ea;
  --cursor: #e5c07b;
}
/* Paper (light) alternative: --surface: #f6f5f0; --text: #1e1f1c; --text-muted: #5d5f58; --green: #2e7d32; --red: #b3261e; --cyan: #00677d; */
```

## Typography

- **JetBrains Mono**, **IBM Plex Mono**, **Fira Code**, **Geist Mono**, **Commit Mono**. (Berkeley Mono and others are commercial; use only if the project licenses them.)
- One size for most text (14–16px) with weight and colour for hierarchy; headings may be 1.5–2× but stay mono.
- `line-height: 1.5–1.6`; set widths in `ch` (`max-width: 80ch`).
- If there is long prose, consider a sans or serif for paragraphs, keeping mono for structure.

## Layout

[Terminal interface](../layout-patterns.md#14-terminal-interface), [Documentation layout](../layout-patterns.md#18-documentation-layout), [Split-pane editor](../layout-patterns.md#29-split-pane-editor), [Index list layout](../layout-patterns.md#28-index-list-layout).

## Backgrounds

Solid. A faint scanline is a cliché; skip it unless the brand is retro. A subtle 1ch × 1lh grid is acceptable in a hero.

## Borders and shadows

1px solid lines or box-drawing characters; radius 0–4px; no shadows.

## Components

- Command block: prompt, command, copy button, optional output.
- Buttons: text in brackets `[ install ]` or outlined mono labels; keyboard shortcut hints.
- Navigation: tabs like a tmux status line or a top bar with `~/project/docs` path breadcrumbs.
- Tables: aligned columns, header in muted caps.
- Command palette (⌘K) as a primary navigation affordance.

## Motion

Cursor blink (steady under reduced motion), output lines appearing quickly in sequence (≤ 600ms total). Never slow typewriter effects for important content.

## Common mistakes

- Fake typing animations that delay reading.
- Matrix green on black with poor contrast and no hierarchy.
- Monospace prose paragraphs at long measures.
- Non-copyable "code" rendered as images.

## Implementation guidance

Use `ch` and `lh` units (with fallbacks) for alignment. Code blocks need a copy button with an accessible label and success feedback. Implement keyboard shortcuts with visible hints and avoid overriding browser defaults.

## CSS example

```css
body { background: var(--surface); color: var(--text); font: 400 15px/1.6 "JetBrains Mono", ui-monospace, Menlo, monospace; }
.pane { border: 1px solid var(--line); background: var(--pane); max-width: 88ch; margin: 2lh auto; }
.pane__bar { display: flex; justify-content: space-between; padding: 0 1ch; border-bottom: 1px solid var(--line); color: var(--text-muted); }
.cmd { display: flex; gap: 1ch; align-items: baseline; padding: 1lh 2ch; }
.cmd::before { content: "$"; color: var(--green); }
.cmd code { flex: 1; white-space: pre-wrap; }
.copy { background: none; border: 1px solid var(--line); color: var(--text-muted); font: inherit; padding: 0 1ch; cursor: pointer; }
.copy:hover, .copy:focus-visible { color: var(--text); border-color: var(--text-muted); outline: none; }
.cursor { display: inline-block; width: 1ch; height: 1.1em; background: var(--cursor); vertical-align: text-bottom; }
@media (prefers-reduced-motion: no-preference) { .cursor { animation: blink 1.1s steps(1) infinite; } }
@keyframes blink { 50% { opacity: 0; } }
.ok { color: var(--green); } .warn { color: var(--yellow); } .err { color: var(--red); }
kbd { border: 1px solid var(--line); border-bottom-width: 2px; padding: 0 .5ch; font: inherit; color: var(--text-muted); }
```
