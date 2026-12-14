---
name: fetch-bank-account-data
description: >-
  Fetches raw bank-account transactions from the israeli-bank MCP for an
  account in the household baseline. Use when gathering Discount rows,
  including a standing direct debit or a cheque. Does not fetch a credit card.
---

# Fetch bank account data

Read-only. Do not pay anything and do not move money.

Open `/Users/ori/Documents/cursor-pa-data/database/index.md`, then only the account files this task needs. An account file has `type: Bank account`. A missing account file is an unknown. Do not invent an account or an account number.

## Call

On the MCP server named in the account file, call `fetch-transactions` with `bankId` set to that file's company id.

Both Discount accounts are one login on `israeli-bank` with `bankId` `discount`. Fetch `discount` once per run. Do not fetch it again for the second account.

| Account | Server | `bankId` | Account number |
|---------|--------|----------|----------------|
| `accounts/discount-private-ori-eti` | `israeli-bank` | `discount` | `0126768058` |
| `accounts/discount-business-ori` | `israeli-bank` | `discount` | `0168847878` |

The account file wins when this table and the file disagree. Match each returned `accountNumber` to the account file. `DISCOUNT_NUM` is קוד מזהה, not this account number.

Pass `startDate` as `YYYY-MM-DD`. If the task names no start, use the first day of the current month. Leave `combineInstallments` unset.

The process already holds the login. Do not read the keychain, do not print a password, and do not pass a secret into the tool. A missing login is `israeli-bank-credentials`. If the scrape stops for an SMS code, use `sms-otp` (Messages for web). Do not invent a phone number or a code. Ask the person only if Messages is unpaired after `portal_messages_open`.

## Keep

Write the tool result unchanged under `runs/<YYYY-MM-DD>-<short-name>/raw/accounts-discount.json`. Record the concept id of each account number the result contains. An account number with no concept file stays in the result and gets no invented id.

A standing direct debit and a cheque are rows in this result, not a second fetch. Keep every transaction the bank returned, including the row that pays a credit-card bill. Do not classify a row, and do not drop that bill because the card charges were fetched separately. That merge is `merge-data`. Cash is not a payment method. A card fetch is `fetch-credit-card-data`.

Do not change `people/`, `accounts/`, `cards/`, or `payment-methods/`.
