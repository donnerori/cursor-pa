# cursor-pa (Cursor plugin)

Local plugin: `~/.cursor/plugins/local/cursor-pa` → `/Users/ori/Documents/cursor-pa-harness`

Agents, personas, toolkits, and per-user environments. A toolkit lives once under `toolkits/<id>/`. Each environment that uses it links that folder into its own `rules/` and `skills/`.

## Harness

| Folder | Role |
|--------|------|
| `cursor-pa-harness` | This plugin. Agents, personas, skills, and which programs an environment starts. |
| `cursor-pa-tools` | Programs Cursor starts. One folder per server, each with `run.sh`. |
| `cursor-pa-data` | Household data repo. The OKF 0.3 bundle is `database/` (`database/index.md` is its root), `planning/` is open work, `etl/` is raw, indexed, and reports (`etl/about.md`). |

Inside this repo, `.cursor/rules/` and `.cursor/skills/` are local. `skills/`, `agents/`, `personas/`, and `users/<user>/envs/<env>/` are the plugin. `.cursor-plugin/plugin.json` publishes `skills/`. The local `cursor-pa-data` skill is how a run fetches the baseline and where it lands output.

## Enable

1. Cursor → **Settings → Rules / Plugins** → enable **cursor-pa**
2. Reload Window

## Components

| Kind | Contents |
|------|----------|
| **Agents** | `agents/<id>/AGENT.md` — `account-manager` uses `expense-tracker`, `expense-collector`, `source-tracker`, `payment-tracker`, `expense-analyzer`, `expense-optimizer`; `mivtzoim-manager` uses `ot-bsefer-hatora`, `weekly-report`; `office-manager` uses `doc-archiver`, `multimedia-archiver`; `data-manager` uses `data-collector`, `data-indexer`, `data-analyzer`; `laptop-manager` uses `mcp-manager`; `mobile-manager` and `social-manager` have no personas yet |
| **Personas** | `personas/<id>/PERSONA.md` |
| **Toolkits** | `gmail` linked from ori personal. `outlook` linked from ori tandemg. `whatsapp` linked from ori personal, aidoc, and tikal. No skills in them yet |
| **Skills** | `skills/<name>/SKILL.md` — `israeli-bank-credentials` stores a bank or card login in the keychain for the israeli-bank server; `fetch-transactions` fetches the raw rows of a bank account or card (each provider's steps are in its service file under `## Fetching`) and `replace-older-fetch` replaces the older dump; `fetch-max-back` reads Max TOTAL and Dream Card points in the Cursor browser; `merge-data` makes one unit; `classify-data` labels each row; `aggregate-data` totals the rows by category; `stage-raw-data` lands an ingested file in `etl/raw/`; `fetch-camscanner-data` downloads CamScanner scans into `etl/raw/artifacts/camscanner`; `suggest-mcp-server` ranks three registry candidates with OpenSSF Scorecard; `install-mcp-server` installs the chosen server as its own directory under cursor-pa-tools; `mcp-server-status` reports the latest sanity check; `watch-mcp-servers` runs that check every five minutes; `repair-mcp-server` fixes a server the watch marked failed; `whatsapp-pairing` checks the WhatsApp device is still paired (the watch flags an expired pairing) and opens the Device Pairing page in the Cursor browser to link it again; `service-portal` signs in to a service private zone with the SMS code from Messages for web and reads the page, and `portal_document` downloads a document a portal shows behind a button; `map-supplier-services` fetches every product at one supplier by running that supplier's reader, and writes readings to `etl/indexed/service-portal/<supplier>/` (md) and `etl/raw/fetched/service-portal/<supplier>/` (json); `switch-google-mailbox` temporarily moves Gmail (and shared Google MCP plugins) to another household `google_account` such as Eti's, then restores Ori |
| **Environments** | `users/<user>/envs/<env>/` — MCP plus that env’s rules. `hooks/hooks.json` uses the Mac login as `<user>` and `personal` unless the open project’s `.cursor/env` names another environment or `<user>/<env>` |

## vs other plugins

| Plugin | Scope |
|--------|--------|
| `cursor-devops-skills-plugin` | Aidoc / RB Lock **engineering** |
| `cursor-pa` | Account manager, mivtzoim manager, office manager, data manager, laptop manager, mobile manager, social manager, personas, toolkits, environments |
