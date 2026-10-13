---
name: invoice-include-review
description: >-
  Visual triage of VAT invoice PDFs via a Cursor canvas beside chat: first-page
  previews, Include checkbox, optional separate Add-to-known (off by default),
  Apply copies into invoices-output/{period}/expenses/, promotes known.json or
  review-queue. Use when Ori asks to review/include/exclude invoices visually,
  triage period PDFs, refresh the invoice include-review canvas, apply include
  selection, or browse invoice previews before CPA packaging.
---

# Invoice include-review canvas

Interactive visual triage for period invoice PDFs. Prefer this over markdown
tables when Ori needs to see pages and decide include/exclude.

Depends on: canvas skill (`~/.cursor/skills-cursor/canvas/SKILL.md`) · data in
`$MY_PA_HOME` (default `/Users/ori/my-pa`) · suppliers in
`data/suppliers/known.json` + `review-queue.json`.

Collection/tagging stay in `vat-invoice-collection` / `vat-bimonthly-invoices`.
This skill is the **visual triage + apply** step after PDFs exist on disk.

## Triggers

| Ori says | You do |
|----------|--------|
| `review invoices` / `include-exclude` / `triage PDFs` | Generate or refresh canvas; link it |
| `refresh include canvas` / `update previews` | Rebuild catalog + previews; rewrite canvas |
| Apply chat from canvas (`Apply my invoice include…`) | Execute copy + known/review-queue rules below |
| After a collect run, Ori wants visual pass | Offer/open this canvas (do not skip if asked) |

## Canonical canvas path

```
~/.cursor/projects/<workspace>/canvases/invoice-include-review.canvas.tsx
```

For my-pa workspace:

[`invoice-include-review.canvas.tsx`](/Users/ori/.cursor/projects/Users-ori-my-pa/canvases/invoice-include-review.canvas.tsx)

- **Filename is fixed:** `invoice-include-review.canvas.tsx` (one canvas, refresh in place).
- Always link the absolute path when mentioning it (canvas skill rule).
- If another agent is mid-edit on that file, **read the latest** before documenting or rewriting; do not fight concurrent preview-quality edits — merge catalog/UX changes carefully.

## Critical separation

| Control | Meaning | Default |
|---------|---------|---------|
| **Include** | On Apply: COPY PDF into `invoices-output/{period}/expenses/` if not already there | Per-invoice `defaultInclude` (usually true for expenses already in place) |
| **Add to known** | On Apply: promote supplier to `known.json` **only if** Ori checked it **and** `knownEligible` | **Always off** — never infer from Include |

- Include ≠ known. Never auto-check Add-to-known.
- Ambiguous / donation / unclear (`knownAmbiguous`) → `review-queue.json` even if Add-to-known was checked — **never** write `known.json` for those.
- Exclude = selection only. **Do not delete** PDFs.

## Workflow

```
- [ ] 1. Resolve periods / folders to show (default: recent periods under invoices-output/)
- [ ] 2. Build invoice catalog from disk + known.json
- [ ] 3. Generate readable first-page JPEG previews (see preview-generation.md)
- [ ] 4. Write/refresh invoice-include-review.canvas.tsx (embed catalog + data-URL previews)
- [ ] 5. Link canvas; Ori toggles Include / optional Add-to-known
- [ ] 6. Ori hits Apply → newComposerChat with structured prompt → PA executes
- [ ] 7. Status: copied paths, known writes, review-queue, needs decision
```

### Step 1–2 — Catalog

Scan `$MY_PA_HOME/invoices-output/{period}/{expenses,donations,income}/` (flat PDFs).

Each catalog row should include at least:

| Field | Notes |
|-------|-------|
| `id` | Stable: `{period}/{folder}/{filename}` |
| `period`, `periodLabel`, `folder`, `date`, `supplier`, `supplierId` |
| `path`, `relPath`, `filename` | Absolute + workspace-relative |
| `inExpenses` | Already under that period's `expenses/` |
| `inKnown` | Supplier already in `known.json` |
| `knownEligible` | Clear expense supplier Ori may optionally promote |
| `knownAmbiguous` | Donation / unclear / multi-match — review-queue only |
| `defaultInclude` | Seed for Include checkbox |
| `preview` | `data:image/jpeg;base64,…` or `null` |

Read `data/suppliers/known.json` before setting `inKnown` / eligibility. Do not invent supplier schema — match existing entries (`id`, `name`, `domains`, `from_addresses`, `search_queries`, `tags`, `confidence`, `notes`).

### Step 3 — Previews

Embed **readable** first-page JPEG data URLs (not tiny thumbs). Pattern:

- macOS: `qlmanage -t -s 1600` → JPEG ~900px max edge, quality ~68
- Cache under `$MY_PA_HOME/invoices-output/_previews/` (runtime only; **do not** commit PDFs or large base64 into the plugin)
- Detail pane: full-width `img`, `objectFit: contain`, scrollable (~780px max height), click → `openFile`
- Live canvas ~4.5MB / ~57 embeds is OK (canonical file above)

Details: [preview-generation.md](preview-generation.md). If preview quality is being improved elsewhere, document current best practice from the **latest** canvas — do not regress resolution.

### Step 4 — Canvas authoring

Follow the global canvas skill. Extra requirements for this UI:

1. Single file at the canonical path; import **only** from `cursor/canvas`.
2. Embed `INVOICES` inline (no `fetch`). Large file OK; keep previews out of the plugin repo.
3. Persist with `useCanvasState`:
   - `included` — `Record<id, boolean>`
   - `addKnown` — `Record<id, boolean>` (defaults all `false`)
   - `period`, `folder`, `view`, `selectedId`
4. Apply button → `useCanvasAction` → `newComposerChat` with a prompt that separates:
   - (a) COPY into `expenses/` from Include
   - (b) Explicit add-to-known → `known.json`
   - (c) Ambiguous known-checked → `review-queue.json`
   - (d) Excluded (no delete)
5. Optional: `openFile` for full PDF.

When refreshing: preserve UX (Include / Add-to-known / filters / Apply). Replace catalog + preview embeds; read existing file first if concurrent edits likely.

### Step 6 — Apply (PA side)

When Ori (or the canvas) asks to apply:

1. **COPY** (do not delete source) each included PDF that is not already in `invoices-output/{period}/expenses/` into that folder.
2. Promote to `known.json` **only** suppliers listed as explicit add-to-known and eligible.
3. Ambiguous add-to-known → `review-queue.json` + flag Ori.
4. Do not delete excluded PDFs; do not send email/WhatsApp; do not commit invoice PDFs.
5. Report: copied, known writes, review-queue, decisions needed.

Moving (vs copy) only if Ori explicitly asks to move.

## Do / don't

| Do | Don't |
|----|-------|
| Use canvas for visual include/exclude | Dump long PDF lists as markdown tables when Ori wants triage |
| Keep Include and Add-to-known separate | Auto-promote from Include |
| COPY into `expenses/` on Apply | Delete excluded PDFs |
| Ambiguous → review-queue | Guess known.json entries |
| Link absolute canvas path | Commit OAuth secrets or invoice PDF binaries to the plugin |

## Related

| Path | Role |
|------|------|
| [preview-generation.md](preview-generation.md) | qlmanage / JPEG / embed pattern |
| skill `vat-invoice-collection` | Download invoices first |
| skill `vat-bimonthly-invoices` | Subject tags + period MD |
| `data/suppliers/known.json` | Confirmed suppliers |
| `data/suppliers/review-queue.json` | Ambiguous candidates |
| `~/.cursor/skills-cursor/canvas/SKILL.md` | Canvas file rules |
