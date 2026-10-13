---
name: vat-bimonthly-invoices
description: >-
  Gather all invoices for an Israeli bi-monthly VAT period (01-02, 03-04, 05-06,
  …), tag each by expense subject (transportation, electricity, communication,
  office, other), and write one markdown summary file per period. Use when Ori
  asks for a 2-month invoice gather, period summary MD, tag invoices by subject,
  CPA period package, or bi-monthly invoice list.
---

# VAT bi-monthly invoices → tagged MD

Collect invoices for **one** bi-monthly period, tag by **subject**, produce **one markdown file** for that period.

Depends on: Gmail/Drive Workspace MCP · WhatsApp MCP (group חשבוניות) · skill `vat-invoice-collection` (search/download details) · `data/subjects/categories.json` (subject list SSOT).

## Triggers

| Ori says | You do |
|----------|--------|
| `gather invoices for Jan-Feb 2025` / `2025-01-02` | Full run for that period |
| `tag invoices` / `period summary MD` | Tag + write MD (collect if missing) |
| `list subjects` | Print subjects from `data/subjects/categories.json` |
| No period given | Infer from CPA window, else ask |
| `send to CPA` / `submit to Mira` | Package ready → draft to `mira@josephcpa.co.il` (income + expenses); Ori sends |

## Subjects (SSOT)

Read **`data/subjects/categories.json`** before tagging. Do not invent subject ids.

| id | Label | Typical |
|----|-------|---------|
| `transportation` | Transportation | Fuel, parking, insurance, leasing (`vehicle` alias OK in manifests) |
| `electricity` | Electricity | Power bills |
| `communication` | Communication | Mobile, internet |
| `office` | Office | Rent, supplies, CPA, coworking |
| `other` | Other | Invoice unclear — needs Ori |

**Outgoing Sumit** invoices are **not** expense subjects — list under **Outgoing** in the MD.

Never prioritize cloud/SaaS/DevOps tooling unless Ori asks.

## Period IDs

| Period ID | Months |
|-----------|--------|
| `{year}-01-02` | Jan–Feb |
| `{year}-03-04` | Mar–Apr |
| `{year}-05-06` | May–Jun |
| `{year}-07-08` | Jul–Aug |
| `{year}-09-10` | Sep–Oct |
| `{year}-11-12` | Nov–Dec |

Gmail range: see skill `vat-invoice-collection` or `data/config.json` → `vat.periods_per_year`.

## Workflow

```
- [ ] 1. Resolve period ID + date range; mkdir invoices-output/{period}/{income,expenses,donations}/
- [ ] 2. Collect (Sumit → income/; expenses → expenses/; donations → donations/) — follow vat-invoice-collection
- [ ] 2b. Link-fetch portal/no-attachment mails (Pango, Pazomat, Moovit–Pango, …) — see vat-invoice-collection/link-fetch.md
- [ ] 2c. WhatsApp Track C — group חשבוניות → save into `{period}/expenses/` (same as Gmail; `source: whatsapp`) — see vat-invoice-collection Step 2E
- [ ] 3. Tag every item with subject_id from categories.json (MD + manifest only — not folders)
- [ ] 4. Update data/invoices/{period}-manifest.json (include tags / subject_id / folder)
- [ ] 5. Write ONE markdown: invoices-output/{period}/_PERIOD-SUMMARY.md
- [ ] 6. Status report to Ori (counts by subject + needs review)
- [ ] 6b. Optional visual include/exclude — skill `invoice-include-review` (canvas beside chat)
- [ ] 7. When Ori asks to submit: draft email to Mira (`mira@josephcpa.co.il`) with income + expense PDFs — do not send without approval
```

### Disk layout

```
invoices-output/{period}/
  _PERIOD-SUMMARY.md
  income/       # flat PDFs — Sumit outgoing (client income)
  expenses/     # flat PDFs — VAT expense invoices
  donations/    # flat PDFs — donation receipts
```

Do **not** create subject or supplier subfolders. Subject separation is only in the MD.

### CPA recipient

**Mira** · `mira@josephcpa.co.il` (Joseph CPA) — files Ori's VAT with the government. Package = Track A income + Track B expenses for the period. SSOT: `data/config.json` → `vat.cpa_submission.contact`.

### Tagging rules

1. Prefer supplier `tags` from `known.json` when confirmed.
2. Else infer from subject line / sender / search query that found it.
3. If unsure → `other` + `needs_review` — never guess.
4. One primary `subject_id` per invoice (not multi-tag).

### Manifest fields (required additions)

Each expense item must include:

```json
"folder": "expenses",
"subject_id": "transportation",
"tags": ["transportation"],
"status": "downloaded|skipped|needs_review"
```

Income (Sumit):

```json
"direction": "outgoing",
"folder": "income",
"source": "sumit",
"subject_id": "outgoing-sumit"
```

### Markdown output (exactly one file per period)

**Path:** `invoices-output/{period}/_PERIOD-SUMMARY.md`

Use the template in [period-summary-template.md](period-summary-template.md). Sections:

1. Header — period, CPA window, collected_at  
2. Counts table by subject  
3. **Income (Sumit)** — expect 2 months — links under `income/`  
4. One section per expense subject (only if items exist) — links under `expenses/`  
5. **Donations** — links under `donations/`  
6. **Needs review** (`other` + `needs_review`)  
7. **Gaps** — missing months, failed downloads  

Link PDFs as `income/….pdf`, `expenses/….pdf`, or `donations/….pdf`.

## Preconditions

1. Workspace MCP `gmail` connected (skill `google-workspace-mcp-setup` if not)
2. `data/suppliers/known.json` + `review-queue.json` loaded
3. `data/subjects/categories.json` loaded

## Do / don't

| Do | Don't |
|----|-------|
| One MD per bi-monthly period | One MD for the whole year |
| Tag from `categories.json` only | Invent new subject ids without Ori |
| Put uncertain items under Needs review | Auto-promote suppliers |
| Link-fetch signed PDF URLs from mail before asking Ori to portal-login | Assume “link only” = impossible |
| Send/delete mail or change Drive without approval | — |

## Related

| Path | Role |
|------|------|
| [period-summary-template.md](period-summary-template.md) | MD skeleton |
| [subjects.md](subjects.md) | Subject list + search hints |
| `data/subjects/categories.json` | Machine-readable SSOT |
| skill `vat-invoice-collection` | Gmail/Drive/Sumit/WhatsApp collection steps |
| `vat-invoice-collection/link-fetch.md` | Portal / signed-link PDF download |
| skill `invoice-include-review` | Visual include/exclude canvas + Apply |
| `data/invoices/{period}-manifest.json` | Audit trail |
