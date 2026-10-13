# Supplier list schema

Ori's freelance VAT expenses are **operating costs**, not DevOps/cloud tooling. Freelance work runs on a client platform — do **not** seed or prioritize AWS, GCP, SaaS, or domain registrars unless Ori explicitly adds them.

## Expense categories

| Tag | What belongs here | Examples to discover in mail |
|-----|-------------------|------------------------------|
| `transportation` (`vehicle`) | Fuel, parking, insurance, maintenance, leasing, tolls | Gas stations (Paz, Sonol, Delek), parking apps, insurers, garages |
| `electricity` | Home/office power bills | IEC (חברת החשמל), alternative suppliers |
| `communication` | Phone, mobile, internet | Cellcom, Partner, Pelephone, HOT, Bezeq, Golan, 012 |
| `office` | Rent, supplies, furniture, coworking, accountant | Landlord, Office Depot, KSP, coworking spaces, CPA |
| `other` | Unclear — Ori reviews | — |

Canonical list: `data/subjects/categories.json`. Period summary MD: skill `vat-bimonthly-invoices`.

## Outgoing invoices (Sumit)

Ori bills clients via **Sumit** (סאמיט) — monthly. Not an expense supplier.

- Config: `data/invoicing/sumit.json`
- Portal: https://app.sumit.co.il/?companyid=2156890641&link=logo
- Gmail may contain PDF copies from `@sumit.co.il` — search these first
- Each bi-monthly VAT period needs **2 outgoing invoices** (one per month)
- If Gmail lacks a month → flag for manual export from Sumit

## Expense suppliers — `known.json`

| Field | Required | Description |
|-------|----------|-------------|
| `id` | yes | Stable slug, lowercase-hyphen (`cellcom`, `iec`) |
| `name` | yes | Display name |
| `domains` | yes | Email domains for matching |
| `from_addresses` | no | Exact from addresses when domain is shared |
| `search_queries` | yes | Gmail query strings (without date — agent adds `after:`/`before:`) |
| `tags` | yes | One of: `transportation`, `electricity`, `communication`, `office` (alias `vehicle` → `transportation`) |
| `confidence` | yes | Always `confirmed` in this file |
| `notes` | no | Free text |

## review-queue.json — `candidates[]`

| Field | Required | Description |
|-------|----------|-------------|
| `id` | yes | Slug |
| `from` | yes | Sender address |
| `domain` | yes | Domain extracted from from |
| `sample_subjects` | no | Up to 3 example subjects |
| `first_seen` | yes | ISO date |
| `occurrence_count` | yes | Times seen across runs |
| `suggested_action` | yes | `confirm`, `promote`, or `ignore` |
| `tags` | no | Suggested category if inferable |
| `notes` | no | Why flagged |

## Promotion rules

Promote to `known.json` when Ori says yes, or when **all** of:

1. Same domain seen in 2+ invoice emails across periods
2. Attachment is clearly an invoice/receipt (חשבונית מס / tax invoice)
3. Maps to one of the four expense categories above

## Discovery hints (unconfirmed — find via mail, don't pre-add)

Search Hebrew and English terms:

- `חשבונית`, `חשבונית מס`, `invoice`, `tax invoice`, `receipt`
- Category keywords: `דלק`, `חניה`, `ביטוח`, `חשמל`, `סלולר`, `אינטרנט`, `שכירות`, `משרד`
- Link-only CTAs: `סיכום חודש`, `לצפייה בחשבונית`, `קישור לצפייה`, `החשבונית החודשית`

**Link-only vendors** (often no PDF attachment — follow mail URL; see [link-fetch.md](link-fetch.md)):

| Supplier | Tags | Notes |
|----------|------|-------|
| Pango | `transportation` | Parking monthly — SendGrid → `invoice.pango.co.il` PDF |
| Moovit–Pango | `transportation` | Public transit — statement redirect → PDF |
| Pazomat | `transportation` | Fuel — signed `docs.fuelpic.com` PDF |
| כביש 6 | `transportation` | Magic link expires ~1 month; else SMS OTP personal area |

Optional known.json field: `"delivery": "attachment|mail-link|portal"` — when `mail-link`, always run Step 2D.

**Exclude by default:** cloud providers, SaaS dev tools, domain registrars — not Ori's freelance expense profile.

Each supplier needs confirmation with actual from-addresses from Gmail before promotion to `known.json`.
