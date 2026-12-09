# Design philosophy

DesignRange exists because coding agents have a narrow design vocabulary, not because they lack taste. Given no direction, an agent reaches for the statistical middle of the web: a centred hero on a violet-to-blue gradient, three rounded cards with icons, Inter at every size, a soft shadow under everything. Each of those choices is reasonable on its own. Together, repeated across every project, they make interfaces that look generated.

The fix is not a list of bans. It is a wider range of well-understood options and a habit of choosing among them on purpose.

## Principles

### 1. Decide before you draw

Every interface starts with a short written decision: what the product is, who uses it, what the primary task is, what matters most on screen, and which visual direction serves that. The decision is a few lines, not a questionnaire. It is the difference between "a dashboard" and "a dense, quiet operations console for on-call engineers who scan, not read".

### 2. The brief wins

If the user names a style, a brand, a component library or an existing design system, that is the direction. DesignRange's library exists to fill silence, never to override an explicit instruction. Existing project conventions (framework, tokens, component library, naming) are preserved.

### 3. Techniques are not good or bad; reasons are

Gradients, glass, rounded cards, shadows and glow all have legitimate homes. The anti-repetition rules in DesignRange ask the agent to name the reason a technique is present. "Because it looks modern" is not a reason. "Because the product is a photo app and the frosted toolbar keeps controls legible over arbitrary images" is.

### 4. A style is a system, not a palette

Two styles that differ only in colour are the same style. Each DesignRange direction specifies typography, layout logic, surface treatment, border and shadow behaviour, component shape, motion character and common mistakes. Changing direction should change how the page is built, not just how it is tinted.

### 5. Hierarchy before decoration

Most generic interfaces fail at hierarchy, not at polish. DesignRange asks for one dominant element per view, deliberate scale contrast, and a layout chosen for the content's shape (sequential, comparative, dense, narrative) before any background or effect is considered.

### 6. Verify what you can actually see

Code that looks right can render badly. When a browser or screenshot tool is available, the critique step looks at the rendered page. When it is not, the agent says so plainly. Claiming a visual review that did not happen is treated as a defect.

### 7. Accessibility is the floor, not a feature

Contrast, focus visibility, keyboard reach, reduced motion, readable measure and touch target size are not style choices. Every direction in the library is expected to meet them; a direction that cannot (for example, very low-contrast luxury palettes) must adapt.

### 8. Small, deep, and honest

The library favours fewer entries explained well over large catalogues. Every claim about compatibility or behaviour in this repository is something we checked; anything we did not check is labelled.

## Architecture in one picture

```
SKILL.md  (always loaded when the skill triggers; < 500 lines)
  ├─ Decision engine: 12 steps → a written Design Brief
  ├─ Modes: build (default) · explore (3 directions) · critique · refine
  ├─ Anti-repetition check (reflexes that need a reason)
  └─ Links to references, loaded only when the step needs them
        ├─ visual-styles.md → styles/<one-style>.md   (direction)
        ├─ layout-patterns.md                          (structure)
        ├─ typography-systems.md, color-theory.md      (type & tokens)
        ├─ background-techniques.md, motion-design.md  (surface & motion)
        ├─ component-design.md, responsive-design.md   (build)
        ├─ framework-adaptation.md                     (fit the stack)
        ├─ accessibility.md, design-anti-patterns.md   (floor & reflexes)
        ├─ design-critique.md, exploration-mode.md     (review & explore)
        └─ examples/*.md                               (worked cases)
scripts/ (optional, dependency-free helpers the agent may run)
```

A typical build loads SKILL.md, the style index, one style file, the layout catalogue and one or two topical references. A full style file is around 100 lines, so the agent pays for the detail it uses.
