# Framework adaptation

DesignRange decisions (tokens, type, layout, components) must land inside whatever the project already uses. Never replace the framework, styling approach or component library to apply a direction.

## Contents

1. Detect the stack
2. Where tokens live, per stack
3. Plain HTML/CSS
4. Tailwind CSS (v3 and v4)
5. React / Next.js
6. Vue / Nuxt
7. Svelte / SvelteKit
8. CSS-in-JS
9. Component libraries
10. Preserving behaviour

## 1. Detect the stack

| Signal | Means |
| --- | --- |
| `tailwind.config.*` or `@import "tailwindcss"` / `@theme` in CSS | Tailwind (config file → v3 style; `@theme` → v4) |
| `next` in dependencies, `app/` or `pages/` | Next.js (App or Pages Router) |
| `nuxt`, `vue` | Nuxt / Vue |
| `@sveltejs/kit`, `svelte` | SvelteKit / Svelte |
| `styled-components`, `@emotion/*`, `@vanilla-extract/*`, `@stitches/*`, `@pandacss/*` | CSS-in-JS |
| `*.module.css` / `*.module.scss` | CSS Modules |
| `@mui/material`, `@chakra-ui/react`, `@mantine/core`, `antd`, `vuetify`, `@radix-ui/*`, `components/ui/*` with `cn()` | Component library / shadcn-style |
| `components.json` with shadcn schema | shadcn/ui |

## 2. Where tokens live, per stack

| Stack | Put semantic tokens in | Components consume via |
| --- | --- | --- |
| Plain CSS / CSS Modules / Sass | `:root { --… }` in global CSS | `var(--token)` |
| Tailwind v3 | CSS variables in global CSS + `theme.extend.colors` mapping to `var(--…)` | Classes like `bg-surface text-muted` |
| Tailwind v4 | `@theme { --color-surface: …; }` in CSS | Classes like `bg-surface` |
| styled-components / Emotion | `ThemeProvider` theme object (ideally values are CSS variables) | `theme.colors.surface` or `var(--surface)` |
| vanilla-extract | `createGlobalTheme(':root', vars)` | `vars.color.surface` |
| MUI | `createTheme({ palette, typography, shape, components })` | Theme-aware components |
| Chakra (v3) | `createSystem(defaultConfig, { theme: { tokens, semanticTokens } })` | Style props |
| Mantine | `createTheme({ colors, primaryColor, fontFamily, radius })` | Theme props |
| shadcn/ui | CSS variables in `globals.css` (`--background`, `--foreground`, `--primary`, `--radius`, …) | Existing utility classes |

## 3. Plain HTML/CSS

```css
/* tokens.css */
:root {
  --surface: #fbf8f3; --text: #1d1b18; --text-muted: #5f5a52; --rule: #d9d1c3; --accent: #8a2b1f;
  --font-serif: "Newsreader", Georgia, serif; --font-sans: "Public Sans", system-ui, sans-serif;
  --space-4: 16px; --space-6: 32px; --radius-sm: 2px;
}
```

Load order: tokens → base (element styles) → layout → components → utilities. Use cascade layers if the project allows: `@layer tokens, base, layout, components, utilities;`.

## 4. Tailwind CSS

Do not use raw palette classes (`bg-indigo-600`) for brand roles. Map semantic tokens once.

Tailwind v3:

```css
/* globals.css */
@tailwind base; @tailwind components; @tailwind utilities;
@layer base { :root { --surface: 251 248 243; --text: 29 27 24; --accent: 138 43 31; } }
```

```js
// tailwind.config.js
module.exports = { theme: { extend: {
  colors: {
    surface: "rgb(var(--surface) / <alpha-value>)",
    ink: "rgb(var(--text) / <alpha-value>)",
    accent: "rgb(var(--accent) / <alpha-value>)",
  },
  fontFamily: { serif: ["var(--font-serif)", "Georgia", "serif"], sans: ["var(--font-sans)", "system-ui", "sans-serif"] },
  borderRadius: { DEFAULT: "2px" },
} } };
```

Tailwind v4:

```css
@import "tailwindcss";
@theme {
  --color-surface: #fbf8f3;
  --color-ink: #1d1b18;
  --color-accent: #8a2b1f;
  --font-serif: "Newsreader", Georgia, serif;
  --radius-sm: 2px;
}
```

Keep long class lists readable by extracting components (React/Vue/Svelte components), not by adding `@apply` everywhere.

## 5. React / Next.js

