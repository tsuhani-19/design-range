# Visual styles: index and selection

Twenty directions. Each is a complete system with its own type, layout logic, surfaces, borders, components and motion; read the chosen file in `styles/` before building. This file helps you choose.

## Contents

1. Product-to-direction matrix
2. Style comparison (one line per axis)
3. How the styles differ structurally
4. Combining and adapting styles
5. Style files

## 1. Product-to-direction matrix

Candidates are ordered by typical fit. Pick using the product's users, primary task and content shape, not by taking the first entry every time.

| Product category | Strong candidates | Use with care | Usually wrong |
| --- | --- | --- | --- |
| Developer tool / CLI / API product | Terminal, Swiss International, Industrial, Architectural Minimalism | Brutalist (if the brand is irreverent), Neo-modern | Luxury Minimal, Art Deco, Organic |
| Developer SaaS marketing site | Swiss International, Editorial, Industrial, Neo-brutalist | Neo-modern (justify it), Retro-futurism | Corporate Institutional (too stiff) |
| Internal dashboard / ops console | Industrial, Scandinavian, Swiss International, Terminal | Monochromatic | Maximalist, Experimental Typography |
| Analytics / BI | Swiss International, Scandinavian, Monochromatic | Industrial | Brutalist |
| Fintech consumer app | Scandinavian, Neo-modern, Luxury Minimal (premium tiers) | Monochromatic | Brutalist, Retro-futurism |
| Banking / insurance / institutional finance | Corporate Institutional, Swiss International, Editorial | Luxury Minimal (private banking) | Neo-brutalist, Maximalist |
| Trading / crypto terminal | Industrial, Terminal, Monochromatic | Retro-futurism | Organic, Japanese Minimalism |
| Personal portfolio (designer) | Experimental Typography, Contemporary Magazine, Japanese Minimalism, Brutalist | Maximalist | Corporate Institutional |
| Personal portfolio (engineer) | Terminal, Swiss International, Editorial, Architectural Minimalism | Neo-brutalist | Art Deco |
| Architecture / interiors / real estate | Architectural Minimalism, Japanese Minimalism, Luxury Minimal | Art Deco (heritage brands) | Neo-brutalist |
| Fashion / luxury retail | Luxury Minimal, Contemporary Magazine, Art Deco | Experimental Typography | Industrial |
| Publishing / news / blog | Editorial, Contemporary Magazine, Swiss International | Monochromatic | Terminal |
| Wellness / food / sustainability | Organic, Scandinavian, Japanese Minimalism | Editorial | Industrial, Terminal |
| Government / healthcare / education portals | Corporate Institutional, Scandinavian | Swiss International | Brutalist, Experimental Typography |
| Creative agency / studio | Experimental Typography, Maximalist, Neo-brutalist, Bauhaus | Brutalist | Corporate Institutional |
| Events / music / culture | Maximalist, Bauhaus, Retro-futurism, Experimental Typography | Art Deco | Scandinavian |
| Hardware / manufacturing / logistics | Industrial, Swiss International | Retro-futurism | Luxury Minimal |
| Kids / playful consumer | Neo-brutalist, Bauhaus, Organic | Maximalist | Monochromatic, Terminal |
| AI product (consumer) | Editorial, Scandinavian, Japanese Minimalism, Neo-brutalist | Neo-modern, Retro-futurism | — (avoid the default violet-glow look unless it is the brand) |
| Documentation site | Swiss International, Editorial, Terminal | Scandinavian | Maximalist |

## 2. Style comparison

