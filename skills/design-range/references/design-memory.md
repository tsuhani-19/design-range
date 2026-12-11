# Keeping the direction: DESIGN.md

A design decision only helps if it survives the next page. The agent does not remember earlier sessions, so the memory is a file in the project: `DESIGN.md` at the project root. The first brief writes it. Every later page reads it and extends it.

## When to write it

- **Real project** (it has a `package.json`, a `.git` folder or a framework config): write `DESIGN.md` right after the Design Brief, and say so in one line. No question first.
- **Bare folder with one file** (a quick one-page request): offer it in one line at the end, because the user may build more pages here. Do not write it unasked.
- **User says it is a throwaway** ("just a mock", "quick sketch"): do not write it.

## When it already exists

1. Read it before anything else. It is the direction. Do not re-run the matrix or choose a new style.
2. Write a **page delta** brief, not a full one: the page's primary task, hierarchy, layout pattern, any new component, and any token the page needs that does not exist yet.
3. Reuse its tokens, type, radius and spacing. Add to them only when the page truly needs something new, and record the addition.
4. Update `DESIGN.md` after building: add the page under "Pages built", add new tokens or components, add a line to the log if a decision changed.
5. If the user asks for a different look, that is a direction change. Say so, make it, and log it: "Changed from X to Y because the user asked." Never drift silently.
6. If the existing file conflicts with the accessibility floor (for example a muted text colour under 4.5:1), fix the token, say so in one line and log it.

## Template

Keep it under about 80 lines. Tokens are roles, not a dump of every value.

```markdown
# Design direction

Status: current · Updated: YYYY-MM-DD · Maintained by the design-range skill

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
- <reflex, reason> or "none"

## Pages built
- <route or file>: <pattern, one line>

## Log
- YYYY-MM-DD: <what changed and why>
```

## Why a file and not memory

A file is visible to the user, lives in version control, can be edited by hand, and works the same in every agent that reads the repo. Nothing here depends on a particular product's memory feature.
