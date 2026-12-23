# Demos

Seventeen static pages, one HTML file each, no build step. Open `index.html` in a browser, or serve the folder:

```bash
python3 -m http.server 8000 --directory demos
# then open http://localhost:8000
```

| Category | Files | Directions |
| --- | --- | --- |
| SaaS landing page | `saas-swiss.html`, `saas-industrial.html`, `saas-brutalist.html` | Swiss International · Industrial · Brutalist |
| Developer dashboard | `dashboard-command-center.html`, `dashboard-calm.html` | Industrial · Scandinavian |
| Developer tool | `devtool-terminal.html`, `devtool-docs.html` | Terminal (paper) · Swiss + Editorial |
| Fintech application | `fintech-institutional.html`, `fintech-premium.html` | Corporate Institutional · Luxury Minimal |
| Personal portfolio | `portfolio-type.html`, `portfolio-quiet.html` | Experimental Typography · Japanese Minimalism |
| E-commerce | `shop-midcentury.html`, `shop-riso.html` | Mid-century Modern · Risograph Print |
| Admin console | `admin-dense.html` (light and dark, follows the system setting) | Dense Utility |
| Festival programme | `festival-swiss-punk.html` | Swiss Punk |
| Music app | `music-y2k.html` | Y2K |
| Learning (kids, parents pay) | `learn-memphis.html` | Memphis |

Each file opens with its Design Brief in an HTML comment, so you can compare the written decision with the result.

## What these are, and are not

- They are **reference implementations** of the decision process: the same brief rendered in structurally different directions.
- They are **not production templates**. Products, people, numbers and logos are fictional; image areas in the portfolio demo are labelled placeholders.
- Fonts load from Google Fonts. Offline, the pages fall back to system fonts and will look different.
- They were reviewed in headless Chrome at 1440px and 390px wide during development (see `docs/TESTING.md` for what was found and fixed), and every page passes `skills/design-range/scripts/audit_render.mjs` with no findings (the admin console in both colour schemes). They have not been tested in Safari or Firefox.
