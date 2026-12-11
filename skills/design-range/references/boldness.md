# Boldness dial

A second axis next to "which style". Style says what the interface looks like; boldness says how far it goes. Without it, agents either settle into the safe middle or bolt on effects (glow, gradients, blur) and call that bold.

Boldness has three settings. Pick one in the brief.

| Setting | Meaning | Typical words in the request |
| --- | --- | --- |
| **quiet** | Restraint. The content leads and the design stays out of the way. | "clean", "professional", "calm", "safe", "minimal", "conservative" |
| **balanced** (default) | A clear point of view with ordinary proportions. | no signal either way |
| **bold** | A memorable, opinionated page. One thing is pushed to an extreme on purpose. | "bold", "crazy", "wild", "unusual", "memorable", "stand out", "experimental", "make it pop" |

If the request gives no signal, use balanced. If the user says "make it bolder" or "calmer" on an existing page, that is Refine mode: move the page one setting and change only the dimensions below.

## Where boldness comes from

Bold comes from **scale, colour blocking, typography and structure**. It does not come from glow, blur, gradients or more elements. A bold page is usually simpler than a balanced one, because one idea is turned all the way up.

| Dimension | quiet | balanced | bold |
| --- | --- | --- | --- |
| Style pool (see [visual-styles.md](visual-styles.md)) | Swiss, Scandinavian, Japanese minimalism, Corporate, Monochromatic, Architectural | the matrix's first choices, after the finalist rule | Neo-brutalist, Brutalist, Bauhaus, Experimental typography, Maximalist, Retro-futurism, Art Deco, Editorial (dark or oversized) |
| Type scale | ratio 1.2 to 1.25, hero 40 to 64px | ratio 1.25 to 1.333, hero 56 to 96px | ratio 1.5 or more, hero 120 to 340px, one oversized element per view |
| Colour | neutrals plus one accent used for one role | neutrals plus one or two accents | two or three flat saturated colours plus ink and paper, used as blocks, or a near-black ground with one pale accent |
| Layout | single column or a calm grid, generous space | grid with one asymmetry | broken grid, deliberate overlap of shapes and type, scale contrast, rotation used once |
| Structure | familiar patterns | familiar patterns, one variation | a layout that comes from the product (a sequencer grid, a star chart, a ledger) |
| Borders and shadow | hairlines, no shadow | hairlines, restrained shadow | thick rules and hard offset shadows, or none at all |

## Rules for bold

1. **One signature move.** Name it in the brief, for example "wordmark collides with the shapes" or "the hero is a constellation drawn as the chart". If you cannot name it, the page is busy, not bold.
2. **The floor does not move.** Bold pages meet the same 4.5:1 body contrast, 44px targets, visible focus, reduced motion and mobile fit as quiet ones. Measure it; saturated colour is where contrast fails quietly. Example from testing: near-black text on a bright red `#e63a1e` measures 4.49:1, which fails body text by a hair. Nudging the red to `#ee4b30` gave 5.11:1 and the look survived.
3. **Text over shapes is fine, text over text is a bug.** Decorative shapes sit behind the type and are `aria-hidden`. Giant type may crowd or touch a shape. Two pieces of text must never overlap.
4. **Check phones.** Oversized type is the usual overflow bug. Use `clamp()` with a minimum that still fits five or six characters at 390px, and confirm with `scripts/check_render.py`.
5. **Domain cap.** For banks, health, government and legal services, bold stops at balanced unless the user explicitly asks for more. Trust comes first there.
6. **Do not invent content for drama.** Bold copy is short and specific. It still uses placeholders, not made-up statistics or customers.
7. **Never fake bold with effects.** If the only difference from balanced is more glow, blur or gradient, the dial did not move.

## Writing it in the brief

Add one line to the Design Brief:

```markdown
- Boldness: bold, because the user asked for "something crazy" and the product is a creative tool. Signature move: the wordmark collides with three flat shapes. Domain cap: none.
```

A worked example with measured contrast is in [../examples/bold.md](../examples/bold.md).
