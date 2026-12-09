# Industrial

> Function made visible: labelled panels, condensed type, dense data, safety-coded accents.

## Design philosophy

Industrial design language comes from control rooms, machine panels, technical drawings and logistics labelling. Everything is labelled, measured and placed for operation. It respects expert users: high information density, predictable zones, and colour used as signal (warning, OK, fault) rather than decoration.

## Visual characteristics

- Panels with header labels, IDs and units (`TEMP °C`, `NODE-07`).
- Condensed sans for labels, monospace for values.
- Steel and graphite neutrals; safety orange or signal yellow as the single accent; status greens/reds.
- Fine dividers, registration marks, tick scales, small technical annotations.
- Square corners, tight but consistent spacing.

## Suitable products

Infrastructure and DevOps dashboards, observability, IoT and hardware, logistics, manufacturing, trading tools, robotics, developer platforms with a hardware or systems flavour.

## Color direction

```css
:root {
  --surface: #16181b;       /* graphite */
  --panel: #1e2125;
  --panel-head: #262a2f;
  --line: #343a41;
  --text: #e3e6ea;          /* 14.2:1 */
  --text-muted: #9aa3ad;    /* 6.3:1 on panel */
  --signal: #ff7a1a;        /* safety orange, 6.2:1 on panel */
  --ok: #4cc38a;
  --warn: #f2c94c;
  --fault: #ff5c5c;
}
```

Light expression (print/technical drawing): `#eceae4` surface, `#1d1f22` text, blueprint blue `#1f4e8c` lines.

## Typography

- Labels: **Barlow Condensed**, **Saira Condensed**, **Oswald** (headlines only), **IBM Plex Sans Condensed**.
- Values and code: **IBM Plex Mono**, **JetBrains Mono**.
- Uppercase labels 11–12px, `letter-spacing: .08em`; values 14–32px mono with `tabular-nums`.
- Body 14–15px; dense UIs can use 13px for secondary metadata if contrast is high.

## Layout

[Command-center dashboard](../layout-patterns.md#15-command-center-dashboard), [Sidebar dashboard](../layout-patterns.md#7-sidebar-dashboard), [Data-dense table layout](../layout-patterns.md#8-data-dense-table-layout), [Dashboard with contextual side panel](../layout-patterns.md#24-dashboard-with-contextual-side-panel). Zones are fixed and named; panels tile without gaps or with 1px gaps.

## Backgrounds

Solid graphite; a faint 8px grid or crosshair pattern for canvases/maps. Hazard stripes only on genuine warning states.

## Borders and shadows

Radius 0–2px. 1px lines between panels. Inset look for wells (`box-shadow: inset 0 0 0 1px var(--line)`). No drop shadows.

## Components

- Panel: header bar with label, ID and actions; body with values.
- Buttons: rectangular, uppercase condensed label; primary uses `--signal`.
- Status: LED dot + text label (never colour alone).
- Tables: compact rows (32–36px), mono numbers, sticky header.
- Gauges and sparklines: thin, tick-marked.

## Motion

Fast and mechanical: 80–150ms. Values update without animation or with a brief highlight flash. Loading uses determinate bars where possible.

## Common mistakes

- Neon colours everywhere; signal colours lose meaning.
- Tiny low-contrast labels (grey on graphite).
- Decorative "sci-fi HUD" elements with no data behind them.
- Inconsistent units and number formatting.

## Implementation guidance

Use CSS grid areas for zones and `minmax(0, 1fr)` to stop overflow. Format numbers with `Intl.NumberFormat`. Status must include text or icon shape, not only colour.

## CSS example

```css
.console { display: grid; grid-template-columns: 240px 1fr 320px; grid-template-rows: 48px 1fr; gap: 1px; background: var(--line); min-height: 100vh; color: var(--text); font: 14px/1.4 "IBM Plex Sans", system-ui, sans-serif; }
.panel { background: var(--panel); display: flex; flex-direction: column; min-width: 0; }
.panel__head { display: flex; justify-content: space-between; align-items: center; height: 32px; padding: 0 12px; background: var(--panel-head); font: 600 12px/1 "Barlow Condensed", sans-serif; letter-spacing: .08em; text-transform: uppercase; color: var(--text-muted); }
.readout { font: 500 28px/1 "IBM Plex Mono", monospace; font-variant-numeric: tabular-nums; }
.readout small { font-size: 12px; color: var(--text-muted); margin-left: 4px; }
.status { display: inline-flex; gap: 6px; align-items: center; font: 600 12px/1 "Barlow Condensed", sans-serif; text-transform: uppercase; letter-spacing: .06em; }
.status::before { content: ""; width: 8px; height: 8px; border-radius: 50%; background: currentColor; }
.status--ok { color: var(--ok); } .status--fault { color: var(--fault); }
.btn-signal { background: var(--signal); color: #111; border: 0; height: 32px; padding: 0 14px; font: 700 13px/1 "Barlow Condensed", sans-serif; letter-spacing: .08em; text-transform: uppercase; }
```
