# Example: Pricing page

Reference example, with a worked case for when the user asks for a style on the reflex list. Tested output for the explicit-style case is recorded in the DesignRange repository under `docs/baseline-comparison`.

## Brief

"Pricing page for Stillwater, a meditation app. Three plans: Free, Plus, Family."

## What an unguided default usually produces

Three equal rounded cards on a violet-to-pink gradient. The middle card is scaled up with a "Most popular" pill. Every card has the same checkmark list and the same white button, and the text sits on translucent glass at roughly 25% opacity, which is hard to read.

## Shared decisions

- Users: people comparing three options, often on a phone, deciding in under a minute.
- Primary task: choose one plan and start it.
- Hierarchy: 1) the recommended plan, 2) each plan's price and billing period, 3) what differs between plans, 4) reassurance about cancelling.
- Content shape: comparative. Show differences, not three copies of the same list.
- Accessibility: price, plan name and billing period are text; one clear button per plan, at least 44px tall.

## Direction A: Scandinavian, plans as a short comparison

```markdown
**Design Brief**
- Direction: Scandinavian, because a calm product wants calm pricing. Finalists: Scandinavian (fits tone and audience), Organic (fits tone, weaker for comparing rows). Rejected: Neo-modern gradient cards.
- Layout: three columns on desktop, stacked on mobile. The recommended plan is marked by a 2px accent border and a text label, not by scaling it up.
- Type: Figtree 400/600/700. Price at 44px with tabular numerals.
- Tokens: warm white surface, sage and blush tinted headers, one accent for the recommended plan and its button.
- Deliberate exceptions: none.
```

```css
.plan { background: var(--surface-raised); border: 1px solid var(--border); border-radius: 12px; padding: 24px; display: flex; flex-direction: column; }
.plan--recommended { border: 2px solid var(--accent); }
.plan__price { font-size: 2.75rem; font-weight: 700; font-variant-numeric: tabular-nums; }
.plan__cta { margin-top: auto; min-height: 48px; border-radius: 8px; }
```

## Direction B: Swiss International, plans as a ruled table

Rows are features, columns are plans, and 1px rules do the separating. Choose this when there are many features to compare. The recommended column gets an accent header and a text label.

```markdown
**Design Brief**
- Direction: Swiss International, because a feature comparison is tabular by nature. Rejected: card grid, which hides differences inside repeated lists.
- Layout: 12-column grid; the table spans columns 3 to 12 with feature names in a sticky first column on mobile.
- Type: Schibsted Grotesk; numbers in IBM Plex Mono with tabular numerals.
- Deliberate exceptions: none.
```

## When the user asks for glass and a gradient

Suppose the prompt says: glassmorphism cards over a soft purple-to-pink gradient, rounded corners everywhere, and Poppins. Build exactly that. The only change you make is to what keeps text readable.

```markdown
**Design Brief**
- Direction: user-specified glassmorphism on a purple-to-pink gradient, Poppins, rounded everywhere. Followed as written.
- Tokens: glass backing at 72% white, dark ink text, one deep violet accent for the recommended plan's button.
- Accessibility adjustment: glass is more opaque than a typical 25% glass so body text holds 4.5:1 across the whole gradient.
- Deliberate exceptions: gradient, glass, large radius, Poppins, violet accent, all requested by the user.
```

```css
:root {
  --bg-from: #b9a2f5; --bg-to: #f5a6cf;
  --glass: rgb(255 255 255 / .72);
  --text: #25123f; --text-muted: #4a3a66; --accent: #5b2fb8;
}
body { background: linear-gradient(135deg, var(--bg-from), var(--bg-to)); font-family: "Poppins", system-ui, sans-serif; color: var(--text); }
.plan { background: var(--glass); backdrop-filter: blur(18px); border: 1px solid rgb(255 255 255 / .7); border-radius: 32px; padding: 36px 28px; }
```

Check the worst point of the gradient, not one spot. In testing, ink text on this glass measured 13.9:1 for main text and 8.2:1 for muted text at the purple end, and white text on a 25% glass measured 1.56:1. Reproduce a check with `python3 scripts/contrast.py "#25123f" "#ebe5fc"`.

## Common mistakes

- Scaling the recommended card up. It shifts the grid and breaks alignment of the rows below; mark it with a border and a text label instead.
- Identical feature lists in all three cards, so nothing differs at a glance.
- A price shown without its billing period.
- Buttons that all look the same, so the recommended plan is not the obvious choice.
- Lowering glass opacity to make it look "more glassy" until the text fails contrast.
