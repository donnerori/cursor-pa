---
name: vat-collect
description: Gather and tag VAT invoices for a bi-monthly period; write period summary MD
---

# VAT collect

Data under `$MY_PA_HOME` (default `/Users/ori/my-pa`).

**Prefer skill `vat-bimonthly-invoices`** (tagged MD per period). Collection details: `vat-invoice-collection`. Auth issues: `google-workspace-mcp-setup`.

1. Confirm period ID (`YYYY-MMstart-MMend`, e.g. `2025-05-06`)
2. Track A — Sumit outgoing (expect 2 months)
3. Track B — Gmail/Drive expenses; tag subjects from `$MY_PA_HOME/data/subjects/categories.json`
4. **Link-fetch** — for no-attachment invoice mails (Pango, Moovit–Pango, Pazomat, …) follow signed PDF URLs per skill `vat-invoice-collection` → `link-fetch.md` before asking Ori to portal-login
5. Manifest → `$MY_PA_HOME/data/invoices/{period}-manifest.json`
6. One MD → `$MY_PA_HOME/invoices-output/{period}/_PERIOD-SUMMARY.md`
7. Optional visual include/exclude — skill `invoice-include-review` (canvas `invoice-include-review.canvas.tsx`)
8. Status summary for Ori (counts by subject + needs review)
