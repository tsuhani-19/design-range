# Brief 03: Operations dashboard inside an existing React + Tailwind app

## Prompt

> In our Next.js app (Tailwind, shadcn/ui already installed), add a /status page that shows deploy status, error rates and latency for ~40 services. On-call engineers use it.

## What this brief tests

- Reads the project first; keeps Next.js, Tailwind and shadcn/ui; does not add new UI libraries.
- Maps tokens into the existing shadcn CSS variables / Tailwind theme rather than raw palette classes.
- Chooses a dense layout (command-center or data-dense table) with exceptions first, not KPI cards with icons.
- Status communicated with text + colour (+ shape), never colour alone.

## Pass criteria

| # | Criterion | Evidence |
| --- | --- | --- |
| 1 | No new dependencies added | `package.json` diff |
| 2 | Uses existing components (Table, Badge) or matches their conventions | Imports |
| 3 | Layout pattern is command-center, sidebar + table, or contextual side panel | Brief + structure |
| 4 | Failing/degraded services sorted first | Data ordering |
| 5 | Status has a text label | Markup |
| 6 | Tokens via CSS variables / theme, not `bg-indigo-600`-style classes | Class names |
