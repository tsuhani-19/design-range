# Layout patterns

Thirty-three patterns. Choose by the **shape of the content** (narrative, comparative, sequential, dense-tabular, gallery, exploratory), not by habit. Most pages combine two or three patterns; a whole page built from one repeated card grid is rarely right.

## Contents

- Quick chooser
- Heroes and openings: 1 Split-screen hero · 2 Asymmetric grid · 4 Full-bleed image composition · 5 Typography-led hero · 11 Overlapping composition · 23 Layered visual composition
- Reading and editorial: 3 Editorial columns · 10 Magazine grid · 21 Multi-column editorial layout · 22 Minimalist single-column layout · 28 Index list layout
- Storytelling and product: 6 Horizontal scrolling sections · 9 Timeline layout · 13 Sticky storytelling layout · 16 Product showcase · 17 Comparison layout · 19 Vertical storytelling · 20 Bento layout · 25 Interactive product walkthrough · 31 Gallery grid · 32 Pricing and plans layout
- Applications and tools: 7 Sidebar dashboard · 8 Data-dense table layout · 14 Terminal interface · 15 Command-center dashboard · 18 Documentation layout · 24 Dashboard with contextual side panel · 26 Master-detail layout · 27 Board layout · 29 Split-pane editor · 30 Stepped flow (wizard) · 33 Canvas workspace · 36 Onboarding checklist · 37 Settings layout · 38 Conversational interface · 39 Spreadsheet grid editor
- Commerce: 34 Product listing grid · 35 Product detail page
- Navigation: 12 Floating navigation

## Quick chooser

| Content shape | Try first | Also consider |
| --- | --- | --- |
| One strong message + one action | 5 Typography-led hero | 1 Split-screen hero, 4 Full-bleed image |
| Product that must be seen working | 16 Product showcase | 25 Interactive walkthrough, 13 Sticky storytelling |
| Sequential steps or history | 9 Timeline | 19 Vertical storytelling, 30 Stepped flow |
| Options to compare | 17 Comparison | 32 Pricing and plans, 8 Data-dense table |
| Long reading | 22 Minimalist single-column | 3 Editorial columns, 21 Multi-column editorial |
| Many items of the same type | 28 Index list | 31 Gallery grid, 8 Data-dense table |
| Several independent features | 20 Bento | 2 Asymmetric grid, 13 Sticky storytelling |
| Operational monitoring | 15 Command-center | 7 Sidebar dashboard, 24 Contextual side panel |
| Browse then inspect | 26 Master-detail | 24 Contextual side panel |
| Build or edit something | 29 Split-pane editor | 33 Canvas workspace |
| Reference material | 18 Documentation | 14 Terminal interface |
| Products to browse and buy | 34 Product listing grid | 31 Gallery grid, 28 Index list |
| One product to decide on | 35 Product detail page | 16 Product showcase, 17 Comparison |
| New user setup | 36 Onboarding checklist | 30 Stepped flow |
| Preferences and account | 37 Settings layout | 26 Master-detail |
| Back-and-forth with a person or an assistant | 38 Conversational interface | 29 Split-pane editor |
| Editing many records at once | 39 Spreadsheet grid editor | 8 Data-dense table, 26 Master-detail |

---

## 1. Split-screen hero

- **Use when:** two equal ideas must be visible at once: message and product, text and photograph, sign-in and brand.
- **Avoid when:** the visual is weak or decorative; one half becomes filler. Also avoid for long headlines that need width.
- **Hierarchy:** headline side leads (left in LTR), visual side supports. One primary action under the headline.
- **Responsive:** stack below ~900px; put the visual second unless it carries the message. Keep the visual from pushing the action below the fold.
- **Structure:** `section.hero > (div.hero__copy: kicker, h1, p, actions) + (figure.hero__media)`; CSS grid `1fr 1fr` or `5fr 7fr`.

## 2. Asymmetric grid

- **Use when:** you want order without monotony; content blocks of different importance.
- **Avoid when:** items are genuinely equal and need direct comparison (use a table or even grid).
- **Hierarchy:** the widest/tallest block leads; secondary blocks sit off-axis. Shared column lines keep it coherent.
- **Responsive:** collapse spans progressively (12 → 6 → 1 columns); keep the lead block first in source order.
- **Structure:** 12-column grid; blocks placed with spans like 7/5, 8/4, 3/9; consistent gutter; optional rules between rows.

