---
name: map-supplier-services
description: >-
  Fetches every product a person holds at a supplier that already has a
  products reader, by running that reader rather than exploring the site.
  Writes cursor-pa-data/etl/raw/fetched/service-portal/<supplier>/ (json) and
  etl/indexed/service-portal/<supplier>/ (md). Use when the user asks to
  fetch, list, or refresh insurances, policies, plans, or services at AIG,
  Migdal, or another private zone. A supplier with no reader is mapped once,
  then fetched the same way.
---

# Map supplier services

Read-only. Do not pay, renew, change a payment method, or file a claim.

A supplier in the table below is a run of its reader. Do not open Chrome DevTools, do not snapshot the menu, and do not write a new walker for it.

## Known suppliers

One sign-in covers every concept on the same website. Use the concept in this table.

| Supplier | Sign in with | Reader | Playbook | Reading folders |
|---|---|---|---|---|
| AIG | `services/insurance/home/aig` | `src/products/aig.js` | `playbooks/aig.md` | `etl/indexed/service-portal/aig/` + `etl/raw/fetched/service-portal/aig/` |
| Migdal | `services/insurance/life/migdal` | `src/products/migdal.js` | `playbooks/migdal.md` | `etl/indexed/service-portal/migdal/` + `etl/raw/fetched/service-portal/migdal/` |
| Clal | `services/insurance/life/clal` | `src/products/clal.js` | `playbooks/clal.md` | `etl/indexed/service-portal/clal/` + `etl/raw/fetched/service-portal/clal/` |
| Harel | `services/insurance/life/harel` | `src/products/harel.js` | `playbooks/harel.md` | `etl/indexed/service-portal/harel/` + `etl/raw/fetched/service-portal/harel/` |
| Phoenix | `services/insurance/travel/phoenix` | `src/products/phoenix.js` | `playbooks/phoenix.md` | `etl/indexed/service-portal/phoenix/` + `etl/raw/fetched/service-portal/phoenix/` |

Paths are under `/Users/ori/Documents/cursor-pa-tools/service-portal` except the reading folders, which are under `/Users/ori/Documents/cursor-pa-data`. Bituach Haklai and Libra have sign-in maps and playbooks, and no reader. On 23 Nov 2026 Bituach Haklai stopped at a reCAPTCHA image challenge, and Libra's send step returned a login error. Neither is a known supplier until a reader exists.

## Fetch

From `service-portal`, with today's date in Asia/Jerusalem:

```bash
PLAYWRIGHT_BROWSERS_PATH="$HOME/Library/Caches/ms-playwright" \
  node scripts/fetch-products.mjs <service-id> \
  /Users/ori/Documents/cursor-pa-data/etl/raw/fetched/service-portal/<supplier>/<date>-reading.json
```

The script opens that service's saved profile, signs in only when the login form is on screen, runs the reader, writes the JSON, and closes the portal windows. The SMS code is not printed. Do not pass a password.

Then write `<date>-insurances.md` for an insurer, or `<date>-services.md` otherwise, under `etl/indexed/service-portal/<supplier>/`. Follow the previous file there: link the service concepts, then a table of active products and a table of past products. Use only what the JSON says. Translate a product name and keep the Hebrew in parentheses. A field the pages do not show is left out. The indexed file's frontmatter `inputs:` names the fetched JSON path and sha256.

When the reading contradicts a service concept, say so. Do not edit the concept.

## When the script cannot start

| Message | What to do |
|---|---|
| `Opening in existing browser session` | An earlier portal Chrome still holds `profiles/google-messages-chrome` or this service's profile. Close that portal Chrome, then run the script again. Leave the everyday Chrome alone. |
| `No products reader` | This supplier is a first fetch. |
| Login form still present after the script | Read that supplier's playbook and fix the sign-in map in `src/adapters.js`. Run the script again. Do not click through the site by hand. |
| The reader returns only a heading, or a page the playbook names is missing | Read the playbook, fix `src/products/<supplier>.js`, and run the script again. |

`portal_sign_in` then `portal_products` is the same fetch when those tools are in the chat. Prefer the script when they are not. Do not invent a third path.

## First fetch

Only when the table has no reader for this supplier. The fetch script exits immediately with `No products reader` and does not sign in.

1. Add a sign-in map if `src/adapters.js` has none. The steps are "Adding a service" in `service-portal/README.md`.
2. Sign in with `portal_sign_in`, or `signIn` from `src/signin.js`, with `PORTAL_DEBUG_PORT=9341`. Leave that window open.
3. Walk with Chrome DevTools MCP attached to that port. Write `playbooks/<supplier>.md` (fields, pages, what not to click, quirks) and `src/products/<supplier>.js`, and set `products` on the sign-in map.
4. Run the fetch command above. The next request for this supplier uses that command and does not walk the site again.
