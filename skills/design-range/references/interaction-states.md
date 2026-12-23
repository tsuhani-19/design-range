# Interaction states, forms and interface copy

Most generated interfaces are designed for one moment: everything loaded, nothing wrong, the user doing exactly what was expected. Real products spend much of their life somewhere else: empty, loading, failing, disabled, half-filled. A direction is not finished until it covers these, and they are where an interface earns trust.

## Contents

1. [The state matrix](#1-the-state-matrix)
2. [Component states](#2-component-states)
3. [Screen states](#3-screen-states)
4. [Forms](#4-forms)
5. [Interface copy](#5-interface-copy)
6. [States per direction](#6-states-per-direction)
7. [Checklist](#7-checklist)

## 1. The state matrix

Before delivering a screen or component, fill this in (mentally or in the brief). Every cell that applies needs a designed answer, not the browser default.

| Layer | States |
| --- | --- |
| Control (button, link, input, toggle) | default · hover · focus-visible · active/pressed · disabled · loading · selected/checked · invalid |
| Data region (table, list, chart, feed) | first-run empty · no results · loading (first) · refreshing · partial · error · stale · overflow (very long values, many items) |
| Screen | ideal · empty · loading · error · offline · permission denied · not found |
| Action | idle · in progress · success · failure · undo window |

## 2. Component states

- **Hover** is a hint, not information. Nothing essential may appear only on hover: touch screens never show it.
- **Focus-visible** must be visible in every direction, on every surface it can sit on. A 2px outline with 2px offset in a colour that reaches 3:1 against the adjacent colours is the reliable default. Removing outlines without a replacement fails WCAG 2.4.7.
- **Active/pressed** confirms the click. A 1–2px shift, a darker fill or an inset is enough; match the direction (Neo-brutalist: the hard shadow collapses; Swiss: fill inverts; Luxury: underline thickens).
- **Disabled** should be rare. Prefer an enabled control that explains what is missing on press. If you must disable, keep the label readable (do not drop below 3:1 for the text), use `aria-disabled` when the control should stay focusable, and say why nearby.
- **Loading on a control**: keep the width fixed (no layout jump), keep the label or replace it with a short progress verb ("Saving…"), prevent double submission, and announce completion to assistive tech (`aria-live="polite"` region).
- **Selected** needs more than colour: a check, a weight change, a border, or a position.
- **Invalid**: colour plus icon plus text, connected with `aria-describedby` and `aria-invalid="true"`.

## 3. Screen states

**Empty states** are the first impression for every new user. Three kinds, three jobs:

| Kind | Job | Content |
| --- | --- | --- |
| First run (nothing created yet) | Teach and start | One sentence on what will appear here, one primary action, optionally a sample or template |
| No results (filters or search) | Recover | Say what was searched, offer to clear filters, suggest a near match |
| Cleared (inbox zero, all done) | Reward or reassure | Short confirmation; no action needed |

Avoid the generic illustration-plus-"Nothing here yet" pattern. The direction should shape it: Terminal shows a command to run; Editorial writes a sentence; Industrial shows the empty table frame with a one-line status.

**Loading**

- Under ~300ms: show nothing; a spinner that flashes is worse than none.
- Up to ~2s: a skeleton that matches the real layout (same row heights, same column widths), so nothing jumps when content arrives.
- Longer or uncertain: progress with a step or percentage, and a way to leave.
- Refreshing data already on screen: keep the old data visible, mark it as updating (a small indicator, dimmed timestamp), never blank it.
- Respect `prefers-reduced-motion`: swap shimmer animations for a static tint.

**Errors**

- Say what happened, in the user's terms; whether their work is safe; and what they can do next. "We couldn't save your changes. Your draft is kept on this device. Try again" beats "Error 500".
- Put the error where the problem is (inline on the field, on the failed card), and summarise at the top only when several things failed.
- Keep the layout: an error state should not collapse the page.
- Partial failure (one widget of six) gets a local error, not a full-screen one.

**Long and awkward content**: test every component with a 60-character name, a 2-character name, an unbroken URL, a seven-digit number, a missing avatar, and right-to-left text if the product supports it. Use `min-width: 0` on flex and grid children, `overflow-wrap: anywhere` on user content, and `text-overflow: ellipsis` only where the full value is reachable (title attribute or detail view).

## 4. Forms

- **Labels** are always visible above or beside the field. Placeholder text is an example, never the label.
- **One column** for most forms; group related fields with a heading or `fieldset`/`legend`.
- **Field width hints the answer length**: postcode short, address long.
- **Required vs optional**: mark the minority. If most fields are required, mark the optional ones "(optional)".
- **Validation timing**: validate on blur or submit, not on every keystroke; clear an error as soon as it is fixed. Never validate an empty field the user has not touched.
- **Error text** says how to fix it: "Enter a date after 1 January 2026", not "Invalid date".
- **Input types and attributes** do real work: `type="email"`, `inputmode="numeric"`, `autocomplete="one-time-code"`, `autocomplete="street-address"`, `enterkeyhint`. They change mobile keyboards and enable autofill.
- **Primary action** is one button, aligned with the fields' left edge (or full-width on mobile), labelled with the outcome ("Create project", not "Submit").
- **Destructive actions** name what will be destroyed and prefer undo over a confirmation dialog when undo is possible.
- **Touch**: inputs at least 44px tall on touch layouts, and 16px text in inputs to stop iOS Safari zooming on focus.

## 5. Interface copy

Copy is part of the design; generic copy makes a distinctive layout look generic.

- **Specific over clever.** "Builds in 4 minutes, not 38" beats "Supercharge your workflow".
- **Verbs on buttons** that name the result: "Send invoice", "Save draft", "Delete 3 files".
- **Sentence case** for UI text unless the direction calls for caps (Industrial labels, Art Deco headings), and then with letter spacing.
- **Numbers are content**: format them for the locale, align them (tabular figures), and give units.
- **Same word, same thing**: pick "project" or "workspace", not both.
- **No filler**: remove "Welcome to", "Simply", "Just", "Easily", "Seamless", "Unlock", "Elevate", "Revolutionize". They are the copy equivalent of the default gradient.
- **Placeholder content** in demos and prototypes must be plausible and clearly fictional: realistic names, numbers that add up, and a visible note that the product is fictional. Never Latin filler text in a design that will be judged.

## 6. States per direction

The same state looks different in each direction. Keep the treatment consistent with the tokens:

| Direction | Focus | Loading | Empty | Error |
| --- | --- | --- | --- | --- |
| Swiss International | Solid 2px outline in text colour, offset 2px | Static rule that fills left to right | One flush-left sentence + text link | Red text and a red rule on the field |
| Industrial | Signal-colour outline, square | Row skeletons at exact table height | Empty table frame with status line | Fault colour, icon and code in mono |
| Neo-brutalist | Thick black outline + offset shadow | Chunky striped bar | Big type, one bold button | Black-bordered alert block |
| Luxury Minimal | Thin underline thickening, generous offset | Hairline progress | A single quiet line, centred | Understated text, no icon box |
| Terminal | Inverted block cursor style | Spinner made of characters (static under reduced motion) | A command to run | `error:` prefix with exit-code style message |
| Organic | Soft ring in accent, rounded | Gentle tint pulse (static if reduced) | Small illustration or photo with one line | Warm-toned message with clear next step |

## 7. Checklist

- [ ] Every interactive element has focus-visible, hover (where pointer), active and disabled states designed.
- [ ] Each data region has first-run empty, no-results, loading and error states.
- [ ] Loading does not shift layout; refreshing keeps old data visible.
- [ ] Errors say what happened, that work is safe (or not), and what to do.
- [ ] Forms have visible labels, correct input types and autocomplete, and fix-it error text.
- [ ] Components survive long, short, missing and unbroken content.
- [ ] Copy uses specific verbs and no filler words.