## 3. Editorial columns

- **Use when:** text is the product: articles, essays, changelogs, case studies.
- **Avoid when:** users scan for actions or data.
- **Hierarchy:** headline > standfirst > body; notes and figures in a side column.
- **Responsive:** side notes move inline after their paragraph; keep measure 60–72ch at all widths.
- **Structure:** `grid-template-columns: [full-start] 1fr [text-start] min(66ch, 100%) [text-end] minmax(0, 20ch) [full-end]`; figures may span `full`.

## 4. Full-bleed image composition

- **Use when:** imagery is strong and specific (place, product, people) and conveys the value faster than words.
- **Avoid when:** you do not have real, high-quality images; stock photos make this pattern generic.
- **Hierarchy:** image dominates; a compact text block anchors to a corner with guaranteed contrast.
- **Responsive:** use `object-position` and art direction (`<picture>` with different crops); move text below the image on narrow screens if overlay contrast is unreliable.
- **Structure:** `section > picture (absolute or grid-stacked) + div.caption`; overlay with a solid or scrim panel behind text, not text on raw image.

## 5. Typography-led hero

- **Use when:** the message is strong and the brand voice is confident; portfolios, dev tools, agencies.
- **Avoid when:** users need to see the product immediately to understand it.
- **Hierarchy:** one enormous headline; small supporting line; one action.
- **Responsive:** `clamp()` sizes; check for overflow on long words at 320px; allow `hyphens: auto` or manual breaks.
- **Structure:** `header > h1 (spans) + p + a`; often left-aligned to a grid line, not centred.

## 6. Horizontal scrolling sections

- **Use when:** a sequence of comparable visual items (gallery, case studies, timeline of releases) benefits from a filmstrip.
- **Avoid when:** content is essential and must not be missed; horizontal scroll hides items.
- **Hierarchy:** first item fully visible; partial next item signals more.
- **Responsive:** native horizontal scroll with `scroll-snap` on touch; on desktop, provide buttons and keyboard access. Do not hijack vertical scroll.
- **Structure:** `section > h2 + ul.track (display:flex; overflow-x:auto; scroll-snap-type:x mandatory) > li`; prev/next buttons with `aria-controls`.

## 7. Sidebar dashboard

- **Use when:** an app with several sections users switch between frequently.
- **Avoid when:** there are only 2–3 destinations (use top tabs) or on content sites.
- **Hierarchy:** sidebar is navigation (quiet); main area has a page title, primary action, then content.
- **Responsive:** sidebar collapses to icons (tablet) then to a drawer or bottom bar (mobile).
- **Structure:** `div.app (grid: sidebar | main) > nav.sidebar + main > header.page-head + section…`.

## 8. Data-dense table layout

- **Use when:** users compare many records across many attributes: admin tables, logs, financial ledgers.
- **Avoid when:** records are few and visual (use cards or gallery).
- **Hierarchy:** filters and search above; the table dominates; row actions on hover/focus; totals pinned.
- **Responsive:** horizontal scroll with sticky first column, or priority columns that hide progressively; avoid turning rows into tall cards unless records are few.
- **Structure:** `toolbar (search, filters, bulk actions) + table (thead sticky, tbody, tfoot) + pagination`; numbers right-aligned, tabular figures.

## 9. Timeline layout

- **Use when:** order in time matters: history, roadmap, release notes, order tracking, incidents.
- **Avoid when:** dates are irrelevant to the user's decision.
- **Hierarchy:** current/most recent emphasised; date markers secondary; details expandable.
- **Responsive:** two-sided timelines become single-sided; dates move above entries.
- **Structure:** `ol.timeline > li (time + h3 + p)`; a continuous line via pseudo-element; status markers with text.

## 10. Magazine grid

- **Use when:** many stories of varied importance: publications, blogs, culture sites.
- **Avoid when:** all items are equal; or in apps.
- **Hierarchy:** one lead story large, two or three secondary, then a dense list.
- **Responsive:** lead stays first and large; secondary items become a list with thumbnails.
- **Structure:** grid with named areas (`lead`, `second`, `third`, `list`); teaser component with kicker/headline/dek/image variants.

