# cursor-pa (Cursor plugin)

Local plugin: `~/.cursor/plugins/local/cursor-pa` → `/Users/ori/Documents/cursor-pa`

Agents, personas, toolkits, and per-user environments. VAT skills, rules, commands, and the `ori-pa` agent live in the vat-collector repo (`.cursor/`), not in this plugin, until they are merged here.

Toolkit skill names (`vat-invoice-collection`, `vat-bimonthly-invoices`, `invoice-include-review`, `people-registry`, `google-workspace-mcp-setup`) resolve only when the vat-collector project is open.

## Data home

Living data stays outside this plugin (`MY_PA_HOME`, default `/Users/ori/my-pa`). `vat-collector` is not merged yet.

## Enable

1. Cursor → **Settings → Rules / Plugins** → enable **cursor-pa**
2. Configure `MY_PA_HOME`
3. Reload Window

## Components

| Kind | Contents |
|------|----------|
| **Agents** | `agents/<id>/AGENT.md` — `account-manager` uses `expense-tracker`, `source-tracker`, `payment-tracker` |
| **Personas** | `personas/<id>/PERSONA.md` |
| **Toolkits** | `toolkits/<id>/TOOLKIT.md` — `books`, `expenses`, `people`, `workspace` |
| **Environments** | `users/<user>/envs/<env>/` — MCP plus that env’s rules. `hooks/hooks.json` uses the Mac login as `<user>` and `personal` unless the open project’s `.cursor/env` names another environment or `<user>/<env>` |

## vs other plugins

| Plugin | Scope |
|--------|--------|
| `cursor-devops-skills-plugin` | Aidoc / RB Lock **engineering** |
| vat-collector `.cursor/` | VAT skills, rules, commands, `ori-pa` agent (this project only) |
| `cursor-pa` | Account manager, personas, toolkits, environments |
