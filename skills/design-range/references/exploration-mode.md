# Exploration mode

Use when the user asks to see options, directions, concepts or a moodboard, or says they are unsure what the product should look like. Do not use it when the user wants a quick implementation or has already specified a style.

## Contents

1. Process
2. The seven-axis difference test
3. Presenting directions
4. Optional previews
5. After the user chooses
6. Worked example: developer SaaS

## 1. Process

1. Run decision-engine steps 1–4 once (product, users, primary task, hierarchy). These are shared by all directions.
2. Pick three styles from the matrix in [visual-styles.md](visual-styles.md) that each fit the product **for a different reason** (e.g. one for clarity, one for character, one for boldness). Read each style file.
3. For each, decide layout, typography, colour tokens, background, components, navigation and hierarchy treatment.
4. Run the seven-axis difference test. Replace any direction that fails.
5. Present all three compactly. Recommend one, with a reason. Ask the user to choose (or mix) before major implementation.

## 2. The seven-axis difference test

Every pair of directions must differ on at least five of these seven axes, and must differ on **layout** and **typography**:

| Axis | Differs when… |
| --- | --- |
| Layout | Different primary pattern (e.g. typography-led hero vs. split-screen vs. sticky storytelling) |
| Typography | Different classification or pairing (grotesque vs. serif vs. mono), not just weight |
| Colour | Different strategy (monochrome vs. accent-driven vs. high-contrast), not just a hue swap |
| Background | Different surface treatment (solid vs. grid vs. photography) |
| Component treatment | Different corner/border/shadow language |
| Navigation | Different structure or placement (top text row vs. floating pill vs. sidebar index) |
| Visual hierarchy | Different lead element (headline vs. product UI vs. code/output) |

If two directions differ only in colour, they are one direction. Replace one.

## 3. Presenting directions

Use this structure per direction (keep each under ~15 lines):

```markdown
### Direction A — Swiss editorial
**Idea:** Information-first, confident, grid-led. Feels like a well-made technical manual.
- Layout: typography-led hero on a 12-col grid; numbered sections with rules; docs-style feature list
- Type: Schibsted Grotesk 700/400 + JetBrains Mono for code
- Colour: white, ink, one red accent for links and key numbers
- Background: solid; faint grid only in the hero
- Components: square buttons, rule-separated lists, no cards
- Navigation: single text row aligned to columns
- Hierarchy lead: the headline and one code sample
- Best for: credibility with senior engineers · Risk: can feel austere
```

Then a short comparison table (axis × direction) and a recommendation: "I recommend B because <reason tied to users/primary task>. Pick A, B, C, or a mix (e.g. B's layout with A's typography)."

## 4. Optional previews

If the user wants to see them, or the environment makes it cheap:

- Build three minimal static previews (one hero + one content section each) as separate HTML files or routes, using each direction's tokens.
- Keep previews small and disposable (`/design-previews/a.html` etc.), and say they are previews, not the implementation.
- If screenshot tooling is available, capture each at desktop and mobile and show them. Otherwise say they were not visually verified.

## 5. After the user chooses

- Write the full Design Brief for the chosen (or mixed) direction.
- Delete or keep previews according to the user's preference.
- Implement in Build mode, then critique.
- If the user mixes directions, re-check coherence: type, colour and layout must still feel like one system.

## 6. Worked example: developer SaaS

Product: a hosted CI service for monorepos. Users: staff engineers and platform teams. Primary task: understand speed claims and start a trial.

| Axis | A — Swiss editorial | B — Industrial technical | C — Brutalist experimental |
| --- | --- | --- | --- |
| Layout | Typography-led hero, numbered rule-separated sections | Command-center style hero showing a live build graph; panels below | Document flow, giant headline, raw benchmark table as hero |
| Typography | Schibsted Grotesk + JetBrains Mono | Barlow Condensed labels + IBM Plex Sans/Mono | Times New Roman display + system mono |
| Colour | White, ink, red accent | Graphite, safety orange signal, status greens/reds | White, black, pure blue links, yellow highlight |
| Background | Solid, hero grid | Graphite with faint 8px grid | Solid white |
| Components | Square, rules, no cards | Labelled panels, LED status, condensed caps buttons | Bordered boxes, `[ Start trial ]` |
| Navigation | Text row on grid | Top bar with environment switcher look | Plain link list in a bordered box |
| Hierarchy lead | Headline + one config snippet | Live pipeline visual | Benchmark table |

Recommendation: B, because the audience evaluates CI by watching pipelines; showing a realistic build graph communicates speed more directly than a claim. A is the safer brand choice; C suits a contrarian brand voice.