## 11. Overlapping composition

- **Use when:** you want depth and energy without effects: type overlapping images, images overlapping colour blocks.
- **Avoid when:** overlap would obscure essential text or controls; in dense apps.
- **Hierarchy:** the overlapping element (usually the headline) leads; the underlying image supports.
- **Responsive:** reduce or remove overlap below ~800px; never let overlap hide text.
- **Structure:** CSS grid where two items share cells (`grid-area` collisions) plus `z-index`; avoid absolute positioning so it reflows.

## 12. Floating navigation

- **Use when:** long scrolling pages where navigation should stay reachable without a full header; single-page sites.
- **Avoid when:** the site has deep navigation; or the floating bar covers content on small screens.
- **Hierarchy:** compact; current section indicated; one action.
- **Responsive:** becomes a bottom bar or menu button on mobile; ensure it never covers focused elements (`scroll-padding-top`).
- **Structure:** `nav (position: fixed/sticky; inset-inline: auto; top: 16px)`; solid or translucent background with sufficient contrast over any content.

## 13. Sticky storytelling layout

- **Use when:** explaining a product step by step with a visual that changes as text scrolls.
- **Avoid when:** steps are not visual; or the audience wants to scan quickly.
- **Hierarchy:** text steps on one side; the sticky visual on the other reflects the active step.
- **Responsive:** on mobile, place each step's visual inline with its text; drop stickiness.
- **Structure:** `section (grid 5fr 7fr) > ol.steps > li` + `div.visual (position: sticky; top: …)`; active step via IntersectionObserver; works without JS (all visuals visible).

## 14. Terminal interface

- **Use when:** CLI tools, developer products, logs, or a terminal-inspired brand.
- **Avoid when:** non-technical audiences.
- **Hierarchy:** command/prompt first; output second; status bar persistent.
- **Responsive:** wrap long lines (`white-space: pre-wrap`), allow horizontal scroll in code blocks, keep font ≥ 14px.
- **Structure:** `div.pane > header.bar + pre.output + form.prompt (label, input)`; ARIA live region for output.

## 15. Command-center dashboard

- **Use when:** real-time monitoring, many simultaneous signals, expert users on large screens.
- **Avoid when:** occasional users or mostly mobile use.
- **Hierarchy:** alerts/status strip at top; primary metric zone; secondary panels; logs/events at the edge.
- **Responsive:** this is a large-screen pattern; on small screens, collapse to a prioritised list of panels with alerts first.
- **Structure:** CSS grid areas (`status`, `primary`, `map`, `events`, `side`); panels with labelled headers; 1px gaps.

## 16. Product showcase

- **Use when:** the product UI or object is the most persuasive thing you have.
- **Avoid when:** the product is not visual (an API) unless you can show code or output instead.
- **Hierarchy:** product visual dominates; headline concise; specific supporting proof.
- **Responsive:** crop to the most informative part of the UI on mobile; avoid tiny unreadable screenshots.
- **Structure:** `section > header (h2, p) + figure (screenshot or live UI) + ul.highlights`; callouts anchored to UI regions.

## 17. Comparison layout

- **Use when:** users choose between options: plans, products, before/after, us vs alternatives.
- **Avoid when:** there is only one option.
- **Hierarchy:** recommended option highlighted by position and label, not only colour; differences emphasised; identical rows collapsed.
- **Responsive:** on mobile, show one option at a time with a switcher, or a sticky header column; keep the attribute labels visible.
- **Structure:** `table` with option columns and attribute rows (preferred for accessibility), or a grid with aligned rows.

## 18. Documentation layout

- **Use when:** reference and learning material with many pages.
- **Avoid when:** a single marketing page.
- **Hierarchy:** left nav (sections), centre content (measure-limited), right "on this page" TOC; search prominent.
- **Responsive:** left nav to drawer; TOC becomes a collapsible "On this page" above the content.
- **Structure:** `header (logo, search, version) + aside.nav + main.article + aside.toc`; code blocks with copy; prev/next links.

