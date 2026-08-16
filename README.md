# creovantallc.com

Static marketing site for **CREOVANTA LLC**. No build step, no dependencies — plain HTML, one CSS file, one JS file.

---

## Before you go live — fill these in

Two placeholders appear across the site. Find and replace both, then commit.

| Placeholder | Replace with | Appears in |
|---|---|---|
| `{{STATE}}` | State of formation, e.g. `Wyoming` | about, contact, terms, privacy |
| `{{BUSINESS ADDRESS}}` | Full registered address incl. country | about, contact, terms, privacy, refund-policy |

```bash
grep -rl "{{STATE}}" . | xargs sed -i '' 's/{{STATE}}/Wyoming/g'          # macOS
grep -rl "{{BUSINESS ADDRESS}}" . | xargs sed -i '' 's|{{BUSINESS ADDRESS}}|30 N Gould St, Sheridan, WY 82801, USA|g'
```

(On Windows/Linux drop the `''` after `-i`.)

A registered business address is not optional for Stripe or for most merchant accounts. If you do not want a home address public, use your registered agent or a virtual office address — it must be one that can receive mail.

**Also check before launch:**
- Prices on `/pricing` — currently $690 / $1,900 / $3,800 plus a rate table. Change them to whatever you will actually charge; they must match what you charge in Stripe.
- Effective dates on the three legal pages (currently 1 January 2026).
- Support hours and response time (currently Mon–Fri 09:00–18:00 UTC, 1 business day).
- Have the legal pages reviewed by a lawyer in your state. They are solid drafts, not legal advice.

---

## Deploy

```bash
git init
git add .
git commit -m "CREOVANTA LLC website"
git branch -M main
git remote add origin https://github.com/<you>/creovanta-site.git
git push -u origin main
```

Then in Vercel: **Add New → Project → import the repo**.

- Framework preset: **Other**
- Build command: *(leave empty)*
- Output directory: *(leave empty)*

Deploy, then **Settings → Domains → add `creovantallc.com` and `www.creovantallc.com`**, and point your DNS at Vercel's records.

`vercel.json` already sets clean URLs (`/pricing`, not `/pricing.html`), security headers and asset caching.

---

## Contact form

The form on `/contact` currently falls back to opening the visitor's mail client addressed to `contact@creovantallc.com`. That works, but you will lose enquiries from people without a mail client configured.

To collect submissions properly, create a form endpoint (Formspree, Basin, Web3Forms — all have free tiers) and set it on the form tag in `contact.html`:

```html
<form class="form" id="enquiry" action="https://formspree.io/f/YOUR_ID" method="post">
```

`main.js` detects an `http` action and stops intercepting the submit automatically. No other change needed.

---

## Editing content

Pages are plain HTML — edit them directly. `build.py` is the generator used to create them from a shared header/footer; if you re-run it, it **overwrites** every page except `index.html`, so either edit the HTML directly and delete `build.py`, or make your changes inside `build.py` and re-run it.

Design tokens (colours, fonts, spacing) live at the top of `assets/style.css` under `:root`.

---

## Structure

```
index.html          Home
services.html       Nine services, anchored (#campaigns, #static, #video …)
pricing.html        Packages, rate table, billing terms
about.html          Company, commitments, restricted categories, entity details
contact.html        Enquiry form + business details
terms.html          Terms of Service
privacy.html        Privacy Policy
refund-policy.html  Refund & Cancellation Policy
404.html            Not found
assets/style.css    Design system
assets/main.js      Nav, scroll reveal, form fallback
vercel.json         Clean URLs, headers, caching
robots.txt / sitemap.xml
```
