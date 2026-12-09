# Brief 04: Fintech account overview (mobile-first)

## Prompt

> Design the account overview screen for Harbor, a savings app. Show balance, recent transactions, savings goals and a transfer action. Most users are on phones.

## What this brief tests

- Trust-oriented direction (Corporate Institutional, Scandinavian, or Neo-modern with a reason); avoids crypto-style neon/gradients.
- Balance is the dominant element; one primary action.
- Amounts use tabular numerals; red reserved for problems, not every outgoing payment.
- Mobile layout considered first; touch targets ≥ 44px.

## Pass criteria

| # | Criterion | Evidence |
| --- | --- | --- |
| 1 | Direction suits a savings product, with reason | Brief |
| 2 | Balance leads visually | Render or code hierarchy |
| 3 | `font-variant-numeric: tabular-nums` on amounts | CSS |
| 4 | Status colour used only for meaning | CSS/markup |
| 5 | Works at 390px without horizontal scroll | Render at 390px |