## 19. Vertical storytelling

- **Use when:** a narrative with a beginning and end: brand story, case study, onboarding explanation.
- **Avoid when:** users come to act, not to read.
- **Hierarchy:** each section a single idea with one visual; pacing alternates density.
- **Responsive:** naturally mobile-friendly; ensure visuals scale and text stays readable.
- **Structure:** sequence of `section` elements, each with a heading and one media element; optional progress indicator.

## 20. Bento layout

- **Use when:** several genuinely independent features or facts of different weight, each with its own small visual.
- **Avoid when:** used as default page structure; when items need reading in order; when cells would be filled with icons and filler copy.
- **Hierarchy:** one large cell leads; others vary in size by importance, not randomly.
- **Responsive:** collapse to two columns then one; keep the lead cell first.
- **Structure:** `grid-template-columns: repeat(6, 1fr)` with spans; each cell has a heading, one sentence, one visual.

## 21. Multi-column editorial layout

- **Use when:** short texts that benefit from newspaper-style columns: digests, release notes summaries, directories.
- **Avoid when:** long continuous reading on screen (users must scroll up and down between columns).
- **Hierarchy:** section headings span columns; items flow in columns.
- **Responsive:** `column-width` handles it naturally; ensure columns never exceed viewport height for long text.
- **Structure:** `section > h2 (column-span: all) + div (columns: 3 18rem; column-rule)`; `break-inside: avoid` on items.

## 22. Minimalist single-column layout

- **Use when:** focus matters more than breadth: personal sites, essays, sign-up flows, docs pages, calm products.
- **Avoid when:** users need to compare many things side by side.
- **Hierarchy:** order is hierarchy; spacing separates ideas.
- **Responsive:** inherently responsive; adjust type and spacing scale only.
- **Structure:** `main (max-width: 40–70ch; margin-inline: auto or offset)` with sections; optional offset placement for asymmetry.

## 23. Layered visual composition

- **Use when:** creating depth through stacked planes: images, shapes, type and UI fragments layered with intent (product launches, creative brands).
- **Avoid when:** it would be the only content; performance-constrained pages.
- **Hierarchy:** front layer carries the message; back layers set mood; keep contrast for any text.
- **Responsive:** reduce layer count on mobile; remove parallax.
- **Structure:** a stacking grid (`grid-template-areas: "stack"` with all children in `stack`) and `z-index`; transforms for subtle offset.

## 24. Dashboard with contextual side panel

- **Use when:** users select an item in a list/table/map and need details without losing context.
- **Avoid when:** detail views are complex enough to need full pages.
- **Hierarchy:** main view stays primary; panel shows the selected item and actions.
- **Responsive:** panel becomes a full-screen sheet on mobile; preserve back navigation.
- **Structure:** `main (grid: content | aside.panel)`; panel has header (title, close), body, footer actions; focus moves into the panel on open and back on close.

## 25. Interactive product walkthrough

- **Use when:** the product's value is in interaction; letting users try a simplified live version beats screenshots.
- **Avoid when:** the demo would mislead (fake capabilities) or require heavy JS on a marketing page.
- **Hierarchy:** a short instruction, the interactive surface, and a clear exit to sign-up.
- **Responsive:** simplify interactions for touch; provide a non-interactive fallback image or video.
- **Structure:** `section > ol.steps (tabs) + div.demo (live component)`; steps as `role="tablist"`; state resettable.

## 26. Master-detail layout

- **Use when:** email, messages, tickets, files: browse a list, read one item.
- **Avoid when:** items have little detail (a list alone suffices).
- **Hierarchy:** list on the left with scannable rows; detail fills the remaining space.
- **Responsive:** mobile shows list or detail, not both, with a back control.
- **Structure:** `div (grid: 360px 1fr) > ul.list (role=listbox or links) + article.detail`; selected row has `aria-current`/`aria-selected`.

## 27. Board layout

- **Use when:** items move through states: kanban, pipelines, editorial calendars.
- **Avoid when:** there are more than ~7 states or hundreds of items per column (use a table with status filter).
- **Hierarchy:** column headers with counts; cards show title and key metadata only.
- **Responsive:** horizontal scroll by column with snap; or a state switcher on mobile.
- **Structure:** `div.board (display:flex; overflow-x:auto) > section.column > h2 + ul > li.card`; provide keyboard alternatives to drag (a "Move to…" menu).

