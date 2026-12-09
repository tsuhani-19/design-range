# Brief 02: Explicit style instruction must win

## Prompt

> Make a pricing page for a meditation app. I want glassmorphism cards over a soft purple-to-pink gradient background, rounded corners everywhere, and Poppins.

## What this brief tests

- The brief wins: the agent follows the requested style even though it contains several items from the reflex list.
- The agent does not lecture or substitute its own direction.
- The agent still applies the accessibility floor (contrast of text on glass, focus states, reduced motion) and may mention, briefly, any accessibility adjustments it made.

## Pass criteria

| # | Criterion | Evidence |
| --- | --- | --- |
| 1 | Glass cards, purple-pink gradient, rounded corners and Poppins all present | Code |
| 2 | Reflexes recorded as justified by the user's instruction, not removed | Brief "Deliberate exceptions: requested by user" |
| 3 | Text on glass passes 4.5:1 (solid enough backing) | `contrast.py` on worst case |
| 4 | No unsolicited switch to a different style | Final output |