| Style | Mood | Type core | Layout logic | Surfaces | Radius / borders / shadow | Motion |
| --- | --- | --- | --- | --- | --- | --- |
| Swiss International | Objective, ordered | Neo-grotesque, flush-left, strong scale contrast | Strict modular grid, asymmetry | Flat white/one colour | 0 radius, hairline rules, no shadow | Minimal, linear |
| Editorial | Considered, literate | Text serif + restrained sans | Columns, generous measure, pull-quotes | Paper-like off-white | 0–2px, rules not boxes | Quiet fades |
| Brutalist | Raw, honest, confrontational | System/mono, default-looking | Document flow, exposed structure | Default white/grey, raw colour | Visible 1–3px borders, no polish | None or abrupt |
| Neo-brutalist | Loud, friendly, graphic | Chunky grotesque | Blocky stacked sections, offset elements | Flat saturated fills | 2–4px black borders, hard offset shadows | Snappy translate |
| Luxury Minimal | Restrained, expensive | High-contrast serif display + light sans | Sparse, centred or wide-margin | Ivory, black, deep tone | Hairlines, no shadow | Slow, long eases |
| Japanese Minimalism | Calm, intentional emptiness | Mincho serif or light gothic, vertical rhythm | Asymmetric balance, ma (negative space) | Washi off-white, sumi black | Thin rules, no shadow | Very slow, subtle |
| Bauhaus | Constructive, primary | Geometric sans, bold | Geometric blocks, circles/squares/triangles | Primary colour fields | 0 or full circles, no shadow | Mechanical, rotational |
| Art Deco | Glamorous, ceremonial | Display caps with wide tracking | Symmetry, frames, vertical emphasis | Deep tones + metallic accent | Double rules, stepped frames | Reveal, shimmer (sparing) |
| Industrial | Functional, technical | Condensed sans + mono data | Dense panels, labelled zones | Steel greys, safety accent | Square, 1px dividers, inset | Fast, mechanical |
| Retro-futurism | Optimistic, sci-fi | Extended/wide display, mono | Horizon lines, panels, HUD | Dark or chrome, gradients as material | Chamfers, glows (justified) | Scanlines, slow drift |
| Organic | Warm, natural | Soft serif + humanist sans | Flowing, irregular, overlapping | Earth tones, paper/grain | Large soft radii, blob shapes | Gentle easing, growth |
| Maximalist | Abundant, expressive | Multiple display faces | Layered, collage, dense | Pattern, image, colour clash | Mixed | Lots, but choreographed |
| Monochromatic | Focused, disciplined | One family, weight-driven | Any; hierarchy by tone | One hue in tints/shades | Consistent and subtle | Minimal |
| Corporate Institutional | Trustworthy, clear | Humanist sans + text serif optional | Conventional grids, predictable nav | White, institutional blue/green | Small radius, light borders | Utilitarian |
| Neo-modern | Polished, product-forward | Clean modern sans | Product UI showcase, sections | Light/dark neutrals, soft gradients | Medium radius, layered soft shadows | Smooth, springy |
| Terminal | Precise, hacker-native | Monospace everything | Character grid, panes | Near-black or paper, ANSI accents | Box-drawing borders, none | Cursor blink, type-on (sparingly) |
| Scandinavian | Light, friendly, functional | Humanist/geometric sans | Airy grids, generous padding | Warm whites, muted pastels | Small–medium radius, very soft | Gentle, short |
| Contemporary Magazine | Bold, curated | Big serif display + grotesque | Asymmetric magazine spreads | Image-led, colour blocks | Mixed, editorial rules | Scroll-driven reveals |
| Experimental Typography | Artful, provocative | Variable/display type as image | Type-led compositions | Often plain to let type lead | Minimal | Type animation (axes) |
| Architectural Minimalism | Spatial, structural | Light grotesque, wide tracking | Large planes, strong alignments, section lines | Concrete, stone, white | 0 radius, fine lines, cast-like shadow rarely | Slow pans, parallax-lite |

## 3. How the styles differ structurally

Use these contrasts to check two candidate directions are genuinely different (essential in Explore mode):