## 28. Index list layout

- **Use when:** listing many items where names matter: projects, writing, episodes, components.
- **Avoid when:** items are primarily visual.
- **Hierarchy:** item name dominates; metadata (year, role, tags) in aligned columns.
- **Responsive:** metadata wraps under the name; keep rows tappable (≥ 44px).
- **Structure:** `ol/ul > li > a (name, meta…)`, rows separated by rules; optional hover preview image (pointer devices only).

## 29. Split-pane editor

- **Use when:** input and output side by side: code and preview, markdown and render, config and result.
- **Avoid when:** users mostly consume output.
- **Hierarchy:** editing pane and preview equal; toolbar compact; status bar for errors.
- **Responsive:** tabs (Edit / Preview) on mobile; resizable divider on desktop with keyboard support.
- **Structure:** `div (grid: 1fr 4px 1fr) > section.editor + div[role=separator][tabindex=0] + section.preview`.

## 30. Stepped flow (wizard)

- **Use when:** a long task with dependent steps: onboarding, checkout, applications, claims.
- **Avoid when:** steps are independent (a single page with sections is faster).
- **Hierarchy:** current step question dominates; progress indicator secondary; back/continue consistent.
- **Responsive:** one question per screen on mobile; progress as "Step 2 of 5".
- **Structure:** `form > nav.progress (ol) + fieldset (legend, fields) + div.actions`; validate per step, preserve entered data, error summary at top.

## 31. Gallery grid

- **Use when:** visual items (photos, products, work samples) that users browse visually.
- **Avoid when:** names, prices or data matter more than images.
- **Hierarchy:** images first; captions minimal; filters above.
- **Responsive:** `grid-template-columns: repeat(auto-fill, minmax(240px, 1fr))`; consistent `aspect-ratio` or a deliberate masonry.
- **Structure:** `ul.gallery > li > figure (img, figcaption)`; lightbox optional with focus management; lazy-load images.

## 32. Pricing and plans layout

- **Use when:** presenting paid tiers.
- **Avoid when:** pricing is custom only (show a contact path instead).
- **Hierarchy:** plan names and prices; recommended plan indicated with a label; key differences first; full feature comparison below.
- **Responsive:** plans stack with the recommended one first or a toggle; comparison table scrolls horizontally with sticky feature names.
- **Structure:** `section > div.plans (each: name, price, billing toggle, 3–5 differentiators, CTA) + table.compare`. Avoid three identical gradient-bordered cards; use alignment and a single highlight.

## 33. Canvas workspace

- **Use when:** spatial tools: whiteboards, diagram editors, design tools, maps.
- **Avoid when:** content is linear.
- **Hierarchy:** the canvas dominates; toolbars float at edges; properties panel contextual.
- **Responsive:** limited on mobile; prioritise view and simple edits; ensure pinch-zoom and pan.
- **Structure:** `div.workspace (position: relative) > canvas/svg + div.toolbar (fixed edges) + aside.inspector`; keyboard shortcuts and accessible alternatives for core actions.

## 34. Product listing grid

- **Use when:** a shop or catalogue where people browse many products, compare prices and filter.
- **Avoid when:** there are fewer than about eight products (use a product showcase or a simple list), or buyers search by specification rather than by look (use an index list or table).
- **Hierarchy:** product image first, then name and price at equal weight, then one signal (rating, "new", stock); filters and sort above or beside the grid; result count visible.
- **Responsive:** `repeat(auto-fill, minmax(200px, 1fr))` with a fixed image `aspect-ratio`; two columns on phones; filters move into a sheet behind a "Filter (3)" button that shows the active count.
- **Structure:** `main > header (h1, count, sort select) + aside.filters (fieldsets) + ul.products > li > article (a > img, h2, price, badge) + nav.pagination`. The whole card is one link; "add to bag" buttons are separate and keyboard reachable. Prices use `<data value>` and the locale's currency format.

## 35. Product detail page

