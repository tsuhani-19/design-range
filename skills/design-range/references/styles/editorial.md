# Editorial

> Built for reading. Serif text, measured columns, and the calm authority of a well-set publication.

## Design philosophy

Editorial design treats the page as something to be read, not skimmed. Hierarchy comes from typographic craft: a confident headline, a standfirst, a readable text column, captions, pull-quotes and footnotes. It borrows from newspapers and literary journals and is especially strong when the product's value is explained in words (research tools, AI writing products, newsletters, thoughtful SaaS).

## Visual characteristics

- A single dominant reading column (60–72ch) with marginalia or a side column for notes.
- Serif text face, often with a sans for UI labels and metadata.
- Drop caps, small caps, old-style figures, real quotation marks and dashes.
- Horizontal rules and whitespace instead of boxes.
- Images with captions and credits, placed like figures.

## Suitable products

Publishing, blogs and newsletters, research and knowledge tools, AI writing assistants, documentation with narrative, foundations and non-profits, thoughtful B2B marketing sites. Poor for dense dashboards.

## Color direction

Warm off-white paper and near-black ink, with one muted accent (oxblood, ink blue, forest).

```css
:root {
  --surface: #fbf8f3;
  --surface-alt: #f2ede4;
  --text: #1d1b18;
  --text-muted: #5f5a52;   /* 6.4:1 on surface */
  --rule: #d9d1c3;
  --accent: #8a2b1f;       /* oxblood, 8.1:1 */
  --highlight: #f3e3b5;    /* marker highlight for annotations */
}
```

Dark expression: `#171512` surface, `#ebe5da` text, accent lightened to `#e0866f`.

## Typography

- Text serif: **Newsreader**, **Source Serif 4**, **Literata**, **Fraunces** (low "SOFT" and "WONK" axes for text).
- UI sans: **Public Sans**, **IBM Plex Sans**, **Instrument Sans**.
- Scale ratio 1.25. Body 18–21px, `line-height: 1.55–1.65`. Headline 40–64px, `line-height: 1.1`.
- Use `font-feature-settings: "onum", "liga"` for text; `"lnum", "tnum"` for tables.
- Small caps for bylines: `font-variant-caps: all-small-caps; letter-spacing: .04em`.

## Layout

[Editorial columns](../layout-patterns.md#3-editorial-columns), [Minimalist single-column](../layout-patterns.md#22-minimalist-single-column-layout), [Multi-column editorial](../layout-patterns.md#21-multi-column-editorial-layout). The headline can span wider than the text column. Notes sit in a margin column on wide screens and inline on narrow ones.

## Backgrounds

Paper-like solid; an extremely subtle paper grain is acceptable at ≤3% opacity. No patterns behind text.

## Borders and shadows

0–2px radius. Thin rules (`1px solid var(--rule)`), double rules for masthead separation. No shadows.

## Components

- Buttons: text-like with underline, or a modest filled ink button with serif or small-caps label.
- Navigation: masthead with publication-style wordmark, section links in small caps.
- Pull-quote: large italic serif, hanging punctuation, rule above.
- Cards: replaced by article list items (kicker, headline, standfirst, byline).
- Forms (newsletter): single-line input with underline only, inline button.

## Motion

Quiet. Fade-in of images on load, link underline transitions. Reading progress bar is acceptable for long articles.

## Common mistakes

- Using a display serif (high contrast, tight) for body text; choose a text cut.
- Measure over 80ch.
- Justified text without hyphenation, which creates rivers.
- Adding hero gradients or feature cards to a page that should read like an essay.
- Fake quotes or attributions on a real product site.

## Implementation guidance

Set a `--measure: 66ch` token and constrain prose with it. Enable `hyphens: auto` with `lang` set on `<html>` if you justify. Use `text-wrap: pretty` for paragraphs and `text-wrap: balance` for headings where supported.

## CSS example

```css
.article { display: grid; grid-template-columns: 1fr min(66ch, 100%) 1fr; row-gap: 1.25rem; background: var(--surface); color: var(--text); }
.article > * { grid-column: 2; }
.article__headline { grid-column: 1 / -1; justify-self: center; max-width: 20ch; text-align: center; font: 600 clamp(2.5rem, 5vw, 4rem)/1.08 "Newsreader", Georgia, serif; text-wrap: balance; }
.article p { font: 400 1.1875rem/1.62 "Newsreader", Georgia, serif; font-feature-settings: "onum", "liga"; text-wrap: pretty; }
.article p:first-of-type::first-letter { float: left; font-size: 3.6em; line-height: .85; padding: .06em .08em 0 0; color: var(--accent); }
.byline { font: 500 .8125rem/1.4 "Public Sans", sans-serif; font-variant-caps: all-small-caps; letter-spacing: .05em; color: var(--text-muted); }
.pullquote { margin: 2rem 0; padding-top: 1rem; border-top: 1px solid var(--rule); font: italic 400 1.75rem/1.3 "Newsreader", Georgia, serif; hanging-punctuation: first; }
```
