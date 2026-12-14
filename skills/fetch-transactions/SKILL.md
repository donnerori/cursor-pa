---
name: fetch-transactions
description: >-
  Fetches the latest transactions of a bank account or credit card in the
  household baseline and saves them under etl/raw/fetched/open-banking, then
  replaces the older dump. Use for Discount, Visa Cal, Max, or any account or
  card whose service file has a "Fetching" section. Read-only. Does not
  classify, merge, or change the database.
---

# Fetch transactions

Read-only. Do not pay anything and do not move money. A provider's own steps are in its service file in the data repo, not here. This skill is the same for every provider.

## 1. Find the service and its Fetching section

Open `/Users/ori/Documents/cursor-pa-data/database/index.md`, then the account or card file the task names (`type: Bank account` or `Credit card`), then the service file above it. The service file has a `## Fetching` section:

| Account or card | Service file with `## Fetching` |
|-----------------|---------------------------------|
| Discount accounts | `services/finance/accounts/about.md` |
| Visa Cal cards | `services/finance/credit-cards/visa/about.md` |
| Max cards | `services/finance/credit-cards/max/about.md` |

A missing account, card, or `## Fetching` section is an unknown. Do not invent an account, a last four, a login, or a method. Say what is missing and stop.

## 2. Get the rows

The `## Fetching` section names the method:

- **MCP tool.** Call `fetch-transactions` on the named server with the named `bankId`. Pass `startDate` as `YYYY-MM-DD`. If the task names no start, use the first day of the current month. A fetch returns everything from `startDate` to now. It is a full snapshot, not a continuation of the last fetch. Leave `combineInstallments` unset. One call per login, not per account. Save the result to a file with `write_to_file: true`.
- **Cursor browser.** Follow the steps in the section, in the visible `cursor-ide-browser` tab, and save the result to a file.

Rules for both:

- Sign in to a website only in the Cursor browser, where the person can see it. A hidden browser (Puppeteer, a headless Chrome, an external Chrome window) needs the person's yes in that turn, even when an MCP server starts one itself. The section says which providers have only that path.
- The process already holds an MCP server's login. Do not read the keychain for a server, do not print a password, and do not pass a secret into a tool. A login you type into the Cursor browser is the one exception: read it with `security find-generic-password -s israeli-bank-mcp -a <ACCOUNT> -w` and pass it only to `browser_fill`. The keychain accounts are in the service file. A missing login is `israeli-bank-credentials`.
- A code by SMS is `sms-otp` (Messages for web). A captcha or an unexpected prompt means stop and ask the person to finish it in the tab. Do not retry a login more than once. Do not invent a phone number or a code.
- Do not press anything that pays, converts, redeems, or changes the account.

## 3. Save and replace

Run the script in `cursor-pa-tools`. It writes one dump per account or card, checks it against the older dump of the same account or card and month, and writes the manifest row. Then `replace-older-fetch` says what the checks mean.

```bash
cd /Users/ori/Documents/cursor-pa-tools/israeli-bank
node save-dump.mjs scraper     --input <file> --bank-id discount|visaCal|max --server <server> --start YYYY-MM-DD   # MCP result
node save-dump.mjs max-browser --input <file> --server cursor-ide-browser --login ori --start YYYY-MM-DD           # Max in the browser
```

Run it first without `--delete` and read the `PASS` and `KEEP` lines. When every `KEEP` is understood, run it again with `--delete`, which removes the `PASS` files. `--waive-balance` accepts a lost balance and only the person can ask for it. `--rewrite` regenerates today's own file and never an older day's file.

The dump goes to `etl/raw/fetched/open-banking/<YYYY-MM>/banks/discount/<private|public>/transactions-<YYYY-MM-DD>.json` or `credits/<max|visa-cal>/<last4>/transactions-<YYYY-MM-DD>.json`. An account number or card with no concept file in the database is listed as `SKIPPED` and not saved. Do not invent a concept id.

Keep every row the provider returned, including the row that pays a card bill. Do not classify a row and do not drop a card bill because the card's charges were fetched too. Merging is `merge-data`. Do not change `people/`, `accounts/`, `cards/`, or `payment-methods/`.

## 4. Tell the person

Say what was fetched (accounts, cards, row counts, window), which older files were deleted, which were kept and why, and anything `SKIPPED`. A balance is only ever quoted with its date.