- Fonts via `next/font` (see [typography-systems.md](typography-systems.md#10-framework-snippets)).
- Tokens in `app/globals.css` (App Router) or `styles/globals.css` (Pages Router).
- Server Components: avoid client-only animation libraries in server components; isolate interactive parts with `"use client"`.
- Images via `next/image` with `sizes`; set `priority` on the hero image only.
- Keep existing data fetching, routing and state untouched when restyling.

```tsx
export function Button({ variant = "primary", ...props }: React.ButtonHTMLAttributes<HTMLButtonElement> & { variant?: "primary" | "secondary" }) {
  return <button className={`btn btn--${variant}`} {...props} />;
}
```

## 6. Vue / Nuxt

- Tokens in a global stylesheet (`assets/css/tokens.css`, registered in `nuxt.config` `css: []`).
- Scoped styles (`<style scoped>`) consume tokens; avoid hard-coded colours in SFCs.
- Fonts with `@nuxt/fonts` if the project already uses it, otherwise Fontsource or `<link>` in `app.head`.
- Transitions: `<Transition name="fade">` with CSS respecting reduced motion.

```vue
<template><button :class="['btn', `btn--${variant}`]"><slot /></button></template>
<script setup lang="ts">defineProps<{ variant?: "primary" | "secondary" }>();</script>
<style scoped>.btn { min-height: 40px; padding: 0 16px; border-radius: var(--radius-sm); } .btn--primary { background: var(--accent); color: var(--accent-contrast); }</style>
```

## 7. Svelte / SvelteKit

- Tokens in `src/app.css` imported from the root `+layout.svelte`.
- Component styles are scoped by default; use `:global()` sparingly.
- Built-in `transition:` directives respect reduced motion only if you check it; wrap with a store from `matchMedia('(prefers-reduced-motion: reduce)')`.
- Page transitions: `onNavigate` + `document.startViewTransition` where supported.

```svelte
<script lang="ts">export let variant: "primary" | "secondary" = "primary";</script>
<button class="btn btn--{variant}"><slot /></button>
<style>.btn { min-height: 40px; padding: 0 16px; } .btn--primary { background: var(--accent); color: var(--accent-contrast); }</style>
```

## 8. CSS-in-JS

Keep the theme object as the single source and, ideally, emit CSS variables so non-JS styles share tokens.

```ts
// theme.ts (styled-components / Emotion)
export const theme = {
  color: { surface: "var(--surface)", text: "var(--text)", muted: "var(--text-muted)", accent: "var(--accent)" },
  radius: { sm: "2px", md: "4px" },
  font: { serif: "var(--font-serif)", sans: "var(--font-sans)" },
};
```

## 9. Component libraries

Theme the library; do not fight it per component.

- **MUI:** `createTheme({ palette: { primary: { main: "#8a2b1f" }, background: { default: "#fbf8f3" } }, typography: { fontFamily: "Public Sans, sans-serif", h1: { fontFamily: "Newsreader, serif" } }, shape: { borderRadius: 2 }, components: { MuiButton: { defaultProps: { disableElevation: true } } } })`.
- **Chakra UI v3:** `createSystem(defaultConfig, { theme: { tokens: { colors: { brand: { value: "#8a2b1f" } } }, semanticTokens: { colors: { bg: { value: "{colors.…}" } } } } })`.
- **Mantine:** `createTheme({ primaryColor: "brand", colors: { brand: [/* 10 shades */] }, fontFamily: "Public Sans, sans-serif", headings: { fontFamily: "Newsreader, serif" }, defaultRadius: "xs" })`.
- **shadcn/ui:** edit the CSS variables in `globals.css` (`--background`, `--foreground`, `--primary`, `--primary-foreground`, `--muted`, `--border`, `--ring`, `--radius`, and dark variants). Components follow automatically. Edit component source only for structural changes (they are in the repo by design).
- **Ant Design:** `ConfigProvider theme={{ token: { colorPrimary, borderRadius, fontFamily } }}`.
- **Vuetify:** `createVuetify({ theme: { themes: { light: { colors: { primary, background, surface } } } } })`.

If a library's defaults conflict with the direction (e.g. elevation shadows in a Swiss direction), override at the theme level (`disableElevation`, `shadows: Array(25).fill("none")`) rather than per instance.

## 10. Preserving behaviour

When restyling existing code:

- Keep props, event handlers, routes, form names, `data-testid`, analytics attributes, ARIA attributes.
- Keep component APIs stable; add variants rather than renaming.
- Run existing tests, type checks and linters after changes.
- Make visual changes in tokens and component styles first; restructure markup only when the layout pattern requires it, and say so.
