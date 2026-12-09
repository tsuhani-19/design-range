# Responsive design

Design the reflow, do not just let it happen. For each layout decide what stacks, what collapses, what hides, and what changes priority on small screens.

## Contents

1. Principles
2. Breakpoints and container queries
3. Fluid type and space
4. Reflow recipes for common patterns
5. Touch, input and viewport details
6. Testing checklist

## 1. Principles

- **Content-first breakpoints.** Add a breakpoint where the design breaks, not at device widths.
- **Source order = priority order.** On narrow screens elements stack in DOM order, so put the most important first. Avoid visual reordering that breaks keyboard order.
- **Intrinsic layouts first.** `grid-template-columns: repeat(auto-fit, minmax(16rem, 1fr))`, `flex-wrap`, `minmax()`, `clamp()` remove many breakpoints.
- **Every direction must survive 320px.** Display type, overlaps, wide tables and fixed sidebars are the usual failures.

## 2. Breakpoints and container queries

A reasonable starting set (adjust to content): `40rem` (640px), `48rem` (768px), `64rem` (1024px), `80rem` (1280px), `96rem` (1536px). Use `min-width` (mobile-first) or `max-width` consistently, not both mixed randomly.

Container queries make components respond to their slot rather than the viewport:

```css
.card-list { container-type: inline-size; }
.card { display: grid; gap: var(--space-3); }
@container (min-width: 36rem) { .card { grid-template-columns: 160px 1fr; } }
```

Use them for components that appear in both a sidebar and a main column.

## 3. Fluid type and space

```css
:root {
  --step-0: clamp(1rem, .96rem + .2vw, 1.125rem);
  --step-3: clamp(1.75rem, 1.4rem + 1.6vw, 2.75rem);
  --step-6: clamp(2.75rem, 1.6rem + 5.5vw, 6.5rem);
  --gutter: clamp(16px, 4vw, 48px);
  --section: clamp(48px, 10vw, 160px);
}
```

Always mix `rem` with `vw` so browser zoom still scales text (WCAG 1.4.4).

## 4. Reflow recipes for common patterns

| Pattern | Desktop | Tablet | Mobile |
| --- | --- | --- | --- |
| Split-screen hero | 2 columns | 2 columns, smaller media | Stack: copy, action, media |
| Asymmetric grid | 7/5, 8/4 spans | 6/6 | 1 column, lead first |
| Sidebar dashboard | Fixed sidebar | Icon rail | Drawer or bottom bar |
| Data table | Full table | Hide low-priority columns | Horizontal scroll with sticky first column, or card rows if ≤ 5 fields |
| Command center | Many panels | Two columns | Prioritised single column, alerts first |
| Documentation | Nav + content + TOC | Nav drawer + content + TOC | Drawer + content; TOC collapsible on top |
| Comparison | Columns per option | Sticky first column, scroll | One option at a time with switcher |
| Master-detail | Two panes | Two panes, narrower list | List → detail with back |
| Sticky storytelling | Sticky visual | Sticky visual smaller | Inline visual per step, no sticky |
| Magazine grid | Lead + secondary grid | Lead + 2-col | Lead + list |
| Overlapping composition | Overlap | Reduced overlap | No overlap |
| Floating nav | Floating top | Floating top | Bottom bar or menu button |
| Horizontal sections | Buttons + scroll | Scroll + snap | Native swipe + snap |

## 5. Touch, input and viewport details

- Touch targets ≥ 44 × 44px (WCAG 2.5.8 minimum is 24px; 44px is the comfortable target). Space adjacent targets.
- Use `@media (hover: hover) and (pointer: fine)` to add hover-only enhancements; never hide essential actions behind hover.
- Use `svh`/`dvh` for full-height sections on mobile (`min-height: 100svh`), with `vh` fallback.
- Respect safe areas: `padding: env(safe-area-inset-top) …` for fixed bars on notched devices (with `viewport-fit=cover`).
- Inputs at least 16px font size to prevent iOS zoom on focus.
- Images: `srcset`/`sizes`, `<picture>` for art direction, `aspect-ratio` to prevent shift.
- Sticky elements: account for them with `scroll-padding-top` so anchors and focused fields are not hidden.

## 6. Testing checklist

- Widths: 320, 390, 768, 1024, 1280, 1440+. Landscape phone.
- Zoom to 200% and 400% (reflow without horizontal scroll for text content, WCAG 1.4.10).
- Long content: long names, translations (+30% length), empty and overflowing data.
- Keyboard-only on a narrow viewport (menus, drawers).
- If screenshot tooling is available, capture at least one mobile and one desktop width (see `scripts/screenshot.sh`).
