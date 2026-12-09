# Motion and interaction

Motion should explain, confirm or direct attention. If it does none of these, leave it out. Every animation must have a reduced-motion behaviour.

## Contents

1. When motion helps and when to avoid it
2. Timing and easing tokens
3. Patterns (10) with code
4. Reduced motion
5. Performance rules

## 1. When motion helps and when to avoid it

Useful:
- **Feedback:** a press, a save, an error, a copy-to-clipboard confirmation.
- **Continuity:** showing where something came from or went (panel slides from the button that opened it).
- **State change:** expanding, sorting, filtering; animating the change helps users track it.
- **Attention:** a single, important change (new alert) when the user is elsewhere on the page.
- **Brand expression:** one orchestrated moment (hero entrance) in directions that call for it.

Avoid:
- Entrance animations on every section as the user scrolls ("fade-up everything").
- Animating content users need to read immediately (delayed text, typewriter for key copy).
- Looping decorative motion near reading content.
- Parallax on text; scroll-jacking.
- Motion in dense tools where speed matters more than delight.

## 2. Timing and easing tokens

```css
:root {
  --dur-instant: 80ms;   /* press, toggle */
  --dur-fast: 150ms;     /* hover, focus, small state */
  --dur-base: 240ms;     /* expand, panel, dropdown */
  --dur-slow: 400ms;     /* page-level transition, large reveals */
  --ease-out: cubic-bezier(.2, .8, .2, 1);      /* entering, responding */
  --ease-in: cubic-bezier(.4, 0, 1, 1);         /* exiting */
  --ease-in-out: cubic-bezier(.6, 0, .4, 1);    /* moving between positions */
  --ease-linear: linear;                         /* progress, continuous */
}
```

Direction sets the character: Industrial and Terminal are fast and linear; Luxury and Japanese are slow and soft; Neo-brutalist is snappy; Retro-futurism drifts. Distance matters: larger movements need slightly longer durations.

## 3. Patterns

### 3.1 Hover interactions

Signal interactivity; do not move layout. Prefer colour, underline, background, or small translate on transform.

```css
.link { text-decoration-line: underline; text-decoration-thickness: 1px; text-underline-offset: .2em; transition: text-decoration-thickness var(--dur-fast) var(--ease-out), color var(--dur-fast); }
.link:hover { text-decoration-thickness: 2px; color: var(--accent); }
.row:hover { background: var(--surface-alt); }
```

Hover must never be the only way to reveal essential actions (touch has no hover); show them on focus too.

### 3.2 Focus states

Always visible, high contrast, not animated away. Use `:focus-visible`.

```css
:focus-visible { outline: 2px solid var(--focus-ring); outline-offset: 2px; }
.btn:focus-visible { outline: 2px solid var(--focus-ring); outline-offset: 3px; }
```

### 3.3 Loading states

- < 300ms: show nothing (avoid flicker). 300ms–2s: spinner or inline progress. > 2s: skeleton or determinate progress with a message.
- Skeletons mirror final layout; shimmer is optional and must stop under reduced motion.

```css
.skeleton { background: var(--surface-alt); border-radius: 4px; }
@media (prefers-reduced-motion: no-preference) {
  .skeleton { background: linear-gradient(90deg, var(--surface-alt) 0 40%, var(--surface-raised) 50%, var(--surface-alt) 60% 100%) 0 0 / 300% 100%; animation: shimmer 1.4s linear infinite; }
}
@keyframes shimmer { to { background-position: -150% 0; } }
```

Use `aria-busy="true"` on the region being loaded and announce completion if it matters.

### 3.4 Page transitions

Use the View Transitions API for same-document or cross-document (MPA) transitions, progressively enhanced.

```css
@view-transition { navigation: auto; }   /* cross-document, where supported */
::view-transition-old(root), ::view-transition-new(root) { animation-duration: var(--dur-base); }
@media (prefers-reduced-motion: reduce) { ::view-transition-group(*), ::view-transition-old(*), ::view-transition-new(*) { animation: none !important; } }
```

```js
// same-document (SPA) update
if (document.startViewTransition) document.startViewTransition(() => render(next)); else render(next);
```

In frameworks, use the router's own hooks where they exist (for example SvelteKit's `onNavigate`, Vue's `<Transition>`/`<RouterView>` slot, or a `startViewTransition` call around a client-side navigation in React), keeping transitions short.

