# Color systems and design tokens

Colour is a system of roles, not a list of hex codes. Decide the strategy, build ramps, assign semantic tokens, check contrast, and let components use only the tokens.

## Contents

1. Token architecture
2. Strategies with example tokens (11)
3. Building ramps (OKLCH)
4. Dark mode
5. Data visualisation colour
6. Contrast checklist
7. Applying tokens in common stacks

## 1. Token architecture

Three layers:

1. **Primitives:** the raw ramps (`--blue-600`, `--stone-100`). Never referenced by components directly.
2. **Semantic tokens:** roles (`--surface`, `--text-muted`, `--accent`, `--border`, `--danger`). Components use these.
3. **Component tokens (optional):** for complex components (`--button-primary-bg`), mapped to semantic tokens.

Minimum semantic set:

| Token | Role |
| --- | --- |
| `--surface` | Page background |
| `--surface-alt` | Section or zebra background |
| `--surface-raised` | Cards, popovers, inputs |
| `--text` | Primary text (≥ 7:1 on surface preferred, 4.5:1 minimum) |
| `--text-muted` | Secondary text (≥ 4.5:1) |
| `--border` | Dividers, input borders (≥ 3:1 for input boundaries) |
| `--accent` | Primary action and selection |
| `--accent-contrast` | Text/icon on accent |
| `--focus-ring` | Focus indicator (≥ 3:1 against adjacent colours) |
| `--success` / `--warning` / `--danger` / `--info` | Status, always paired with text or icon |

Rules: no raw hex inside components; name by role not by colour (`--accent`, not `--purple`); one accent role per view unless the direction calls for more.

## 2. Strategies with example tokens

Each block lists primitives then the semantic mapping. Ratios are WCAG contrast against the given surface; recheck after any change with `scripts/contrast.py`.

### Monochromatic

One hue, varied lightness. Calm and disciplined; charts need patterns or labels.

```css
--surface: #f5f7fa; --surface-raised: #ffffff; --text: #0f1b2d; --text-muted: #4a5a70;
--border: #c8d2df; --accent: #1f4f8f; --accent-contrast: #ffffff;
```

### Analogous

Neighbouring hues (e.g. teal → green → olive). Harmonious, natural; pick one as dominant.

```css
--surface: #f4f7f2; --text: #18231c; --text-muted: #4c5d50;
--accent: #1d6b5a;  /* teal, primary action */
--accent-2: #4f7a2e; /* green, secondary highlights */
--accent-3: #8a8a2a; /* olive, tags (large text or fills only) */
```

### Complementary

Opposites (blue/orange, green/red-violet). High energy; use one as dominant, the other as a small accent.

```css
--surface: #fbfaf7; --text: #14181f; --text-muted: #525a66;
--accent: #1c3f94;        /* dominant blue */
--accent-pop: #e8762c;    /* complementary orange for one key element; dark text on it */
```

### Split complementary

Base hue plus the two neighbours of its complement. Vivid but less tense than complementary.

```css
--surface: #fffaf3; --text: #1d1a17;
--accent: #c2410c;        /* base: burnt orange */
--accent-2: #1d4ed8;      /* blue */
--accent-3: #0f766e;      /* teal */
```

### High-contrast system

Black, white, one saturated signal. Accessible and assertive; suits brutalist, Swiss, terminal.

```css
--surface: #ffffff; --text: #000000; --text-muted: #3d3d3d; --border: #000000;
--accent: #ff3b00; --accent-contrast: #000000; --focus-ring: #0047ff;
```

### Muted earth tones

Clay, ochre, sage on oat. Warm and organic; watch contrast, earth tones are mid-lightness.

```css
--surface: #f5efe4; --text: #2b2620; --text-muted: #6b5f50;
--accent: #b5532f; --accent-contrast: #ffffff; --fill-sage: #c9d3bd; --fill-ochre: #e7c27a;
```

### Warm neutral system

Greige surfaces, warm greys, ink text. Friendly and premium; a strong default for many products when the accent is chosen well.

```css
--surface: #faf8f5; --surface-alt: #f1ede7; --surface-raised: #ffffff;
--text: #22201c; --text-muted: #67615a; --border: #e3ddd4;
--accent: #2f5d50; --accent-contrast: #ffffff;
```

### Editorial black and white

Ink on paper with one restrained accent for links or highlights.

```css
--surface: #fbf8f3; --text: #1d1b18; --text-muted: #5f5a52; --rule: #d9d1c3;
--accent: #8a2b1f; --highlight: #f3e3b5;
```

