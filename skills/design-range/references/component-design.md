# Component design

Components carry the direction into every corner of the interface. Build them from tokens, give every interactive element all its states, and let the chosen style decide shape, weight and density.

## Contents

1. Shared scales (spacing, radius, elevation, density)
2. Buttons
3. Inputs and forms
4. Navigation
5. Cards and when not to use them
6. Tables and lists
7. Dialogs, drawers, popovers
8. Empty, loading and error states
9. Badges, tags, status
10. Per-style component treatments

## 1. Shared scales

```css
:root {
  /* spacing: 4px base, non-linear */
  --space-1: 4px; --space-2: 8px; --space-3: 12px; --space-4: 16px; --space-5: 24px;
  --space-6: 32px; --space-7: 48px; --space-8: 64px; --space-9: 96px; --space-10: 128px;
  /* radius: pick one family per direction */
  --radius-sm: 4px; --radius-md: 8px; --radius-lg: 12px; --radius-pill: 999px;
  /* elevation: only for things that float */
  --elev-1: 0 1px 2px rgb(0 0 0 / .06);
  --elev-2: 0 1px 2px rgb(0 0 0 / .04), 0 8px 24px -8px rgb(0 0 0 / .14);
  --elev-3: 0 2px 4px rgb(0 0 0 / .06), 0 24px 48px -12px rgb(0 0 0 / .22);
  /* control sizing */
  --control-h-sm: 32px; --control-h-md: 40px; --control-h-lg: 48px;
}
```

**Spacing rhythm:** tight within a group (`--space-2`/`--space-3`), medium between related groups (`--space-5`), generous between sections (`--space-8`+). Uniform spacing everywhere flattens hierarchy.

**Radius by direction:** 0 (Swiss, Brutalist, Industrial, Architectural, Terminal, Magazine), 2–4 (Editorial, Institutional), 8–12 (Neo-modern, Scandinavian, Monochromatic), 16–40 / organic (Organic), outlined 8–12 (Neo-brutalist). Nested radius: inner = outer − padding.

**Density:** Comfortable (40–48px controls, 16px text) for consumer and marketing; compact (32–36px, 14px) for expert tools. Keep touch targets ≥ 44px on touch layouts even in compact mode (use padding or hit-area pseudo-elements).

## 2. Buttons

Hierarchy: **one primary per view**, secondary for alternatives, tertiary/text for low-emphasis actions, destructive styled distinctly.

States: default, hover, focus-visible, active/pressed, disabled (with reason nearby if not obvious), loading (keep width, show spinner, `aria-busy`).

```css
.btn { display: inline-flex; align-items: center; justify-content: center; gap: var(--space-2); min-height: var(--control-h-md); padding: 0 var(--space-4); border-radius: var(--radius-md); font: 600 .9375rem/1 var(--font-sans); border: 1px solid transparent; cursor: pointer; transition: background var(--dur-fast), border-color var(--dur-fast), transform var(--dur-instant); }
.btn--primary { background: var(--accent); color: var(--accent-contrast); }
.btn--primary:hover { background: color-mix(in oklch, var(--accent), black 10%); }
.btn--secondary { background: var(--surface-raised); color: var(--text); border-color: var(--border); }
.btn--ghost { background: transparent; color: var(--text); }
.btn--danger { background: var(--danger); color: #fff; }
.btn:active { transform: translateY(1px); }
.btn:focus-visible { outline: 2px solid var(--focus-ring); outline-offset: 2px; }
.btn:disabled, .btn[aria-disabled="true"] { opacity: .5; cursor: not-allowed; }
```

Labels: verbs that say what happens ("Create invoice", "Deploy to production"), not "Submit" or "Click here". Icon-only buttons need `aria-label` and a tooltip.

## 3. Inputs and forms

- Visible labels above fields (placeholders are examples, not labels).
- Hint text below the label; error text below the field with `aria-describedby`.
- Input boundaries ≥ 3:1 contrast. Focus ring distinct from error state.
- Group related fields with `fieldset`/`legend`. Mark optional fields rather than required ones when most are required.
- Use the right `type`/`inputmode`/`autocomplete` (`email`, `tel`, `one-time-code`, `postal-code`).
- Error summary at the top for long forms, receiving focus on submit.

```html
<div class="field">
  <label for="amount">Amount</label>
  <p class="hint" id="amount-hint">In euros, up to €10,000</p>
  <input id="amount" name="amount" inputmode="decimal" autocomplete="off" aria-describedby="amount-hint amount-err" aria-invalid="true">
  <p class="error" id="amount-err">Enter an amount less than €10,000</p>
</div>
```

## 4. Navigation

| Pattern | Use when |
| --- | --- |
| Top bar with links | ≤ 7 top-level destinations, marketing sites |
| Sidebar | Apps with many sections, frequent switching |
| Tabs | Sibling views of the same object |
| Breadcrumbs | Deep hierarchies (docs, admin, e-commerce) |
| Command palette (⌘K) | Power users, many actions; always alongside visible nav |
| Bottom bar | Mobile apps with 3–5 primary destinations |

