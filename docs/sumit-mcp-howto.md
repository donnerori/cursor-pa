# Sumit MCP — research & integration notes (my-pa)

**Decision (2026-07-27):** Use **[Digitizers/sumit-mcp](https://github.com/Digitizers/sumit-mcp)** — do not build a custom MCP. Sumit publishes a REST API only; Digitizer (Israeli studio, unaffiliated with Sumit) ships a community stdio MCP for the same product.

**Related:** tasks in [`PLAN.md`](../PLAN.md) Phase 2 · ops [`mcps/sumit/MCP.md`](../mcps/sumit/MCP.md) · config [`data/invoicing/sumit.json`](../data/invoicing/sumit.json)

---

## 1. Which "Sumit" this is

| Fingerprint | Value |
|-------------|--------|
| Product | **SUMIT** (סאמיט), formerly **OfficeGuy** (אופיס-גיא) |
| Country | Israel — billing, invoicing, VAT documents |
| App | https://app.sumit.co.il |
| Ori's company | `2156890641` — [portal link](https://app.sumit.co.il/?companyid=2156890641&link=logo) |
| API base | `https://api.sumit.co.il` |
| Official docs | https://app.sumit.co.il/developers/api/ |
| OpenAPI | https://app.sumit.co.il/swagger/v1/swagger.json |
| Swagger UI | https://app.sumit.co.il/help/developers/swagger/index.html |
| Help (API) | https://help.sumit.co.il/he/articles/10501363 |
| Document type enums | https://help.sumit.co.il/he/articles/15286348 |

### What `2156890641` is

| | |
|--|--|
| Meaning | Sumit internal **CompanyID** (Ori’s organization in סאמיט) — used for **outgoing** client invoices |
| Not | A public company registry name; not verifiable by the agent without portal login or API credentials |
| Portal URL | https://app.sumit.co.il/?companyid=2156890641&link=logo — login only; does **not** expose the business name publicly |

**Confirm (Ori):** Done 2026-07-27 — portal **API Keys** page shows Company ID `2156890641`. Need a **private** key (`APIKey`), not the public one. Keys unused for 120 days are auto-deleted.

**Not this product:** other apps/brands named "Sumit" (unrelated SaaS, personal projects, etc.). Reject any integration that does not use `*.sumit.co.il` / OfficeGuy / Israeli accounting enums (חשבונית מס, etc.).

---

## 2. What is / isn't documented elsewhere

| Source | Covers |
|--------|--------|
| Sumit portal + OpenAPI | Full REST surface (list, getpdf, create, …) |
| `PLAN.md` Phase 2 | Goal, task checklist, proposed tool names — **not** a build guide |
| `data/invoicing/sumit.json` | Portal URL, Gmail fallback queries, manual export path |
| `vat-invoice-collection` skill | Gmail-first outgoing track today; MCP preferred later |
| **This file** | Identity check, verified community tools, API facts, install notes for Digitizers MCP |

Open questions from the original plan are **resolved** from the official OpenAPI (see §4).

---

## 3. Community tooling — verified same product

All of the below hit **`https://api.sumit.co.il`** and refer to Israeli SUMIT / OfficeGuy. Safe as references; none are Sumit-official.

| Project | What it is | Same Sumit? | Evidence | Use for my-pa? |
|---------|------------|-------------|----------|----------------|
| [Digitizers/sumit-mcp](https://github.com/Digitizers/sumit-mcp) | **Community MCP server** (stdio) — list invoices, issue docs, charge with safety gates | Yes | README: SUMIT formerly OfficeGuy; links `sumit.co.il`; built on `sumit-api` | **Chosen** for my-pa |
| [Digitizers/sumit-api](https://github.com/Digitizers/sumit-api) | TS helpers (payload build / response normalize). No transport client | Yes | Posts to `api.sumit.co.il`; Hebrew doc types; OfficeGuy | Dependency of their MCP |
| [achiya-automation/n8n-nodes-sumit](https://github.com/achiya-automation/n8n-nodes-sumit) | n8n node: documents list / getPdf / getDetails | Yes | Links `www.sumit.co.il`, base `api.sumit.co.il`, Hebrew VAT ops | Endpoint-shape reference only |
| [elikadosh/sumit-officeguy-api-skill](https://github.com/elikadosh/sumit-officeguy-api-skill) | Claude agent skill (not MCP) for SUMIT/OfficeGuy API | Yes | Explicitly Israeli SUMIT/OfficeGuy; `api.sumit.co.il` | Footguns reference |

**Who is Digitizer?** Israeli WordPress/automation studio ([digitizer.studio](https://www.digitizer.studio), GitHub [Digitizers](https://github.com/Digitizers)) — third-party SUMIT integrators, not Sumit staff.

---

## 4. API facts needed for VAT outgoing invoices

Auth on **every** request body (server-side secret — never browser):

```json
{
  "Credentials": {
    "CompanyID": 2156890641,
    "APIKey": "<from portal Developers / API>"
  }
}
```

All methods observed: `POST` + JSON. Success envelope typically:

```json
{
  "Status": "Success (0)",
  "UserErrorMessage": "...",
  "TechnicalErrorDetails": "...",
  "Data": { }
}
```

### Endpoints (confirmed in OpenAPI)

| Method path | Purpose | Notes |
|-------------|---------|--------|
| `POST /accounting/documents/list/` | List documents | Request: `DocumentTypes[]`, `DateFrom`, `DateTo`, `IncludeDrafts`, `Paging`. Response: `Data.Documents` |
| `POST /accounting/documents/getdetails/` | One document metadata | By `DocumentID`, or `DocumentType` + `DocumentNumber` |
| `POST /accounting/documents/getpdf/` | Download PDF | **Raw binary** — do **not** `response.json()`. Body includes `Original` (required in schema) |
| `POST /accounting/general/getvatrate/` | VAT rate for a date | Handy for `check_auth` without touching documents |

List request field names in OpenAPI are **`DateFrom` / `DateTo`** (not `Date_From`). Prefer the OpenAPI names; community n8n code sometimes uses underscored variants — verify against live Schema in the portal if a call fails.

### Document types (official enum — subset)

| Code | English | Hebrew |
|------|---------|--------|
| 0 | Invoice | חשבונית מס |
| 1 | InvoiceAndReceipt | חשבונית מס קבלה |
| 2 | Receipt | קבלה |
| 3 | ProformaInvoice | חשבון עסקה |

For Ori's monthly **client invoices**, start with types **`[0, 1]`**. Full table: [help article](https://help.sumit.co.il/he/articles/15286348).

### Example: list Jul–Aug 2025

```json
{
  "Credentials": { "CompanyID": 2156890641, "APIKey": "..." },
  "DocumentTypes": [0, 1],
  "DateFrom": "2025-07-01T00:00:00",
  "DateTo": "2025-08-31T23:59:59",
  "IncludeDrafts": false
}
```

### Example: get PDF

```json
{
  "Credentials": { "CompanyID": 2156890641, "APIKey": "..." },
  "DocumentID": 123456,
  "DocumentType": 0,
  "DocumentNumber": 0,
  "Original": true
}
```

---

## 5. Integration steps (Digitizers/sumit-mcp)

**Goal:** Outgoing invoices for a VAT period → `invoices-output/{period}/sumit/outgoing/`. Keep charge tools off (`SUMIT_ALLOW_CHARGE=0`).

1. **Ori:** Sumit portal → [Developers / API](https://app.sumit.co.il/developers/api/) → API key; confirm Company ID `2156890641`.
2. Clone + build upstream (no public npm package yet):

```bash
git clone https://github.com/Digitizers/sumit-mcp.git
cd sumit-mcp && pnpm install && pnpm build
```

3. Wire Cursor `.cursor/mcp.json` to their `dist/index.js` with env:

```json
"sumit": {
  "command": "node",
  "args": ["/absolute/path/to/sumit-mcp/dist/index.js"],
  "env": {
    "SUMIT_DEFAULT_ACCOUNT": "main",
    "SUMIT_MAIN_COMPANY_ID": "2156890641",
    "SUMIT_MAIN_API_KEY": "your-api-key",
    "SUMIT_ALLOW_CHARGE": "0"
  }
}
```

4. Reload Window → verify with `sumit_list_documents`.
5. Phase 3: update `vat-invoice-collection` Step 2A to prefer this MCP over Gmail for outgoing.
6. Do **not** maintain a parallel custom server under `mcps/sumit/src` — ops notes only in `mcps/sumit/MCP.md`.

Period ID reminder: `2025-07-08` = Jul–Aug 2025 (not a calendar date). Map to `DateFrom`/`DateTo` when calling list tools.

---

## 6. Security

- `APIKey` is server-only; never log full request bodies
- Do not commit credentials or invoice PDFs (`invoices-output/` is gitignored)
- Keep `SUMIT_ALLOW_CHARGE=0` unless Ori explicitly enables charging
- Digitizers MCP is third-party — review their SECURITY.md before enabling write/charge tools

---

## 7. Current workspace state (2026-07-27)

| Item | State |
|------|--------|
| Chosen MCP | [Digitizers/sumit-mcp](https://github.com/Digitizers/sumit-mcp) |
| Official Sumit MCP | Does not exist |
| Local clone | `vendor/sumit-mcp/` (gitignored) |
| Wired into Cursor | `.cursor/mcp.json` → `dist/bundle.mjs` (Reload Window to load) |
| API key | In `.env` as `SUMIT_MAIN_API_KEY` |

---

## Changelog

| Date | Change |
|------|--------|
| 2026-07-27 | Documented meaning of CompanyID `2156890641` + how Ori confirms it |
| 2026-07-27 | Decision: adopt Digitizers/sumit-mcp; drop custom server plan |
| 2026-07-27 | Initial howto: identity, verified community tools, OpenAPI list/getpdf |