### 3.5 Scroll reveals

Use once, sparingly, for content that benefits from staged entry (a sequence of steps), not for every section. Content must be visible without JS.

```css
@media (prefers-reduced-motion: no-preference) {
  @supports (animation-timeline: view()) {
    .reveal { animation: reveal linear both; animation-timeline: view(); animation-range: entry 10% cover 30%; }
  }
}
@keyframes reveal { from { opacity: 0; translate: 0 24px; } }
```

### 3.6 Micro-interactions

Small confirmations: copy button turns into a check, toggle knob slides, like count ticks.

```js
async function copy(btn, text) {
  await navigator.clipboard.writeText(text);
  btn.dataset.state = "copied"; btn.setAttribute("aria-label", "Copied");
  setTimeout(() => { btn.dataset.state = ""; btn.setAttribute("aria-label", "Copy command"); }, 1600);
}
```

```css
.copy[data-state="copied"] .icon-copy { display: none; }
.copy .icon-check { display: none; } .copy[data-state="copied"] .icon-check { display: inline; }
```

Pair with a polite live region (`<span role="status">`) for screen readers.

### 3.7 Expandable panels

Animate height without layout thrash: use `<details>` with `interpolate-size` (progressive), or grid-rows trick.

```css
.disclosure__body { display: grid; grid-template-rows: 0fr; transition: grid-template-rows var(--dur-base) var(--ease-out); }
.disclosure[aria-expanded="true"] + .disclosure__body, .disclosure__body.is-open { grid-template-rows: 1fr; }
.disclosure__body > div { overflow: hidden; }
```

The trigger is a `<button aria-expanded aria-controls>`.

### 3.8 Animated navigation

Indicator that slides to the active tab; mobile menu that opens from its trigger.

```css
.tabs { position: relative; display: flex; }
.tabs__indicator { position: absolute; bottom: 0; height: 2px; background: var(--accent); left: var(--x); width: var(--w); transition: left var(--dur-base) var(--ease-in-out), width var(--dur-base) var(--ease-in-out); }
```

Set `--x`/`--w` from the active tab's `offsetLeft`/`offsetWidth` in JS. Mobile menus: trap focus while open, close on Escape, return focus to the trigger.

### 3.9 Progress indicators

Determinate when you know progress; indeterminate only when you do not.

```html
<div role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="42" aria-label="Uploading report.pdf" class="progress"><span style="--p: 42%"></span></div>
```

```css
.progress { height: 6px; background: var(--surface-alt); border-radius: 3px; overflow: hidden; }
.progress span { display: block; height: 100%; width: var(--p); background: var(--accent); transition: width var(--dur-base) var(--ease-linear); }
```

Reading progress bars on long articles are fine; step indicators for wizards ("Step 2 of 4").

### 3.10 Meaningful feedback states

Success, error, warning, info: text first, colour and icon support it, motion optional.

- Inline validation after blur or submit, not on every keystroke.
- Errors: describe the problem and the fix ("Enter a date in the past, like 12 3 2024").
- Toasts for non-blocking confirmations (auto-dismiss ≥ 5s, pausable, not for errors that need action).
- A gentle shake on invalid submit is acceptable only with reduced-motion fallback and a text error.

## 4. Reduced motion

`prefers-reduced-motion: reduce` means remove non-essential movement, not all feedback. Keep opacity changes and colour changes; remove translation, scaling, parallax, auto-playing loops.

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: .01ms !important; animation-iteration-count: 1 !important; transition-duration: .01ms !important; scroll-behavior: auto !important; }
}
```

The global reset above is a safety net; better to write motion inside `@media (prefers-reduced-motion: no-preference)` blocks so the default is still. Auto-playing video or animation longer than 5 seconds needs a pause control.

## 5. Performance rules

- Animate `transform` and `opacity` (compositor-friendly). Avoid animating `width`, `height`, `top`, `left`, `box-shadow`, `filter` on large elements.
- `will-change` only during the animation, not permanently.
- Avoid scroll listeners for effects; use `IntersectionObserver` or scroll-driven animations.
- Avoid heavy animation libraries for a few transitions; CSS covers most needs. If the project already uses Framer Motion / Motion One / GSAP, use it rather than adding another.
- Test on a throttled CPU (DevTools 4× slowdown).
