# Period summary template

Write to: `invoices-output/{period}/_PERIOD-SUMMARY.md`

**Disk layout** (flat PDFs only — no subject folders):

```
invoices-output/{period}/
  _PERIOD-SUMMARY.md
  income/      # Sumit outgoing client invoices
  expenses/    # VAT expense PDFs (flat)
  donations/   # Donation receipts (flat)
```

Subjects/tags live **only** in this MD (and the manifest). Omit empty subject sections.

```markdown
# VAT invoices — {period_label} (`{period}`)

| | |
|--|--|
| Period | {period} ({period_label}) |
| CPA window | {cpa_window_start} → {cpa_window_end} |
| CPA | Mira · mira@josephcpa.co.il |
| Collected | {collected_at_iso} |
| Currency | ILS |
| Layout | `income/` · `expenses/` · `donations/` (flat) |

## Counts

| Subject | Downloaded | Needs review | Skipped |
|---------|------------|--------------|---------|
| Income (Sumit) | N | N | N |
| Transportation | N | N | N |
| Electricity | N | N | N |
| Communication | N | N | N |
| Office | N | N | N |
| Other | N | N | N |
| **Total** | **N** | **N** | **N** |

## Income (Sumit)

Outgoing client invoices → `income/` (expect **2** — one per month).

| Date | Month | File | Status | Notes |
|------|-------|------|--------|-------|
| YYYY-MM-DD | YYYY-MM | [pdf](income/….pdf) | downloaded | |

## Transportation

| Date | From | Subject | File | Status |
|------|------|---------|------|--------|
| | | | [pdf](expenses/….pdf) | |

## Electricity

| Date | From | Subject | File | Status |
|------|------|---------|------|--------|
| | | | | |

## Communication

| Date | From | Subject | File | Status |
|------|------|---------|------|--------|
| | | | | |

## Office

| Date | From | Subject | File | Status |
|------|------|---------|------|--------|
| | | | | |

## Donations

Donation receipts → `donations/` (not expense claims unless Ori says otherwise).

| Date | From | Subject | File | Status |
|------|------|---------|------|--------|
| | | | [pdf](donations/….pdf) | |

## Needs review

Items tagged `other` or `needs_review` — Ori decides subject or ignore.

| Date | From | Subject | Suggested subject | Notes |
|------|------|---------|-------------------|-------|
| | | | | |

## Gaps / next steps

- [ ] Draft package to Mira (`mira@josephcpa.co.il`) — income + expenses (Ori sends)
- [ ] …
```