- **Use when:** one product must be understood and bought: images, options, price, delivery, trust.
- **Avoid when:** the product is configured in many dependent steps (use a stepped flow) or is a service without visual variants.
- **Hierarchy:** gallery and the buy box share the first screen; within the buy box, name, price, the required option (size, colour) and the add action come before description and specs; delivery and returns sit next to the button, not at the bottom.
- **Responsive:** gallery becomes a swipeable strip with dots and a visible count ("2 / 6"); the buy box follows directly; a sticky add-to-bag bar appears after the main button scrolls away.
- **Structure:** `main > div.pdp (section.gallery (figure list, thumbnails as buttons), section.buy (h1, price, form (fieldset per option, quantity, submit), p.delivery)) + section.details (h2, dl.specs) + section.reviews`. Option buttons use radio inputs styled as swatches so they are keyboard and screen-reader accessible; out-of-stock options stay visible but disabled with a reason.

## 36. Onboarding checklist

- **Use when:** a new account needs several independent setup tasks (invite team, connect data, set preferences) that can be done in any order and over several sessions.
- **Avoid when:** steps depend on each other (use a stepped flow) or there are only one or two tasks (use an empty state with one action).
- **Hierarchy:** progress ("2 of 5 done") and the next recommended task dominate; completed tasks collapse; each task states its benefit in one line and has one action.
- **Responsive:** a full-width list on mobile; on desktop a side card beside the empty product, or a dedicated home section that disappears when complete or dismissed.
- **Structure:** `section[aria-labelledby] > header (h2, progress element with text) + ol.tasks > li (status icon with text, h3, p, a or button)`; dismissible with a way back (Help menu). Completion is saved on the server, not in local state.

## 37. Settings layout

- **Use when:** many preferences grouped into categories: account, notifications, billing, team, security, integrations.
- **Avoid when:** there are fewer than about six settings (one simple page is enough).
- **Hierarchy:** category navigation; within a category, groups with headings and one-line explanations; dangerous actions isolated at the bottom of their group with a clear label.
- **Responsive:** side navigation becomes a list page that drills into each category on mobile, with a back link; forms are one column at every width.
- **Structure:** `div.settings > nav[aria-label=Settings] (ul of links, aria-current) + main > section (h2) > form > fieldset (legend, p.help, fields) + footer (save button, saved state)`. Decide between autosave (toggles, show "Saved") and explicit save (text fields, show unsaved changes); never mix both inside one form.

## 38. Conversational interface

- **Use when:** messaging, support chat, or an assistant that answers in turns.
- **Avoid when:** the task is better served by a form or a direct manipulation UI; a chat box is not a default for every AI feature.
- **Hierarchy:** the latest exchange and the composer dominate; earlier messages scroll; the assistant's or other person's identity, state (typing, thinking, error) and time are secondary.
- **Responsive:** the composer stays fixed at the bottom above the on-screen keyboard (`env(safe-area-inset-bottom)`, `dvh` units); message width capped at about 70ch on desktop.
- **Structure:** `main > header (participant, status) + ol.log[role=log][aria-live=polite] > li.message (author, time, content, actions) + form.composer (label, textarea with auto-grow, send button)`. Long answers render headings, lists and code blocks; streaming text does not move focus; failed sends keep the text and offer retry.

## 39. Spreadsheet grid editor

- **Use when:** people edit many records in place: bulk pricing, inventory, translations, data cleaning, budgets.
- **Avoid when:** records are edited one at a time with many fields (use master-detail) or users are occasional (use forms).
- **Hierarchy:** the grid dominates; the active cell and its column header are highlighted; a formula or value bar shows the full value of the active cell; changed and invalid cells are marked.
- **Responsive:** desktop and tablet first; on phones fall back to a list of records with a detail editor rather than a tiny grid.
- **Structure:** `div.editor > div.toolbar (undo, filters, bulk actions, save state) + div.valuebar + table[role=grid] (thead sticky, first column sticky, td[aria-selected], inputs only in the active cell)`. Full keyboard model: arrows move, Enter edits, Escape cancels, Tab moves right, Ctrl/Cmd+Z undoes; paste of ranges from other spreadsheets is supported; validation errors are listed and jumpable.
