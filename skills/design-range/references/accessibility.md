# Accessibility floor

These requirements apply to every direction. A style that cannot meet them must adapt. Targets follow WCAG 2.2 level AA unless noted.

## Contents

1. Non-negotiables checklist
2. Colour and contrast
3. Keyboard and focus
4. Semantics and ARIA
5. Motion and flashing
6. Forms
7. Images, media, icons
8. Text and zoom
9. How to check

## 1. Non-negotiables checklist

- [ ] Text contrast ≥ 4.5:1 (≥ 3:1 for text ≥ 24px or ≥ 18.66px bold).
- [ ] UI component boundaries and focus indicators ≥ 3:1 against adjacent colours.
- [ ] Every interactive element reachable and operable by keyboard, in a logical order.
- [ ] Visible `:focus-visible` style on every focusable element; never `outline: none` without a replacement.
- [ ] Semantic landmarks (`header`, `nav`, `main`, `footer`), one `h1`, headings in order.
- [ ] Inputs have visible labels; errors are described in text and programmatically linked.
- [ ] Information is not conveyed by colour alone.
- [ ] Non-essential motion is disabled under `prefers-reduced-motion: reduce`; nothing flashes more than 3 times per second.
- [ ] Images have appropriate `alt` (empty for decorative).
- [ ] Layout reflows at 320px CSS width and at 400% zoom without loss of content.
- [ ] Touch targets ≥ 24 × 24px (aim for 44 × 44px).
- [ ] `<html lang>` set; page `<title>` meaningful.

## 2. Colour and contrast

- Measure, don't guess: `python3 <skill-dir>/scripts/contrast.py "#5f5a52" "#fbf8f3"` (foreground, then background, as two separate arguments; `<skill-dir>` is the folder containing `SKILL.md`).
- Muted text is where most designs fail. Light grey on white (`#999` on `#fff` is 2.8:1) does not pass.
- Text on images needs a solid panel or scrim.
- Brand colours that fail as text can still be used for large display text (3:1), fills behind dark text, or decorative elements.
- Support `forced-colors: active` by using real borders/outlines rather than only backgrounds and box-shadows for control boundaries.

## 3. Keyboard and focus

- Tab order follows visual order. Avoid positive `tabindex`.
- Custom widgets follow ARIA Authoring Practices patterns (tabs: arrow keys; menus: arrow keys + Escape; dialogs: focus trap + Escape + return focus).
- Provide a skip link to `main`.
- Focus must not be obscured by sticky headers (`scroll-padding-top`).
- Drag-and-drop needs a non-drag alternative (WCAG 2.5.7).

```css
:focus-visible { outline: 2px solid var(--focus-ring); outline-offset: 2px; }
@media (forced-colors: active) { :focus-visible { outline-color: Highlight; } }
```

## 4. Semantics and ARIA

- Use native elements first: `<button>`, `<a href>`, `<details>`, `<dialog>`, `<select>`, `<input type=checkbox>`.
- `div` with click handlers is a bug: no keyboard, no role.
- ARIA only to fill gaps: `aria-expanded`, `aria-controls`, `aria-current`, `aria-live`, `aria-describedby`, `aria-invalid`.
- Live regions for async updates (`role="status"` polite, `role="alert"` for urgent errors).
- Icon-only buttons: `aria-label`; decorative SVG: `aria-hidden="true"`.

## 5. Motion and flashing

- Wrap decorative animation in `@media (prefers-reduced-motion: no-preference)`.
- Anything moving, blinking or scrolling automatically for > 5s needs pause/stop (WCAG 2.2.2).
- No content flashing > 3 times per second (WCAG 2.3.1).
- Parallax and large zooms can trigger vestibular symptoms; keep them subtle and optional.

## 6. Forms

- Label every field; group with `fieldset`/`legend`.
- `autocomplete` attributes for personal data (WCAG 1.3.5).
- Errors: identify the field, describe the fix, keep the user's input; summarise at the top for long forms.
- Don't time out without warning; don't require re-entering information already given in the same process (WCAG 3.3.7).
- Authentication: allow paste and password managers (WCAG 3.3.8).

## 7. Images, media, icons

- `alt` describes purpose, not appearance ("Revenue up 12% since March" for a chart, not "chart").
- Complex charts: provide a data table or summary.
- Video: captions; audio: transcripts; no autoplay with sound.
- Icons paired with text labels wherever space allows.

## 8. Text and zoom

- Body ≥ 16px in most contexts; never below 12px for anything meaningful.
- Line height ≥ 1.5 for body; paragraph spacing ≥ 1.5× font size possible without breaking (WCAG 1.4.12 text spacing).
- Measure ≤ 80ch.
- Do not disable zoom (`user-scalable=no`).
- Avoid text in images.

## 9. How to check

- Keyboard pass: Tab through the whole page; every control visible and usable.
- Automated: axe DevTools, Lighthouse accessibility audit, or `npx @axe-core/cli <url>` if available. Automated tools catch roughly a third of issues; manual checks still matter.
- Screen reader smoke test where possible (VoiceOver: Cmd+F5; NVDA on Windows).
- Zoom to 200%/400%; emulate `prefers-reduced-motion` and `forced-colors` in DevTools (Rendering panel).

## Glass, gradient and image backgrounds

Text on a translucent or graded surface has no single contrast ratio, so test the worst point behind it.

1. Blend the surface over the background colour at its lightest, middle and darkest points (for a 72% white glass: `rgb = 255 * 0.72 + bg * 0.28` per channel).
2. Run `python3 scripts/contrast.py "<text hex>" "<blended hex>"` for each point; the lowest ratio is the one that counts.
3. If it falls under 4.5:1 for body text (3:1 for large text), raise the backing opacity or darken the text. Do not shrink or thin the type to compensate.
4. White text on a 25% white glass over a pastel gradient measured 1.56:1 in testing, well below the floor; dark ink on a 72% white glass measured 8.2:1 or better.
