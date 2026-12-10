# Design critique

A structured review after building, or on request. The critique is only as honest as what you actually looked at, so state your verification level first.

## Contents

1. Verification levels
2. How to render and look
3. Rubric (11 areas)
4. Report format
5. Fixing: what to change directly, what to suggest

## 1. Verification levels

| Level | What you did | Statement to include |
| --- | --- | --- |
| **Rendered** | Viewed screenshots or a live page at desktop and mobile widths | "Visual review performed on rendered output at <widths>." |
| **Partially rendered** | Viewed one width, or only part of the page | "Visual review performed at <width> only; <what> not checked." |
| **Code only** | Read the code; no rendering available | "Visual verification not performed: reviewed code only." |

Never write "looks great", "visually balanced" or similar about a page you did not see.

## 2. How to render and look

Use the first that is available:

1. **Browser automation tools** in your environment (e.g. a browser MCP, Claude in Chrome, Playwright MCP): open the page, take screenshots at ~1440px and ~390px wide, scroll through.
2. **Playwright or Puppeteer** already in the project: a short script that screenshots the route at two widths.
3. **Headless Chrome/Chromium on the machine:** `scripts/screenshot.sh <url-or-file> [out-dir]` (this skill's helper) captures 1440 and 390 widths. If Playwright is installed, `scripts/check_render.py <url-or-file>` also reports overflow, collapsed grids, small touch targets and fonts that failed to load; run it before you read the screenshots, then look at them anyway.
4. **Dev server + user:** if none of the above exist, ask the user to look, or offer to install a tool, and state that you reviewed code only.

When reviewing a screenshot, look at it as a user would: what do you see first, second, third? Is the primary action obvious? Does anything look broken, cramped or misaligned? Then go through the rubric.

## 3. Rubric

Score each area 1–3 (1 = problem, 2 = acceptable, 3 = strong) and note evidence.

| Area | Questions |
| --- | --- |
| **Visual identity** | Is the direction recognisable and specific to this product? Would swapping the logo make it someone else's site? Are type, colour, layout from the same system? |
| **Typography** | Clear scale with real contrast? Readable body (size, line height, measure ≤ 75ch)? Intentional families, properly loaded, with fallbacks? Tracking right for size? |
| **Layout hierarchy** | One dominant element per view? Reading order matches importance? Layout pattern suits content shape? Alignment to a grid? |
| **Colour consistency** | All colours from tokens? Accent used for one role? States consistent? Dark mode (if any) coherent? |
| **Spacing** | Spacing from a scale? Rhythm (tight within groups, generous between)? No cramped or floating elements? |
| **Component consistency** | Same component looks and behaves the same everywhere? Radius/shadow/border language consistent with the direction? All states present? |
| **Background composition** | Background supports content? Text contrast holds over it? Any decoration without purpose? |
| **Accessibility** | Contrast (measured), focus visibility, keyboard path, semantics, alt text, reduced motion, target sizes. |
| **Responsive behaviour** | Works at 320–390px? Nothing overflows? Priority content first? Touch targets? Tables handled? |
| **Interaction quality** | Hover/focus/active/disabled/loading/empty/error states exist and are clear? Feedback for actions? Motion purposeful? |
| **Performance** | Font files count and size, image formats and dimensions, heavy effects (blur, backdrop-filter, canvas), layout shift risks, unnecessary JS. |

Also run the [anti-repetition self-check](design-anti-patterns.md#4-self-check-before-delivery).

## 4. Report format

Keep it short and actionable. Lead with the verification level and the top issues.

```markdown
**Design review** — Visual review performed on rendered output at 1440px and 390px.

Top issues
1. [Hierarchy] Hero headline and section headings are both ~40px; the page has no clear lead. → Raise hero to clamp(56px, 8vw, 104px), drop h2 to 32px.
2. [Accessibility] Muted text #9a9a9a on #fafafa is 2.7:1. → Use #5e5e5e (6.2:1).
3. [Responsive] Pricing table overflows at 390px. → Sticky first column + horizontal scroll.

Scores: identity 2 · type 1 · hierarchy 1 · colour 3 · spacing 2 · components 2 · background 3 · a11y 1 · responsive 1 · interaction 2 · performance 2

Fixed in this pass: 1, 2, 3.
Suggestions (judgement calls, not applied): replace the three feature cards with a sticky storytelling section showing the product.
```

## 5. Fixing: what to change directly, what to suggest

Fix directly (clear defects): contrast failures, missing focus styles, overflow and broken responsive layouts, missing states, inconsistent token use, heading order, missing labels/alt, obviously cramped spacing.

Suggest, don't impose (judgement calls): changing the direction, swapping fonts, restructuring layout, removing content, adding motion. Apply them if the user asked for improvements generally and the change is clearly better; otherwise list them.

After fixing, re-render (if possible) and confirm the fixes visually, updating the verification statement.
