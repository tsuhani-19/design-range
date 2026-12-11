# Example: a bold landing page

**Request.** "Build a landing page for a modular drum machine. Make it bold and unusual."

## Design Brief

- Product / users / primary task: a software drum machine for hobby producers. They arrive curious and decide in a few seconds. Task: start building a beat.
- Hierarchy: 1) the wordmark, 2) the sequencer grid as proof of the product, 3) three parts of the machine. Content shape: demonstration, then three short claims.
- Direction: Bauhaus with Neo-brutalist rules. Finalists: Bauhaus and Experimental typography. Bauhaus wins because the product is literally blocks and a grid, so geometry carries the idea. Rejected: Experimental typography, which would leave the grid nothing to do.
- Boldness: bold, because the user asked for "bold and unusual" and the product is creative. Signature move: the wordmark collides with a circle, a triangle and a tilted square.
- Layout: typography-led hero with overlapping shapes; a full-width sequencer panel; three flat colour blocks; a full-bleed closing band.
- Type: Archivo Black (display) / Space Grotesk (text) / Space Mono (labels) · hero clamp(60px, 23vw, 340px).
- Tokens: paper `#f2ede0`, ink `#111111`, red `#ee4b30`, yellow `#ffc82e`, blue `#1f4fd8`. Roles: red and yellow are block fills with ink text, blue is a block fill with white text.
- Contrast (measured): ink on paper 16.15:1, ink on yellow 12.19:1, white on blue 6.63:1, ink on the first red `#e63a1e` 4.49:1 (fails body text), ink on the adjusted red `#ee4b30` 5.11:1.
- Background / borders / shadow: solid paper; 3px ink rules; 8px hard offset shadows on panels only.
- Motion: none needed. Buttons shift 3px on hover; honoured by reduced motion because they do not animate position over time.
- Responsive: sequencer rows reflow from 16 to 8 columns; shapes hide below 900px; wordmark scales with `clamp()`.
- Deliberate exceptions to the reflex list: none (no gradients, glass, glow or purple).

## What testing caught

- The tilted marquee bar made the page scroll sideways at every width. Fix: wrap it in an `overflow: hidden` container.
- The wordmark was clipped at 390px with a 120px minimum. Fix: a 60px minimum, so five letters fit.
- The sequencer squares were about 10px at 390px. Fix: eight columns, two bars per row.
- The first red failed body contrast by 0.01. Fix: lighten the red, not the type size.
