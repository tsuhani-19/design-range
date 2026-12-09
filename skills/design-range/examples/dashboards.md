# Example: Developer dashboard

Reference example. Runnable versions: `demos/dashboard-command-center.html` and `demos/dashboard-calm.html` in the repository.

## Brief

"Design the main dashboard for Fleet, a service that monitors deployments across ~40 microservices: deploy status, error rates, latency, recent incidents."

## What an unguided default usually produces

Four KPI cards with icons and green/red percentage pills, a big area chart with a gradient fill, a "recent activity" card, all in rounded white cards with shadows on a light grey page, Inter everywhere. Every service looks equally important; nothing tells the on-call engineer what needs attention.

## Shared decisions

- Users: on-call engineers (scan under stress, many times a day) and team leads (weekly review).
- Primary task: see what is broken or degrading, and drill into it.
- Hierarchy: 1) anything failing now, 2) services trending worse, 3) recent deploys, 4) overall health.
- Content shape: dense-tabular with status; exceptions first.

## Direction A: Command center (Industrial)

```markdown
**Design Brief**
- Direction: Industrial — expert users, high density, colour as signal only. (Rejected: Terminal — logs are secondary here.)
- Layout: command-center grid: alert strip (top), service matrix (primary), deploy timeline (right), incident log (bottom)
- Type: Barlow Condensed labels, IBM Plex Sans text, IBM Plex Mono values
- Tokens: surface #16181b, panel #1e2125, line #343a41, text #e3e6ea, muted #9aa3ad, signal #ff7a1a, ok #4cc38a, warn #f2c94c, fault #ff5c5c
- Background: solid graphite · radius 0–2px · panels separated by 1px gaps · no shadows
- Motion: value updates flash background for 600ms; no entrance animation
- Responsive: large-screen first; at < 900px collapse to alerts → failing services → deploys
- Deliberate exceptions: dark theme — justified for long on-call sessions and wall displays
```

Service matrix row (status always has text, not only colour):

```html
<tr class="svc svc--fault">
  <th scope="row">payments-api</th>
  <td><span class="status status--fault">Failing</span></td>
  <td class="num">4.8%</td><td class="num">812 ms</td>
  <td><svg class="spark" viewBox="0 0 60 16" aria-label="Error rate rising over 1 hour"><polyline points="0,14 10,13 20,12 30,12 40,8 50,5 60,2"/></svg></td>
  <td><a href="/services/payments-api">Open</a></td>
</tr>
```

```css
.svc th { font: 500 13px/1.2 var(--font-mono); text-align: left; }
.svc td, .svc th { padding: 8px 12px; border-bottom: 1px solid var(--line); }
.svc--fault { background: color-mix(in srgb, var(--fault) 9%, var(--panel)); }
.spark { width: 60px; height: 16px; fill: none; stroke: currentColor; stroke-width: 1.5; }
.svc--fault .spark { color: var(--fault); }
```

## Direction B: Calm overview (Scandinavian)

```markdown
**Design Brief**
- Direction: Scandinavian — for team leads and less technical stakeholders; calm, readable, friendly without being cute. (Rejected: Swiss — too austere for the mixed audience.)
- Layout: sidebar dashboard; "Needs attention" list leads; health summary as soft tiles; deploy timeline
- Type: Albert Sans 600 headings, Nunito Sans text, tabular numbers
- Tokens: surface #faf8f5, raised #fff, text #23272b, muted #5d646b, border #e2ddd5, accent #3e6a8a, soft fills sage/blush/mustard
- Background: solid warm white; soft fill tiles · radius 12px containers, 8px controls · one soft shadow for popovers only
- Motion: gentle 200ms transitions; checkmark draw when an incident is resolved
- Responsive: sidebar → bottom bar; tiles 4 → 2 → 1; attention list stays first
- Deliberate exceptions: cards for health tiles — justified, each service group is an independent unit
```

```html
<section aria-labelledby="attn">
  <h2 id="attn">Needs attention <span class="count">2</span></h2>
  <ul class="attn">
    <li class="attn__item attn__item--fault"><strong>payments-api</strong> error rate 4.8% (normally under 0.5%) <a href="/services/payments-api">Investigate</a></li>
    <li class="attn__item attn__item--warn"><strong>search</strong> latency up 38% since the 14:02 deploy <a href="/deploys/8812">View deploy</a></li>
  </ul>
</section>
```

```css
.attn { list-style: none; padding: 0; display: grid; gap: 8px; }
.attn__item { display: flex; gap: 12px; align-items: baseline; padding: 14px 16px; border-radius: 12px; background: var(--raised); border: 1px solid var(--border); }
.attn__item::before { content: ""; flex: none; width: 10px; height: 10px; border-radius: 50%; translate: 0 1px; }
.attn__item--fault { background: var(--blush); border-color: transparent; } .attn__item--fault::before { background: #b42318; }
.attn__item--warn { background: var(--mustard); border-color: transparent; } .attn__item--warn::before { background: #8a5a00; }
.attn__item a { margin-left: auto; color: var(--accent); font-weight: 600; }
```

## Takeaways

- Both directions put exceptions first; the default put totals first.
- Direction A uses a table, not cards, because services are compared across the same attributes.
- Direction B uses tiles only where items are independent, and still leads with a list.