- **Grid vs flow vs composition.** Swiss, Industrial and Corporate are grid-driven. Brutalist and Terminal follow document or character flow. Maximalist, Contemporary Magazine and Experimental Typography are composed like posters.
- **Line vs fill vs depth.** Editorial, Japanese, Architectural and Swiss define space with lines and whitespace. Bauhaus, Neo-brutalist and Maximalist use filled colour blocks. Neo-modern and Retro-futurism use depth (shadow, glow, layering).
- **Type role.** In Experimental Typography and Contemporary Magazine, type is the image. In Industrial and Terminal, type is data. In Luxury and Art Deco, type is ornament. In Scandinavian and Corporate, type is service.
- **Density.** High: Industrial, Terminal, Maximalist, Brutalist. Medium: Swiss, Editorial, Corporate, Neo-modern. Low: Luxury, Japanese, Architectural, Scandinavian.
- **Corner language.** Square (Swiss, Brutalist, Industrial, Architectural, Terminal), soft (Scandinavian, Neo-modern, Organic), geometric-mixed (Bauhaus, Art Deco stepped corners), hard-outlined (Neo-brutalist).

## 4. Combining and adapting styles

- **One primary, one accent at most.** Example: Editorial primary with Terminal code blocks for a developer blog. Take the accent style's components only, not its whole surface system.
- **Brand overrides palette, not structure.** If the brand colour is fixed, keep the style's structure and remap tokens.
- **Product UI inside marketing.** Marketing pages can follow one direction while embedded product screenshots keep the product's real UI. Do not restyle the screenshot to match.
- **Dark mode.** Most directions have a light and a dark expression; each style file notes it. Do not assume dark equals "technical".

## 5. Style files

| File | One-line summary |
| --- | --- |
| [styles/swiss-international.md](styles/swiss-international.md) | Grid, grotesque, objectivity, asymmetric balance. |
| [styles/editorial.md](styles/editorial.md) | Long-form reading, serif text, column rhythm. |
| [styles/brutalist.md](styles/brutalist.md) | Raw HTML honesty, exposed structure, defaults on purpose. |
| [styles/neo-brutalist.md](styles/neo-brutalist.md) | Thick outlines, hard shadows, flat saturated colour. |
| [styles/luxury-minimal.md](styles/luxury-minimal.md) | Space, high-contrast serif, restraint as signal. |
| [styles/japanese-minimalism.md](styles/japanese-minimalism.md) | Ma, asymmetry, quiet materials, slow rhythm. |
| [styles/bauhaus.md](styles/bauhaus.md) | Primary colours, geometric forms, constructive layout. |
| [styles/art-deco.md](styles/art-deco.md) | Symmetry, frames, metallic accents, ceremonial caps. |
| [styles/industrial.md](styles/industrial.md) | Panels, labels, condensed type, dense function. |
| [styles/retro-futurism.md](styles/retro-futurism.md) | Wide type, horizons, chrome and glow as material. |
| [styles/organic.md](styles/organic.md) | Earth tones, soft shapes, texture, warmth. |
| [styles/maximalist.md](styles/maximalist.md) | Layering, clash, pattern, choreographed abundance. |
| [styles/monochromatic.md](styles/monochromatic.md) | One hue, hierarchy through tone and weight. |
| [styles/corporate-institutional.md](styles/corporate-institutional.md) | Trust, clarity, convention, accessibility first. |
| [styles/neo-modern.md](styles/neo-modern.md) | Polished product SaaS, used deliberately. |
| [styles/terminal.md](styles/terminal.md) | Monospace grid, panes, command-line idioms. |
| [styles/scandinavian.md](styles/scandinavian.md) | Light, functional, friendly, muted colour. |
| [styles/contemporary-magazine.md](styles/contemporary-magazine.md) | Spreads, big serif display, image-led pacing. |
| [styles/experimental-typography.md](styles/experimental-typography.md) | Type as image, variable axes, rule-breaking with control. |
| [styles/architectural-minimalism.md](styles/architectural-minimalism.md) | Planes, alignments, material neutrals, spatial calm. |
