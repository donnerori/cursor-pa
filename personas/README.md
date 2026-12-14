# Personas

Roles an agent uses. Skills come from the toolkits on the persona. `expense-collector` uses `fetch-credit-card-data` and `fetch-bank-account-data`. `data-collector` uses `merge-data` and `classify-data`. `expense-analyzer` uses `aggregate-data`. `doc-archiver` uses `fetch-camscanner-data`. `data-collector` uses `stage-raw-data`. `mcp-manager` uses `suggest-mcp-server`, `install-mcp-server`, `mcp-server-status`, `watch-mcp-servers`, and `repair-mcp-server`. `expense-optimizer` uses `local-service-search`. The other personas have no skills yet.

| Id | Display name | Agent | Job |
|----|----------------|-------|-----|
| [expense-tracker](expense-tracker/PERSONA.md) | Expense tracker | account-manager | Identify who was paid and record those expense sources |
| [expense-collector](expense-collector/PERSONA.md) | Expense collector | account-manager | Gather raw expenses from each payment method |
| [source-tracker](source-tracker/PERSONA.md) | Source tracker | account-manager | Verify that email with the application or service that sent it |
| [payment-tracker](payment-tracker/PERSONA.md) | Payment tracker | account-manager | Search for the payment in the bank account or on the credit card |
| [expense-analyzer](expense-analyzer/PERSONA.md) | Expense analyzer | account-manager | Summarize recorded expenses by total, category, and where the money went |
| [expense-optimizer](expense-optimizer/PERSONA.md) | Expense optimizer | account-manager | Look across recorded expenses and propose ways to reduce them |
| [ot-bsefer-hatora](ot-bsefer-hatora/PERSONA.md) | Ot Bsefer HaTorah | mivtzoim-manager | Register kids for Ot Bsefer HaTorah from the dedicated WhatsApp group and verify the registration |
| [weekly-report](weekly-report/PERSONA.md) | Weekly report | mivtzoim-manager | Register the weekly report from the dedicated WhatsApp group |
| [doc-archiver](doc-archiver/PERSONA.md) | Document archiver | office-manager | Save and retrieve important documents from agents, mobile, Slack, WhatsApp, and CamScanner |
| [multimedia-archiver](multimedia-archiver/PERSONA.md) | Multimedia archiver | office-manager | Save, back up, and retrieve pictures, videos, and phone conversations |
| [data-collector](data-collector/PERSONA.md) | Data collector | data-manager | Gather identity facts from email, build one Moneytor data unit with each row labeled by an English category, and land an ingested file under `etl/raw/` |
| [data-indexer](data-indexer/PERSONA.md) | Data indexer | data-manager | Index a raw file from `etl/raw/` into `etl/indexed/` or a database concept |
| [data-analyzer](data-analyzer/PERSONA.md) | Data analyzer | data-manager | Keep those facts as structured baseline context in cursor-pa-data |
| [mcp-manager](mcp-manager/PERSONA.md) | MCP manager | laptop-manager | Find an MCP server, rank three candidates with OpenSSF Scorecard, install the chosen one, watch every configured server every five minutes, report status, and fix a server the watch marked failed |
| [legal-counsel](legal-counsel/PERSONA.md) | Legal counsel | legal-manager | Read a notice, ticket, or debt claim, check it against the record and the law, list the options with deadlines, and track the matter |
| [correspondence-drafter](correspondence-drafter/PERSONA.md) | Correspondence drafter | legal-manager | Write a formal Hebrew email or message to a government office, the municipality, or a collector. Drafts only |
| [moneytor-operator](moneytor-operator/PERSONA.md) | Moneytor operator | financial-mentor | Sign in to Moneytor, scrape expense and income tags, and sync prepared transaction rows into the app |

Order for one expense: expense tracker, then expense collector, then source tracker, then payment tracker, then expense analyzer, then expense optimizer. The data collector merges the bank and card transactions into one unit, then labels each row with an English category. The Hebrew Moneytor label stays on the row for the app. The expense analyzer totals that unit by category.

Order for the personal-assistant baseline: data collector, then data analyzer. A staged file goes data collector, then data indexer.