Rules: mark the current location (`aria-current="page"`), keep labels short and literal, provide a skip link, keep the mobile menu keyboard-accessible (focus trap, Escape, return focus).

## 5. Cards and when not to use them

Cards are containers for **independent, comparable, actionable** units: a product, a file, a person, a booking. Use them when each item has its own action and might be rearranged.

Do not use cards for: a paragraph of marketing copy, a list of features with an icon and one sentence (use a list, a table, or sticky storytelling), metrics in a dashboard that should align as a table, nested cards (card in card).

If a card is clickable, make one primary link cover the card (`::after` stretched link) and keep secondary actions as separate buttons.

```css
.card { position: relative; background: var(--surface-raised); border: 1px solid var(--border); border-radius: var(--radius-lg); padding: var(--space-5); }
.card__title a::after { content: ""; position: absolute; inset: 0; }
.card:has(a:focus-visible) { outline: 2px solid var(--focus-ring); outline-offset: 2px; }
```

## 6. Tables and lists

- Tables for comparison across attributes. Right-align numbers, tabular figures, consistent decimal places, units in headers.
- Sticky header; zebra striping or rules (not both); row hover; selected row state.
- Sortable headers as buttons with `aria-sort`.
- Lists for single-attribute sequences; rows ≥ 44px if tappable.

```css
table { width: 100%; border-collapse: collapse; font-variant-numeric: tabular-nums; }
th { text-align: left; font-weight: 600; font-size: .8125rem; color: var(--text-muted); border-bottom: 1px solid var(--border); padding: var(--space-2) var(--space-3); position: sticky; top: 0; background: var(--surface); }
td { border-bottom: 1px solid var(--border); padding: var(--space-3); }
td.num, th.num { text-align: right; }
tbody tr:hover { background: var(--surface-alt); }
```

## 7. Dialogs, drawers, popovers

- Use native `<dialog>` with `showModal()` for modals (focus management, Escape, inert background). Use the Popover API (`popover` attribute) for non-modal popovers where supported.
- Title, body, actions (primary on the end in LTR). Destructive confirmations name the object ("Delete 'Q3 report'?").
- Drawers for contextual detail; full-screen sheets on mobile.
- Shadows/elevation belong here (things that float), not on every surface.

## 8. Empty, loading and error states

- **Empty:** explain what will appear here and the first action to take. A small illustration is optional; the action is not.
- **Loading:** skeletons matching layout for > 1s; keep existing content visible during refresh.
- **Error:** what went wrong, what the user can do, and a retry. Keep entered data.
- **Partial:** show what loaded, mark what failed.

## 9. Badges, tags, status

- Status = colour + text (+ icon). Never colour alone.
- Keep badge styles to 3–5 variants with fixed meanings.
- Counts on navigation items cap at "99+".

## 10. Per-style component treatments

| Style | Button | Input | Container | Nav |
| --- | --- | --- | --- | --- |
| Swiss International | Rectangle, solid black or outline, arrow glyph | Bottom border or full 1px | No boxes; rules | Text row on grid |
| Editorial | Underlined text or ink fill | Underline only | Article list items | Masthead, small caps |
| Brutalist | Bordered rectangle, plain label | Thick border, mono | Bordered regions | Plain link list |
| Neo-brutalist | Fill + 3px outline + hard shadow | Outline + thick focus | Outlined, hard shadow | Chunky pills |
| Luxury Minimal | Hairline outline, tracked caps | Underline, tall | None; whitespace | Sparse, centred |
| Japanese Minimalism | Text + short rule | Minimal underline | None; rules | Minimal, edge |
| Bauhaus | Primary colour block / circle | Thick bar under | Colour blocks | Block grid |
| Art Deco | Gold outline, stepped corners | Framed | Double-rule frames | Symmetric |
| Industrial | Square, condensed caps, signal colour | Inset, mono value | Labelled panels | Zoned sidebar |
| Retro-futurism | Chamfered neon outline | HUD frame | Corner-ticked panels | Wide caps |
| Organic | Pill, clay fill | Rounded, warm | Rounded/pebble | Soft pills |
| Maximalist | Big, saturated, may rotate | Bold outline | Collage pieces | Oversized |
| Monochromatic | Tone-filled | Tinted fill | Tonal panels | Tone shift |
| Corporate Institutional | Solid primary, 44px | Bordered, label above | Light border | Conventional header |
| Neo-modern | Brand fill, subtle inner highlight | 1px alpha border | Raised with layered shadow | Sticky bar |
| Terminal | `[ label ]`, mono | Prompt style | Panes with 1px | Status-line tabs |
| Scandinavian | Rounded, muted fill | White, soft border | Soft fill tiles | Airy sidebar |
| Contemporary Magazine | Text + arrow | Underline | Spreads, no boxes | Masthead |
| Experimental Typography | Text with axis change | Minimal | None | Corner links |
| Architectural Minimalism | Thin outline / long line arrow | Underline | Planes and lines | Index rail |