### Technical dark interface

Near-black (not pure black) surfaces with layered greys and semantic status colours. Use for tools used for long sessions or in dark environments, not as a default "developer look".

```css
--surface: #0f1115; --surface-raised: #161a20; --surface-overlay: #1d222a;
--text: #e6e9ee; --text-muted: #9aa3b0; --border: #2a3039;
--accent: #5aa9ff; --accent-contrast: #0b1016;
--success: #4cc38a; --warning: #e9b949; --danger: #ff6b6b;
```

### Institutional palette

Deep trustworthy primary, conservative neutrals, strong focus colour.

```css
--surface: #ffffff; --surface-alt: #f3f5f8; --text: #1b2430; --text-muted: #4f5b6b;
--border: #c9d1dc; --accent: #0b4f8a; --accent-contrast: #ffffff; --focus-ring: #ffbf47;
```

### Accent-driven interface

Neutral everything; a single vivid brand colour carries identity on actions, selection, and one hero element.

```css
--surface: #f7f7f5; --surface-raised: #ffffff; --text: #161616; --text-muted: #5e5e5e;
--border: #e4e4e0; --accent: #e5484d; --accent-contrast: #ffffff; --accent-soft: #fdecec;
```

## 3. Building ramps (OKLCH)

OKLCH gives perceptually even lightness steps, so a ramp built by changing only L looks evenly spaced.

```css
:root {
  --brand-h: 165; --brand-c: 0.09;
  --brand-50:  oklch(97% calc(var(--brand-c) * .25) var(--brand-h));
  --brand-100: oklch(93% calc(var(--brand-c) * .4) var(--brand-h));
  --brand-300: oklch(80% calc(var(--brand-c) * .8) var(--brand-h));
  --brand-500: oklch(62% var(--brand-c) var(--brand-h));
  --brand-700: oklch(45% var(--brand-c) var(--brand-h));
  --brand-900: oklch(28% calc(var(--brand-c) * .7) var(--brand-h));
}
```

- Reduce chroma at the extremes (very light and very dark) to avoid garish tints.
- Use `color-mix(in oklch, var(--accent), black 12%)` for hover states rather than new hex values.
- Provide hex fallbacks when supporting older browsers (OKLCH is supported in all evergreen browsers since 2023).

## 4. Dark mode

- Not an inversion. Surfaces get lighter as they rise (`surface` < `raised` < `overlay`); shadows weaken, borders carry separation.
- Avoid pure black (#000) behind large text areas; use #0d–#14 greys. Avoid pure white text on dark for long reading; use ~#e6e6e6.
- Desaturate and lighten accents (a #1f4f8f blue becomes ~#7aa7e0).
- Implement with `prefers-color-scheme` and/or a `data-theme` attribute, swapping only semantic tokens.

```css
:root { color-scheme: light dark; }
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { --surface: #121417; --text: #e6e8eb; /* … */ } }
:root[data-theme="dark"] { --surface: #121417; --text: #e6e8eb; /* … */ }
```

## 5. Data visualisation colour

- Categorical: up to 6–8 distinguishable hues with similar lightness; never rely on hue alone (labels, patterns, direct labelling).
- Sequential: one hue ramp light → dark.
- Diverging: two hues meeting at a neutral midpoint (e.g. for above/below target).
- Status colours in charts must mean status; do not reuse `--danger` as a series colour.
- Check charts in a colour-blindness simulator (Chrome DevTools > Rendering > Emulate vision deficiencies).

## 6. Contrast checklist

- Body text ≥ 4.5:1; large text (≥ 24px, or ≥ 18.66px bold) ≥ 3:1. Prefer 7:1 for long reading.
- UI component boundaries (input borders, toggles) and focus indicators ≥ 3:1 against adjacent colours.
- Placeholder text is still text: ≥ 4.5:1 if it conveys information (better: use labels).
- Text over images requires a solid or scrim backing; test the worst part of the image.
- Run `python3 scripts/contrast.py "#5f5a52" "#fbf8f3"` or `--tokens path/to/tokens.css`.

## 7. Applying tokens in common stacks

See [framework-adaptation.md](framework-adaptation.md) for Tailwind v3/v4, CSS-in-JS, MUI/Chakra/Mantine themes, shadcn/ui CSS variables, Vue and Svelte. The rule everywhere: define the semantic tokens once at the root and map the library's theme to them.
