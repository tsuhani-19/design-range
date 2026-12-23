# Example: E-commerce

Reference example. Runnable versions: `demos/shop-midcentury.html` and `demos/shop-riso.html` in the repository. Both shops and their products are fictional.

## Brief

"Home page with a product listing for a small independent shop. Show a featured collection, a filterable product grid, prices, stock and a clear path to the product page."

## What an unguided default usually produces

A full-width hero photo with a centred white headline and a "Shop now" pill, a row of three rounded category cards with drop shadows, a four-column product grid where every card has the same 16px radius and soft shadow, Inter or Poppins throughout, and a purple or black accent. It looks like a template and says nothing about what the shop sells or who runs it.

## Shared decisions

- Users: returning customers and people arriving from social posts, mostly on phones, browsing rather than searching.
- Primary task: find something worth opening, then judge price and availability at a glance.
- Hierarchy: 1) featured collection with one clear entry point, 2) product grid with image, name and price at equal weight, 3) filters and sort, 4) delivery and returns reassurance.
- Content shape: gallery plus list attributes (price, stock).
- Accessibility: whole card is one link; price and stock as text; filter count announced; 44px targets on touch.

## Direction A: Catalogue warmth (Mid-century Modern)

For "Oakleaf", a fictional furniture and homeware shop that restores and sells mid-century pieces.

```markdown
**Design Brief**
- Direction: Mid-century Modern: the products are from the period, so the catalogue look is earned. (Rejected: Scandinavian, too close to the big-box furniture look.)
- Layout: split-screen hero with one featured piece (pattern 1), then product listing grid on colour tiles (pattern 34)
- Type: Jost 600 caps for display and labels, Jost 400 body, tabular figures for prices
- Tokens: surface #f5ecd9, alt #fbf6ea, tile #e6d3ac, text #2b2118, muted #5c4b3b, accent #b3471a, teal #1f6f6b, mustard #d9a21b
- Background: warm paper; one mustard arc behind the hero; flat colour tiles
- Shape: radius 4px on controls; starburst badge for "New"
- Motion: tiles lift 3px on hover; starburst turns 15°; none under reduced motion
- Responsive: hero stacks; grid 2 columns on phones; filters into a sheet
- Deliberate exceptions: none
```

```html
<ul class="products" aria-label="Products, 24 results">
  <li>
    <article class="product">
      <a href="/p/kidney-desk">
        <figure><img src="desk.jpg" alt="Teak kidney-shaped desk with two drawers" width="400" height="500"></figure>
        <h2>Kidney desk, teak</h2>
      </a>
      <p class="price"><data value="640">£640</data></p>
      <p class="stock">1 in stock · restored</p>
    </article>
  </li>
</ul>
```

```css
.products { list-style: none; padding: 0; display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 210px), 1fr)); gap: 28px 20px; }
.product figure { margin: 0; aspect-ratio: 4 / 5; background: var(--tile); border-radius: 4px; display: grid; place-items: center; }
.product h2 { font: 500 15px/1.3 "Jost", sans-serif; letter-spacing: .06em; text-transform: uppercase; margin: 12px 0 4px; }
.product a { color: inherit; text-decoration: none; display: block; }
.product a:focus-visible { outline: 3px solid var(--teal); outline-offset: 4px; }
.price { font: 600 16px/1 "Jost", sans-serif; font-variant-numeric: tabular-nums; margin: 0; }
.stock { font-size: 14px; color: var(--text-muted); margin: 4px 0 0; }
```

## Direction B: Small-batch print shop (Risograph Print)

For "Paper Moth", a fictional risograph studio that sells zines, prints and calendars.

```markdown
**Design Brief**
- Direction: Risograph Print: the products are riso prints, so the shop should feel like the work. (Rejected: Editorial, too quiet for posters and zines.)
- Layout: zine-like single column with an overprinted title, then gallery grid of covers (pattern 31) with price and edition size in mono
- Type: Bricolage Grotesque 800 display, IBM Plex Sans body, IBM Plex Mono for prices, editions and dates
- Tokens: surface #f3efe6, text #232323, muted #545049, links #005f99, inks blue #0078bf, pink #ff48b0, yellow #ffe800
- Background: paper with light grain on ink shapes only; overprint with multiply
- Shape: 2px dark-ink borders, no shadows except a flat ink offset on the main button
- Motion: misregistration shifts 2px on hover; nothing loops
- Responsive: one column of covers on small phones, two from 360px
- Deliberate exceptions: duplicated headline layer is decorative and aria-hidden (rendered with CSS content)
```

```css
.covers { list-style: none; padding: 0; display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 160px), 1fr)); gap: 24px; }
.cover img { width: 100%; aspect-ratio: 3 / 4; object-fit: cover; border: 2px solid var(--text); display: block; }
.cover .meta { display: flex; justify-content: space-between; font: 500 13px/1.4 "IBM Plex Mono", monospace; margin-top: 8px; }
.cover .ed { color: var(--text-muted); }
.sold-out { text-decoration: line-through; color: var(--text-muted); }
```

## What to compare

| | Direction A | Direction B |
| --- | --- | --- |
| Structure | Split hero, then even catalogue grid | Single column, overlapping title, cover gallery |
| Type role | Caps labels as catalogue signage | Display type as printed artefact; mono as price tag |
| Colour | Flat earthy fields behind products | Spot inks overprinting each other; products carry their own colour |
| Trust signals | Restoration notes, stock count | Edition size, paper and ink details |

Either can sit on the same product data and the same cart; the direction changes how the shop feels, not how it works.
