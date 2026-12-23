# Keeping the direction: DESIGN.md

A design decision only helps if it survives the next page. The agent does not remember earlier sessions, so the memory is a file in the project: `DESIGN.md` at the project root. The first brief writes it. Every later page reads it and extends it. Without it, each session re-decides and the product slowly drifts into four slightly different looks.

## Contents

1. [When to write it](#when-to-write-it)
2. [Where it lives](#where-it-lives)
3. [When it already exists](#when-it-already-exists)
4. [Template](#template)
5. [Changing the direction](#changing-the-direction)
6. [What does not belong in it](#what-does-not-belong-in-it)

## When to write it

- **Real project** (it has a `package.json`, a `.git` folder or a framework config): write `DESIGN.md` right after the Design Brief, and say so in one line. No question first. Earlier versions only offered to save it, and in testing nothing was saved, so the next session re-picked a style.
- **Bare folder with one file** (a quick one-page request): offer it in one line at the end, because the user may build more pages here. Do not write it unasked.
- **User says it is a throwaway** ("just a mock", "quick sketch"), or Quick mode on a single component: do not write it.
- **The project already has a design-system document:** read that instead and do not create a second source of truth.

## Where it lives

Look for an existing source first, in this order, and use the first that exists:

1. `DESIGN.md` at the repository root
2. `docs/DESIGN.md` or `docs/design.md`
3. A design-system section in `CLAUDE.md`, `AGENTS.md` or `README.md`
4. Token files: `tokens.json`, `*.tokens.json`, `theme.ts`, `tailwind.config.*`, a `@theme` block, `:root` variables in the global stylesheet

If none exist, create `DESIGN.md` at the root.

Tokens stay in code (CSS variables, theme file). `DESIGN.md` names their roles and says where they live. Do not copy every value into both places: they will disagree within a week. `scripts/tokens.py FILE --format dtcg` exports the tokens when a tool needs JSON.

## When it already exists

1. Read it before anything else. It is the direction. Treat it like an explicit user brief: do not re-run the matrix or choose a new style.
2. Write a **page delta** brief, not a full one: the page's primary task, hierarchy, layout pattern, any new component, and any token the page needs that does not exist yet. Start it with `Direction: from DESIGN.md (<style>)` so the user can see the memory was used.
3. Reuse its tokens, type, radius and spacing. Add to them only when the page truly needs something new, and record the addition.
4. In Explore mode, explore *within* the direction (three layouts, three treatments of the new component) unless the user asks to revisit the direction itself.
5. Update `DESIGN.md` after building: add the page under "Pages built", add new tokens or components, add a line to the log if a decision changed.
6. If the request conflicts with the file (for example "make this page playful" in a calm product), say so in one line. A user who asks for a different look is changing the direction: see below. Never drift silently.
7. If the existing file conflicts with the accessibility floor (for example a muted text colour under 4.5:1), fix the token, say so in one line and log it.

## Template

Keep it under about 80 lines: it is read at the start of every design task, so every line costs context. Tokens are roles, not a dump of every value.

```markdown
# Design direction

Status: current · Updated: YYYY-MM-DD · Maintained by the design-range skill
Tokens live in: <path, for example src/styles/tokens.css (:root and [data-theme="dark"])>

## Direction
- Style: <style>, because <reason>. Rejected: <style>, because <reason>.
- Boldness: quiet | balanced | bold. Signature move (bold only): <one line>.
- Product / users / main task: <one line each>.

## Tokens
- Surface <hex> · raised <hex> · text <hex> · muted text <hex> (<ratio>:1) · border <hex>
- Accent <hex> (<role>) · accent contrast <hex> · danger <hex> · focus ring <hex>
- Radius <scale> · spacing <scale> · shadow <rule>

## Type
- Display <family>, text <family>, mono <family or none> · scale <ratio> · measure <ch>

## Layout and components
- Patterns in use: <names> · navigation: <how>
- Components: <button, card, table... and any rule that is not obvious>

## Deliberate exceptions
- <reflex, reason> or "none". Add `dr-allow: <signal>` in the code comment so the scanner agrees.

## Pages built
- <route or file>: <pattern, one line>

## Log
- YYYY-MM-DD: <what changed and why>
```

## Changing the direction

A direction change is a product decision. When the user asks for one:

- Say that it is a direction change, make it, and log it: "Changed from X to Y because the user asked."
- List what has to change (tokens, components, pages) before touching code.
- Change tokens first, then shared components, then pages, so the switch is consistent.

## What does not belong in it

- Generic advice ("use good contrast"). That lives in this skill.
- Full token dumps, component source or screenshots.
- Anything secret, or internal URLs that should not sit in the repository.

## Why a file and not memory

A file is visible to the user, lives in version control, can be edited by hand, and works the same in every agent that reads the repo. Nothing here depends on a particular product's memory feature.
