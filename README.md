# Ori Personal PA (Cursor plugin)

Local plugin: `~/.cursor/plugins/local/ori-personal-pa`

**SSOT for skills, rules, commands, and the `ori-pa` agent.** Edit here — not under `my-pa/.cursor/skills`.

Makes Ori's PA available in **every** Cursor project (including RB Lock).

## Data home (not in the plugin)

Living data + secrets stay in the my-pa workspace (`MY_PA_HOME`):

| Path | Contents |
|------|----------|
| `/Users/ori/my-pa/data/contacts/` | People SSOT (`people.md` + `known.json`) — includes RB Lock |
| `/Users/ori/my-pa/data/subjects/` | Expense subject tags |
| `/Users/ori/my-pa/data/suppliers/` | VAT expense suppliers |
| `/Users/ori/my-pa/data/invoices/` | Period manifests |
| `/Users/ori/my-pa/invoices-output/` | Period PDFs: `income/` · `expenses/` · `donations/` |
| `/Users/ori/my-pa/.env` | Google OAuth + Sumit API keys |
| `users/<user>/envs/<env>/` | One folder per user and environment: `mcp.json`, `rules/`, plugin manifest. The Mac login picks `<user>`. The environment defaults to `personal` unless `.cursor/env` names another one, or `<user>/<env>` to override the user too. |
| `/Users/ori/my-pa/vendor/sumit-mcp/` | Digitizers Sumit MCP clone |

Set plugin variable **`MY_PA_HOME`** = `/Users/ori/my-pa` (Customize → Plugins → Configure).

## vs cursor-devops-skills-plugin

| Plugin | Scope |
|--------|--------|
| `cursor-devops-skills-plugin` | Aidoc / RB Lock **engineering** |
| `ori-personal-pa` | Freelance VAT, Sumit, Gmail/Drive PA, people registry |

## Enable

1. Cursor → **Settings → Rules / Plugins** → enable **ori-personal-pa**
2. Configure `MY_PA_HOME` (+ Google OAuth vars if using plugin MCP)
3. Reload Window

## Components

| Kind | Contents |
|------|----------|
| **Rules** | people-registry (always), pa-core, vat-invoices, invoice-include-review (description-triggered) |
| **Skills** | `vat-bimonthly-invoices`, `vat-invoice-collection` (+ `link-fetch.md`), `invoice-include-review` (+ `preview-generation.md`), `google-workspace-mcp-setup`, `people-registry` |
| **Commands** | `/vat-collect`, `/people-add` |
| **Agent** | `ori-pa` |
| **Environments** | `users/<user>/envs/<env>/` — MCP plus that env’s rules. `hooks/hooks.json` uses the Mac login as `<user>` and `personal` unless the open project’s `.cursor/env` names another environment or `<user>/<env>` |

## Invoice output layout

```
$MY_PA_HOME/invoices-output/{period}/
  _PERIOD-SUMMARY.md   # subjects/tags live here
  income/              # Sumit outgoing (flat PDFs)
  expenses/            # VAT expenses (flat PDFs)
  donations/           # donation receipts (flat PDFs)
```

Portal / no-attachment suppliers (Pango, Moovit–Pango, Pazomat, …): follow mail link → signed PDF — documented in `skills/vat-invoice-collection/link-fetch.md`.

Visual include/exclude triage: skill `invoice-include-review` → canvas `invoice-include-review.canvas.tsx` under `~/.cursor/projects/<workspace>/canvases/` (runtime previews; not stored in the plugin).

## Editing

Change skills/rules **in this plugin directory**. `my-pa` holds data + MCP config only.
