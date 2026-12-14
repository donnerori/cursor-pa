---
name: fetch-credit-card-data
description: >-
  Fetches raw credit-card transactions from the israeli-bank MCP for a card
  in the household baseline. Use when gathering Visa Cal or Max charges, or
  any other credit-card rows. Does not fetch a bank account.
---

# Fetch credit card data

Read-only. Do not pay anything and do not move money.

Open `/Users/ori/Documents/cursor-pa-data/database/index.md`, then only the card files this task needs. A card file has `type: Credit card`. A missing card file is an unknown. Do not invent a card, a last-4, or a login.

## Call

On the MCP server named in that card file, call `fetch-transactions`.

| Card | Server | `bankId` |
|------|--------|----------|
| `services/finance/credit-cards/visa/ori` | `israeli-bank` | `visaCal` |
| `services/finance/credit-cards/visa/eti` | `israeli-bank-eti` | `visaCal` |
| `services/finance/credit-cards/max/ori` | `israeli-bank` | `max` |
| `services/finance/credit-cards/max/eti/3827` | `israeli-bank-eti` | `max` |

The server in the card file wins when this table and the file disagree. One call per login or card file. Do not call `visaCal` on `israeli-bank-eti` for Ori. Ori's Max login is `israeli-bank`. Eti's Max login is `israeli-bank-eti`.

Pass `startDate` as `YYYY-MM-DD`. If the task names no start, use the first day of the current month. Leave `combineInstallments` unset so each installment stays its own row.

The process already holds the login. Do not read the keychain, do not print a password, and do not pass a secret into the tool. A missing login is `israeli-bank-credentials`. If the scrape stops for an SMS code, use `sms-otp` (Messages for web). Do not invent a phone number or a code. Ask the person only if Messages is unpaired after `portal_messages_open`.

## Keep

Write the tool result unchanged under `runs/<YYYY-MM-DD>-<short-name>/raw/<concept-id>.json`. The concept id uses dashes for the slash (`services/finance/credit-cards/visa/ori` lands at `raw/services-finance-credit-cards-visa-ori.json`). Record the concept id and the server next to the result. Do not drop a field.

Do not change `people/`, `accounts/`, `cards/`, or `payment-methods/`. Do not classify a row, and do not drop a charge because the same card bill also appears on a bank account. That merge is `merge-data`. A bank account fetch is `fetch-bank-account-data`.
