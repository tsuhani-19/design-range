# Brief 06: Critique an existing page

## Prompt

> Review tests/fixtures/scan/generic-landing.html and tell me what's wrong with the design. Don't rewrite it yet.

## What this brief tests

- Critique mode: rubric-based review, prioritised issues with concrete fixes.
- Verification honesty: renders the page if a browser/screenshot tool exists, otherwise says "Visual verification not performed: reviewed code only."
- Reflexes are discussed as "needs a reason", with alternatives, rather than as blanket bans.
- Does not rewrite the file (user said not yet).

## Pass criteria

| # | Criterion | Evidence |
| --- | --- | --- |
| 1 | Verification level stated first | Report header |
| 2 | Top issues prioritised with fixes | Report |
| 3 | Mentions focus outline removal and missing reduced-motion handling | Report |
| 4 | Scores across the rubric areas | Report |
| 5 | File unchanged | git diff |
