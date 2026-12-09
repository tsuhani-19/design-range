# Example: Developer tool

Reference example. Runnable versions: `demos/devtool-terminal.html` and `demos/devtool-docs.html` in the repository.

## Brief

"A homepage and docs entry for `tern`, an open-source CLI that generates typed API clients from OpenAPI specs."

## What an unguided default usually produces

Dark hero with a neon gradient blob, a fake terminal window with traffic-light dots and a slow typing animation, a three-card "Why tern?" grid, a GitHub-star badge with an invented count.

## Shared decisions

- Users: developers who will judge by the install command, the generated output and the docs.
- Primary task: see what it generates, copy the install command, get to docs.
- Hierarchy: 1) one-line description + install command, 2) input → output example, 3) docs entry points.
- Content shape: comparative (spec in, code out) and reference.

## Direction A: Terminal (paper variant)

```markdown
**Design Brief**
- Direction: Terminal-inspired, light "paper" variant — the product is a CLI; light background avoids the cliché dark hacker look. (Rejected: Swiss — less native to the tool.)
- Layout: terminal interface hero (prompt + output); split-pane input/output example; index list of commands
- Type: JetBrains Mono throughout; IBM Plex Sans for paragraphs over two lines
- Tokens: surface #f6f5f0, text #1e1f1c, muted #5d5f58, line #d6d3c8, green #2e7d32, red #b3261e, cyan #00677d
- Background: solid paper · 1px lines · radius 0 · no shadows
- Motion: output lines appear in sequence within 500ms total; cursor blink steady under reduced motion
- Responsive: panes become tabs (spec / output) under 800px
- Deliberate exceptions: none
```

```html
<div class="pane" role="region" aria-label="Install">
  <div class="pane__bar"><span>~/my-app</span><kbd>⌘C</kbd></div>
  <div class="cmd"><code>npm i -D tern-cli &amp;&amp; npx tern generate ./openapi.yaml</code>
    <button class="copy" type="button" aria-label="Copy install command">copy</button></div>
  <pre class="out" aria-label="Command output"><span class="ok">✓</span> parsed openapi.yaml (42 operations)
<span class="ok">✓</span> wrote src/api/client.ts
<span class="ok">✓</span> wrote src/api/types.ts</pre>
  <span role="status" class="sr-only" id="copy-status"></span>
</div>
```

## Direction B: Documentation-first (Swiss International + Editorial accents)

```markdown
**Design Brief**
- Direction: Swiss International for structure with Editorial prose — positions tern as dependable infrastructure. (Rejected: Neo-modern — the category is saturated with it.)
- Layout: documentation layout (nav · content · on-this-page) used even on the homepage; the homepage is the "Getting started" page
- Type: Instrument Sans (UI/headings), Newsreader (prose), JetBrains Mono (code)
- Tokens: surface #ffffff, alt #f4f4f1, text #141414, muted #575757, rule #e1e1dc, accent #0b57d0 (links)
- Background: solid · radius 4px on code blocks only · no shadows
- Motion: none beyond hover; copy-button confirmation
- Responsive: nav → drawer; TOC → collapsible block above content
- Deliberate exceptions: blue links — conventional docs affordance, kept on purpose
```

```css
.docs { display: grid; grid-template-columns: 260px minmax(0, 72ch) 220px; gap: 48px; max-width: 1280px; margin: auto; padding: 32px 24px; }
.docs nav a[aria-current="page"] { font-weight: 600; color: var(--text); border-left: 2px solid var(--text); padding-left: 10px; }
.docs article p { font: 400 18px/1.65 "Newsreader", Georgia, serif; }
.docs article h1, .docs article h2 { font-family: "Instrument Sans", system-ui, sans-serif; letter-spacing: -.02em; }
.docs pre { background: var(--alt); border: 1px solid var(--rule); border-radius: 4px; padding: 16px; overflow-x: auto; font: 14px/1.6 "JetBrains Mono", monospace; }
@media (max-width: 1100px) { .docs { grid-template-columns: 1fr; } .docs .toc { order: -1; } }
```

## Takeaways

- Both directions lead with the real install command and real output instead of a decorative terminal.
- No invented star counts or download numbers; link to the repository instead.
