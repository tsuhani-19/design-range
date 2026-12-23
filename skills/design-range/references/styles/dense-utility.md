# Dense Utility

> Spreadsheet-grade density for people who live in the tool all day: small system type, tight rows, keyboard first, every pixel doing work.

## Design philosophy

Some interfaces are used eight hours a day by experts: back-office admin, support consoles, finance operations, CRMs, data tooling. For them, whitespace is a cost: it means scrolling, hunting and lost context. Dense Utility designs for throughput. It borrows from spreadsheets, desktop software and well-built internal tools: compact rows, visible structure, inline editing, keyboard shortcuts, and calm colour reserved for state. It is the opposite of a marketing page, and it should not try to look like one. Industrial is dense too, but it is dark, labelled and atmospheric; Dense Utility is light, neutral and plain, like a well-kept ledger.

## Visual characteristics

- System UI font at 13px for data, 12px for metadata; tabular numbers everywhere.
- Row heights of 28–32px, 1px grid lines, zebra striping or hover rows.
- Sticky headers and first columns; resizable columns; toolbars directly above the data.
- Small, square controls (24–28px) with clear borders on desktop; larger on touch.
- Colour almost only for state: selection, validation, status, links.

## Suitable products

Admin panels, CRMs, support and ticketing consoles, finance and accounting operations, inventory and logistics back offices, data labelling tools, analytics tables, internal tools, spreadsheet-like editors.

## Color direction

```css
:root {
  --surface: #ffffff;
  --surface-alt: #f6f8fa;   /* zebra, toolbars */
  --text: #1b1f24;          /* 16.6:1 on surface */
  --text-muted: #57606a;    /* 6.4:1 on surface, 6.0:1 on surface-alt */
  --accent: #0b5cad;        /* links, primary, focus: 6.7:1 on surface */
  --select: #ddf4ff;        /* selected rows; text on it 14.6:1 */
  --grid: #d0d7de;
  --ok: #1a7f37; --warn: #9a6700; --danger: #cf222e;
}
```

Dark expression: `#0d1117` ground, `#e6edf3` text, `#9198a1` muted, grid `#30363d`. Many power users prefer it; provide both and follow `prefers-color-scheme`.

## Typography

- UI and data: the system stack (`system-ui, -apple-system, "Segoe UI", Roboto, sans-serif`) for speed and native feel, or **IBM Plex Sans** / **Source Sans 3** if a brand face is needed.
- Numbers and IDs: **IBM Plex Mono**, **JetBrains Mono**, or the system mono stack.
- Sizes: 12 / 13 / 14 / 16 / 20. Nothing larger except the page title.
- `font-variant-numeric: tabular-nums` on every numeric column; right-align numbers.

## Layout

[Data-dense table layout](../layout-patterns.md#8-data-dense-table-layout), [Master-detail layout](../layout-patterns.md#26-master-detail-layout), [Spreadsheet grid editor](../layout-patterns.md#39-spreadsheet-grid-editor), [Settings layout](../layout-patterns.md#37-settings-layout), [Sidebar dashboard](../layout-patterns.md#7-sidebar-dashboard). The data region takes the full width; filters and toolbars stay above it; details open in a side panel so the list keeps its place.

## Backgrounds

Plain white or near-black. Zebra rows or hover highlight. Nothing decorative.

## Borders and shadows

1px borders on the grid and inputs; radius 3–6px on controls, 0 on table cells. One subtle shadow for popovers and menus only.

## Components

- Table: sticky header, sortable columns with arrows, checkbox column, row actions on hover and in a menu (keyboard reachable).
- Toolbar: search, filters as chips, bulk actions that appear when rows are selected, row count.
- Inline edit: double-click or Enter to edit, Escape to cancel, visible saving state.
- Command palette (Ctrl/Cmd+K) and documented shortcuts.
- Pagination or virtualised scrolling with a visible total.

## Motion

Almost none. 80–120ms colour changes; menus appear without animation or with a 100ms fade. Never animate rows on data refresh; flash the changed cell once instead.

## Common mistakes

- Marketing spacing (24px row padding) that shows ten rows per screen.
- Grey-on-grey metadata below 4.5:1.
- Actions only visible on hover, unreachable by keyboard and touch.
- Hiding columns users need to compare, to make the page "clean".
- Truncating values with no way to see the full text.

## Implementation guidance

Use a real `<table>` (or an ARIA grid with full keyboard support) so screen readers can navigate. `position: sticky` on `thead th` and the first column. Use `font-size: 13px` with `line-height: 20px` and 6px vertical padding for 32px rows. Format numbers with `Intl.NumberFormat`. On mobile, switch to a list of rows with the two or three key fields and a detail view; do not shrink the table.

## CSS example

```css
.grid-wrap { overflow: auto; max-height: calc(100vh - 120px); border: 1px solid var(--grid); border-radius: 6px; }
.grid { border-collapse: separate; border-spacing: 0; width: 100%; font: 13px/20px system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; color: var(--text); }
.grid th { position: sticky; top: 0; z-index: 1; background: var(--surface-alt); font-weight: 600; text-align: left; padding: 6px 10px; border-bottom: 1px solid var(--grid); white-space: nowrap; }
.grid td { padding: 6px 10px; border-bottom: 1px solid var(--grid); max-width: 32ch; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.grid tbody tr:nth-child(even) td { background: var(--surface-alt); }
.grid tbody tr[aria-selected="true"] td { background: var(--select); }
.grid td.num, .grid th.num { text-align: right; font-variant-numeric: tabular-nums; font-family: "IBM Plex Mono", ui-monospace, monospace; }
.grid :is(th, td):first-child { position: sticky; left: 0; background: inherit; }
.toolbar { display: flex; gap: 8px; align-items: center; padding: 8px 0; font-size: 13px; }
.toolbar input { height: 28px; padding: 0 8px; border: 1px solid var(--grid); border-radius: 6px; font: inherit; }
kbd { font: 11px/1 ui-monospace, monospace; border: 1px solid var(--grid); border-bottom-width: 2px; border-radius: 4px; padding: 2px 5px; color: var(--text-muted); }
```
