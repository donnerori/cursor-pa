---
id: sumit
displayName: Sumit MCP (Digitizers)
description: Community MCP for Israeli SUMIT (OfficeGuy) — outgoing invoices for VAT
scope: personal
install: stdio (vendor/sumit-mcp)
verify:
  - sumit_list_documents
---

# Sumit MCP — Digitizers/sumit-mcp

**Chosen integration:** [Digitizers/sumit-mcp](https://github.com/Digitizers/sumit-mcp) (community). Not Sumit-official. Company ID `2156890641` (confirmed).

Local clone (gitignored): `vendor/sumit-mcp/` — uses committed upstream `dist/bundle.mjs`.

## Prerequisites

- Node ≥ 20
- `.env` with private `SUMIT_MAIN_API_KEY` (portal → מפתחות API)
- Clone present at `vendor/sumit-mcp`

## Install / refresh upstream

```bash
mkdir -p vendor
git clone --depth 1 https://github.com/Digitizers/sumit-mcp.git vendor/sumit-mcp
# or: cd vendor/sumit-mcp && git pull
```

Prebuilt `dist/bundle.mjs` ships in the repo. Rebuild only if needed (`pnpm install && pnpm build`).

## Cursor config

Project `.cursor/mcp.json` launches via `mcps/sumit/run.sh` (loads repo `.env`, then `vendor/sumit-mcp/dist/bundle.mjs`):

```json
"sumit": {
  "command": "/Users/ori/my-pa/mcps/sumit/run.sh",
  "args": []
}
```

Keep `SUMIT_ALLOW_CHARGE=0` in `.env`.

## Verify

1. **Reload Window** (or restart MCP) so Cursor picks up `sumit`
2. Call `sumit_list_documents`
3. Download one PDF for a known invoice

## Docs

- Tasks: [`PLAN.md`](../../PLAN.md) Phase 2
- Research: [`docs/sumit-mcp-howto.md`](../../docs/sumit-mcp-howto.md)
- Upstream: [installation.md](https://github.com/Digitizers/sumit-mcp/blob/main/.claude/skills/sumit-mcp/references/installation.md)
