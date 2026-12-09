# Corporate Institutional

> Trust through clarity and convention. Predictable structure, accessible by default, quietly confident.

## Design philosophy

Institutions (banks, insurers, governments, universities, hospitals, large enterprises) serve broad audiences, many under stress or with limited time, devices or abilities. The design goal is reassurance and task completion. Convention is a feature: users should know where things are. Distinction comes from rigour, a clear brand colour and excellent content design, not novelty.

## Visual characteristics

- Conventional header with logo left, primary navigation, search, sign-in.
- Clear content hierarchy with predictable section patterns.
- Institutional palette: deep blue, green or burgundy, with neutrals.
- Humanist sans for clarity; a text serif optional for authority in long reading.
- Plenty of white space, modest radius, visible form labels.

## Suitable products

Banking and insurance, government services, healthcare portals, universities, legal and compliance, enterprise B2B, utilities, public sector dashboards.

## Color direction

```css
:root {
  --surface: #ffffff;
  --surface-alt: #f3f5f8;
  --text: #1b2430;          /* 15.6:1 */
  --text-muted: #4f5b6b;    /* 6.9:1 */
  --border: #c9d1dc;
  --primary: #0b4f8a;       /* institutional blue, white text 8.4:1 */
  --primary-hover: #093f6e;
  --focus: #ffbf47;         /* high-visibility focus, paired with dark outline */
  --success: #1f7a3d; --warning: #8a5a00; --danger: #b42318;
}
```

Dark expression is optional; many institutional sites ship light-only. If added, keep the same semantic tokens.

## Typography

- **Source Sans 3**, **Public Sans** (designed for US government), **Noto Sans** (wide language support), **IBM Plex Sans**.
- Optional serif for long reading: **Source Serif 4**, **Merriweather**.
- Body 18px for public services, 16px for enterprise; `line-height: 1.5`. Scale 1.2–1.25. Headings 600–700.
- Avoid all caps for anything longer than a label.

## Layout

[Documentation layout](../layout-patterns.md#18-documentation-layout), [Stepped flow (wizard)](../layout-patterns.md#30-stepped-flow-wizard), [Comparison layout](../layout-patterns.md#17-comparison-layout), [Sidebar dashboard](../layout-patterns.md#7-sidebar-dashboard), conventional 12-column page with clear content width (max 1200px).

## Backgrounds

Solid white and light neutral bands to group content. Photography of real people and places, used modestly.

## Borders and shadows

Radius 4px. Visible 1px borders on inputs and tables. Minimal shadows (menus, dialogs only).

## Components

- Buttons: solid primary, secondary outlined, minimum 44px height, sentence-case labels describing the action ("Start your claim").
- Forms: label above field, hint text, inline error with icon and text, error summary at top.
- Alerts/notifications: icon + title + body, colour-coded with text label.
- Breadcrumbs, skip link, clear footer with legal links.

## Motion

Utilitarian: 150ms transitions for hover/focus, progress indicators for multi-step tasks, no decorative animation.

## Common mistakes

- Stock photography of handshakes.
- Jargon-heavy copy; plain language is part of the design.
- Low-contrast brand tints for text.
- Novel navigation patterns that confuse users.
- Placeholder text used instead of labels.

## Implementation guidance

Follow WCAG 2.2 AA strictly; consider AAA contrast for body. Provide a skip link, error summaries that receive focus, and form validation that works without JavaScript where possible. Use the organisation's design system if one exists (GOV.UK, USWDS, bank design systems) instead of inventing components.

## CSS example

```css
body { background: var(--surface); color: var(--text); font: 400 18px/1.5 "Source Sans 3", "Segoe UI", Arial, sans-serif; }
.skip-link { position: absolute; left: -9999px; } .skip-link:focus { left: 16px; top: 16px; background: var(--focus); color: #000; padding: 8px 12px; }
.container { max-width: 1200px; margin-inline: auto; padding-inline: 24px; }
.btn { display: inline-flex; align-items: center; min-height: 44px; padding: 0 20px; border-radius: 4px; background: var(--primary); color: #fff; font-weight: 600; border: 2px solid transparent; }
.btn:hover { background: var(--primary-hover); }
.btn:focus-visible { outline: 3px solid var(--focus); outline-offset: 0; box-shadow: 0 0 0 6px var(--text); }
.field label { display: block; font-weight: 600; margin-bottom: 4px; }
.field .hint { color: var(--text-muted); margin-bottom: 8px; }
.field input { width: 100%; min-height: 44px; border: 2px solid var(--text); border-radius: 4px; padding: 0 12px; font: inherit; }
.field--error input { border-color: var(--danger); }
.field .error { color: var(--danger); font-weight: 600; }
```
