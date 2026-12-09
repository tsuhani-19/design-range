# Example: Fintech application

Reference example. Runnable versions: `demos/fintech-institutional.html` and `demos/fintech-premium.html` in the repository.

## Brief

"Account overview screen for Harbor, a savings and current account app. Show balance, recent transactions, savings goals and a transfer action."

## What an unguided default usually produces

A dark card with a purple-to-pink gradient "credit card" graphic, glassmorphism panels, neon green up-arrows, a donut chart with six bright colours, and Poppins. It looks like a crypto app; for a savings product it undermines trust.

## Shared decisions

- Users: everyday customers, many checking quickly on a phone; some anxious about money.
- Primary task: know "how much do I have and is anything wrong", then move money.
- Hierarchy: 1) available balance, 2) transfer action, 3) recent transactions with anything unusual flagged, 4) goals.
- Content shape: summary + list.
- Accessibility: high stakes; AA minimum, large tap targets, amounts always in text.

## Direction A: Institutional clarity (Corporate Institutional + Scandinavian warmth)

```markdown
**Design Brief**
- Direction: Corporate Institutional, softened — trust and clarity first. (Rejected: Neo-modern — fine, but less reassuring for savers.)
- Layout: single column on mobile; on desktop sidebar dashboard with balance header and transactions table
- Type: Source Sans 3 (700/400), tabular figures for amounts
- Tokens: surface #ffffff, alt #f3f5f8, text #1b2430, muted #4f5b6b, border #c9d1dc, primary #0b4f8a, success #1f7a3d, danger #b42318, focus #ffbf47
- Background: solid · radius 6px · shadows only on menus
- Motion: none beyond state; success confirmation after transfer
- Responsive: transactions table → list rows with amount aligned right
- Deliberate exceptions: none
```

```html
<section class="balance" aria-labelledby="bal-label">
  <p id="bal-label" class="balance__label">Available balance · Current account</p>
  <p class="balance__amount"><span class="currency">£</span>2,481<span class="pence">.36</span></p>
  <a class="btn btn--primary" href="/transfer">Move money</a>
</section>
<table class="tx">
  <caption class="sr-only">Recent transactions</caption>
  <tbody>
    <tr><td>Today</td><td>Northside Grocers</td><td class="num neg">−£42.18</td></tr>
    <tr class="tx--flag"><td>Today</td><td>Unrecognised: PAYSRV*8812 <a href="/tx/8812">Review</a></td><td class="num neg">−£129.00</td></tr>
    <tr><td>Mon</td><td>Salary · Acme Ltd</td><td class="num pos">+£2,350.00</td></tr>
  </tbody>
</table>
```

```css
.balance__amount { font: 700 clamp(40px, 9vw, 64px)/1 var(--font-sans); font-variant-numeric: tabular-nums; letter-spacing: -.02em; margin: 8px 0 20px; }
.balance__amount .currency, .balance__amount .pence { font-size: .5em; font-weight: 600; vertical-align: .55em; }
.tx td { padding: 14px 8px; border-bottom: 1px solid var(--border); }
.num { text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; }
.neg { color: var(--text); } .pos { color: var(--success); }
.tx--flag { background: #fff4e5; } .tx--flag td:first-child { box-shadow: inset 3px 0 0 #8a5a00; }
```

Note: negative amounts stay in text colour with a minus sign; red is reserved for problems, not for every outgoing payment.

## Direction B: Premium tier (Luxury Minimal)

For "Harbor Private", a premium tier for high-balance customers.

```markdown
**Design Brief**
- Direction: Luxury Minimal — calm, spacious, quietly premium. (Rejected: Art Deco — too ceremonial for daily banking.)
- Layout: minimalist single column; balance as the lead with lots of space; transactions as a quiet list
- Type: Bodoni Moda (balance figure, headings), Jost 400 (UI)
- Tokens: surface #f7f4ee, deep #14211b, text #161513, muted #6b665d, rule #d8d2c6, accent #8c7355 (lines only)
- Background: ivory; deep green inverse band for the goals section · hairlines · no radius, no shadows
- Motion: slow 500ms fades; none under reduced motion
- Responsive: already single column; scale down display numerals
- Deliberate exceptions: serif numerals for money — checked for clarity at small sizes; tables use Jost tabular numerals
```

```css
.p-balance { padding: 96px 24px 64px; text-align: center; }
.p-balance__label { font: 400 11px/1 "Jost", sans-serif; letter-spacing: .24em; text-transform: uppercase; color: var(--muted); }
.p-balance__amount { font: 500 clamp(48px, 10vw, 96px)/1 "Bodoni Moda", serif; margin: 24px 0; font-variant-numeric: lining-nums; }
.p-list li { display: flex; justify-content: space-between; padding: 18px 0; border-top: 1px solid var(--rule); font: 400 15px/1.4 "Jost", sans-serif; }
.p-list .amt { font-variant-numeric: tabular-nums; }
```

## Takeaways

- The balance leads in both; the transfer action is obvious in both.
- Status colours are reserved for meaning; neither direction uses gradients for "money vibes".
