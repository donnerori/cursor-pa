---
name: vat-invoice-collection
description: >-
  Collect VAT refund invoices from Gmail (and Drive fallback) by searching known
  suppliers, discovering unknown senders, downloading attachments, fetching
  signed PDF links from portal-style mails (Pango, Moovit-Pango, Pazomat, etc.),
  plus WhatsApp group חשבוניות (family-uploaded PDFs/photos), and maintaining
  supplier lists. Uses Google Workspace MCP + WhatsApp MCP Extended.
  Use when Ori asks to gather invoices, VAT refund, expense receipts, bimonthly
  invoice collection, CPA submission prep, supplier invoice hunting, portal
  / link-only invoice download, or WhatsApp invoice group fetch.
---

# VAT Invoice Collection

End-to-end workflow for gathering invoices from personal Google Workspace (Gmail primary, Drive fallback) and WhatsApp group **חשבוניות** for Israeli VAT (מע"מ) refund filing.

## Israeli VAT periods

VAT is **bi-monthly** (not quarterly):

| Period ID | Months | Gmail range (inclusive start, exclusive end) |
|-----------|--------|-----------------------------------------------|
| `{year}-01-02` | Jan–Feb | `after:{year}/01/01 before:{year}/03/01` |
| `{year}-03-04` | Mar–Apr | `after:{year}/03/01 before:{year}/05/01` |
| `{year}-05-06` | May–Jun | `after:{year}/05/01 before:{year}/07/01` |
| `{year}-07-08` | Jul–Aug | `after:{year}/07/01 before:{year}/09/01` |
| `{year}-09-10` | Sep–Oct | `after:{year}/09/01 before:{year}/11/01` |
| `{year}-11-12` | Nov–Dec | `after:{year}/11/01 before:{year+1}/01/01` |

**CPA submission window:** 2 weeks starting the 1st of the month after the period (e.g. Jan–Feb → Mar 1–14).

**CPA contact:** Mira · `mira@josephcpa.co.il` (Joseph CPA). Each period package must include:
- **Income** — outgoing Sumit client invoices (Track A)
- **Expenses** — tagged incoming receipts (Track B)

She reports both to the government. When Ori asks to send/submit to the CPA, draft to Mira (do not send without approval). Contact SSOT: `data/config.json` → `vat.cpa_submission.contact` · people registry `mira-joseph-cpa`.

If today falls inside a submission window, default `current_period` to the period that just ended unless Ori specifies otherwise.

## Before you start

1. Read `data/config.json` — set `current_period` and `search_after_date` if not set
2. Read `data/suppliers/known.json` and `data/suppliers/review-queue.json`
3. Verify Workspace MCP: confirm `gmail` server connected (Cursor Tools & MCP). If auth fails, use skill `google-workspace-mcp-setup`
4. Verify WhatsApp: `curl -s http://127.0.0.1:8180/api/health` → `connected: true`, `needs_pairing: false`; MCP `whatsapp` tools or bridge REST
5. Confirm output dirs: `invoices-output/{period}/{income,expenses,donations}/` (flat PDFs; WhatsApp Track C → `expenses/` too)

## Collection workflow

VAT prep has **two tracks** per bi-monthly period:

| Track | Source | What |
|-------|--------|------|
| **A — Outgoing** | [Sumit](https://app.sumit.co.il/?companyid=2156890641&link=logo) | Client invoices Ori issues (monthly → 2 per period) |
| **B — Expenses** | Gmail (+ Drive fallback) | Incoming receipts: vehicle, electricity, communication, office |
| **C — WhatsApp** | Group **חשבוניות** | Family-uploaded invoice PDFs / photos |

Copy and track:

```
- [ ] 1. Resolve period & date range
- [ ] 2A. Collect outgoing invoices (Sumit → Gmail + manual export)
- [ ] 2B. Search known expense suppliers via Gmail (fast path)
- [ ] 2C. Drive fallback — search for invoice PDFs not found in mail
- [ ] 2D. Link-fetch — portal/no-attachment mails → signed PDF URLs
- [ ] 2E. WhatsApp Track C — group חשבוניות media
- [ ] 3. Broad discovery search (unknown expense suppliers)
- [ ] 4. Download attachments & save manifest
- [ ] 5. Update supplier lists
- [ ] 6. Report summary to Ori
```

### Step 2A — Outgoing invoices (Sumit)

Read `data/invoicing/sumit.json`.

1. Search Gmail for Sumit-sent invoice copies using `gmail.search_queries` + period date range
2. Download PDFs → `invoices-output/{period}/income/` (flat; name `{YYYY-MM}-…pdf`)
3. **Expect 2 monthly invoices** per bi-monthly period (e.g. Jan + Feb for `2025-01-02`)
4. If Gmail is missing any month, flag in report and remind Ori to export from Sumit portal
5. Log in manifest with `"direction": "outgoing"`, `"source": "sumit"`

Sumit is the SSOT for outgoing invoices — Gmail copies are a convenience, not guaranteed.

### Step 1 — Period & date range

Period ID format: `YYYY-MMstart-MMend` (e.g. `2025-01-02` = Jan–Feb 2025 — **not** a calendar date).

Derive Gmail `after:` / `before:` from the table above. Full details in `data/config.json` → `vat.periods_per_year`.

Ask Ori only if `current_period` is null and not inferable from the request or submission window.

### Step 2B — Known expense suppliers (fast path)

For each entry in `known.json`:

1. Run each `search_queries` entry combined with the date range
2. Use Gmail MCP `gmail.search_threads` (or equivalent) with query `q`, paginate if needed
3. For each thread: `gmail.get_thread` to inspect subject, from, date, attachments
4. Skip if already in manifest for this period (match by `messageId` or thread id)
5. Download PDF/image attachments flat — expenses → `expenses/`, donations → `donations/` (no subject/supplier subfolders)
6. Record in manifest (see format below)

### Step 2C — Drive fallback

If a known supplier sends invoices to Drive instead of email:

1. Use `drive.search_files` with supplier name + period keywords
2. Use `drive.read_file_content` to retrieve PDFs
3. Log in manifest with `"source": "drive"`

### Step 2D — Link-fetch (portal / no-attachment mails)

Many suppliers (Pango, Moovit–Pango, Pazomat, כביש 6, …) send a **view link** instead of a PDF attachment. **Do not stop at “needs portal login.”**

1. Read full HTML (`includeBodyHtml`) and extract the invoice CTA `href`
2. Follow redirects to a signed `.pdf` URL; download with `curl -L` (full network if sandboxed 403)
3. Verify `file` → PDF; save under `expenses/`; manifest `"source": "mail-link"`
4. Only if the link is expired / SMS OTP / login wall → flag for Ori

**Gmail OAuth does not federate into vendor sites.** Link-fetch uses the URL in the mail, not Google SSO. Full procedure + vendor table: [link-fetch.md](link-fetch.md).

Also search **without** `has:attachment` for link-only notices (see link-fetch.md).

### Step 2E — WhatsApp Track C (group חשבוניות)

Family members upload invoice PDFs/photos to WhatsApp group **חשבוניות**. Always run this track when collecting VAT/expense invoices.

**Preconditions:** WhatsApp bridge healthy (`needs_pairing: false` on `127.0.0.1:8180`); MCP server `whatsapp` connected (or bridge REST with `API_KEY` from `vendor/whatsapp-mcp-extended/.env` — never print the key). Do **not** send WhatsApp messages.

1. Find group: `list_chats` with `query: חשבוניות` (or SQLite/`/api/chats` + name match). Note `jid` (ends with `@g.us`).
2. List media: `list_messages` with `chat_jid`, high `limit`; keep items with `media_type` in `document` / `image` (and PDFs by `filename`).
3. Skip if already in manifest (`messageId` + `chat_jid`).
4. Download: `download_media(message_id, chat_jid)` → save into `invoices-output/{period}/expenses/` when invoice date falls in the period (same flat expenses path as Gmail Track B). Do **not** use a separate `whatsapp-חשבוניות/` output tree.
5. Name: `{YYYY-MM-DD}-{supplier-slug}-{invoice-or-short}.pdf` (images: keep `.jpg`/`.png`; scanned PDFs OK).
6. Subject-tag from content / OCR / filename; unknown → `other` + `needs_review` (tags in MD/manifest only).
7. Manifest: period file `data/invoices/{period}-manifest.json` — `"source": "whatsapp"`, `"direction": "incoming"`, `"folder": "expenses"`, include `chat_jid`, `messageId`, `whatsapp_group: "חשבוניות"`.
8. Unknown suppliers → `review-queue.json` (same rules as Gmail discovery).

**History gap:** Linked-device sync may only have recent messages. If the group looks thin vs Ori’s expectation: request older history via bridge (`POST /api/history/request` with oldest known msg) and re-list; still missing → flag for Ori (forward/re-upload or open group on phone while bridge is up).

Ops: `$MY_PA_HOME/docs/whatsapp-mcp-howto.md` · `$MY_PA_HOME/mcps/whatsapp/MCP.md`

### Step 3 — Discovery (unknown suppliers)

Ori's freelance VAT expenses: **transportation, electricity, communication, office** (see `data/subjects/categories.json`). Do not prioritize cloud/SaaS/domain invoices — work runs on a client platform.

Run category-targeted searches for the period (combine with `after:`/`before:`):

```
# Broad (attachments)
(has:attachment) (חשבונית OR "חשבונית מס" OR invoice OR receipt)
# Link-only notices (no attachment required)
(סיכום חודש OR "לצפייה בחשבונית" OR "קישור לצפייה" OR "החשבונית החודשית")
# Vehicle
(דלק OR חניה OR ביטוח OR leasing OR fuel OR parking) (חשבונית OR invoice)
# Electricity
(חשמל OR "חברת החשמל" OR IEC OR electricity) has:attachment
# Communication
(סלולר OR אינטרנט OR cellcom OR partner OR pelephone OR hot OR bezeq) has:attachment
# Office
(שכירות OR משרד OR accountant OR רואה OR coworking) has:attachment
```

Also try:

```
from:(billing OR invoices OR noreply OR receipts OR finance OR service) has:attachment
after:YYYY/MM/DD before:YYYY/MM/DD
```

For each candidate not matching a known supplier:

| Signal | Action |
|--------|--------|
| Clear invoice PDF + recurring sender | Add to `review-queue.json` with `suggested_action: promote` |
| One-off purchase | Add with `suggested_action: confirm` |
| Newsletter / not an invoice | Skip; note in manifest as `skipped` |
| Uncertain | Add to review-queue; do **not** download until Ori confirms |

### Step 4 — Download & manifest

**File naming:** `{date}-{supplier-id}-{short-subject}.pdf` (sanitize, max 80 chars)

**Manifest** — write `data/invoices/{period}-manifest.json`:

```json
{
  "period": "2025-01-02",
  "period_label": "Jan-Feb 2025",
  "cpa_window": "2025-03-01 to 2025-03-14",
  "collected_at": "2025-07-27T12:00:00Z",
  "items": [
    {
      "messageId": "abc123",
      "threadId": "abc123",
      "date": "2025-02-15",
      "from": "billing@supplier.com",
      "subject": "Invoice #12345",
      "supplier_id": "supplier-slug",
      "direction": "incoming|outgoing",
      "source": "known|discovered|sumit|mail-link|drive|whatsapp",
      "folder": "expenses",
      "files": ["invoices-output/2025-01-02/expenses/2025-02-15-supplier-slug-invoice-12345.pdf"],
      "status": "downloaded|skipped|needs_review",
      "notes": ""
    }
  ],
  "summary": {
    "downloaded": 0,
    "skipped": 0,
    "needs_review": 0,
    "mail_link": 0
  }
}
```

Merge with existing manifest if re-running (idempotent on `messageId`).

### Step 5 — Update supplier lists

**Promote to known** (only when Ori confirms, or high-confidence recurring match):

```json
{
  "id": "slug-from-domain",
  "name": "Human Name",
  "domains": ["example.com"],
  "from_addresses": ["billing@example.com"],
  "search_queries": ["from:example.com (invoice OR receipt)"],
  "tags": [],
  "confidence": "confirmed",
  "notes": "Promoted from review-queue 2025-07-27"
}
```

**Review queue entry:**

```json
{
  "id": "candidate-slug",
  "from": "sender@domain.com",
  "domain": "domain.com",
  "sample_subjects": ["Invoice #123"],
  "first_seen": "2025-02-15",
  "occurrence_count": 1,
  "suggested_action": "confirm|promote|ignore",
  "notes": ""
}
```

### Step 6 — Processed tracking (optional)

Workspace MCP has no Gmail label tools. Track processed threads in the manifest (`status: downloaded|skipped|needs_review`). Optionally ask Ori to star/archive mail manually in Gmail UI.

## Report template

```markdown
## VAT invoice collection — {period}

| Track | Downloaded | Missing | Needs review |
|-------|------------|---------|--------------|
| Outgoing (Sumit) | N | N months | N |
| Expenses (Gmail/Drive) | N | — | N |
| WhatsApp (חשבוניות) | N | history gap? | N |

### New suppliers for review
- [ ] sender@domain.com — 2 invoices found

### Gaps / next steps
- ...
- [ ] Draft to Mira (`mira@josephcpa.co.il`) with income + expenses for period (Ori sends)
```

## Google Workspace MCP tools

Use `GetMcpTools` on each server for the live tool list. Common tools:

| Server | Tool | Use |
|--------|------|-----|
| Gmail | `gmail.search_threads` | Search with Gmail `q` syntax + date range |
| Gmail | `gmail.get_thread` | Full thread, headers, attachment metadata |
| Gmail | `gmail.create_draft` | Draft reply (no send without approval) |
| Drive | `drive.search_files` | Find invoice PDFs by name/keyword |
| Drive | `drive.read_file_content` | Download file content |
| Calendar | `calendar.list_events` | CPA window deadline checks |
| WhatsApp | `list_chats` / `list_messages` / `download_media` | Track C — group חשבוניות |

For attachment download: retrieve via thread/file content tools; save binary to `invoices-output/`.

## Additional resources

- Period MD + subject tagging: skill `vat-bimonthly-invoices`
- Visual include/exclude triage (canvas): skill `invoice-include-review`
- Subjects SSOT: `data/subjects/categories.json`
- Supplier schema details: [suppliers-reference.md](suppliers-reference.md)
- Portal / signed-link download: [link-fetch.md](link-fetch.md)
- Workspace MCP setup/auth: skill `google-workspace-mcp-setup`
- MCP config: `$MY_PA_HOME/mcps/google-workspace/MCP.md`
- WhatsApp ops: `$MY_PA_HOME/docs/whatsapp-mcp-howto.md` · `$MY_PA_HOME/mcps/whatsapp/MCP.md`
