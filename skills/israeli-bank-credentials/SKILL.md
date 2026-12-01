---
name: israeli-bank-credentials
description: >-
  Stores a bank or credit-card login in the macOS keychain for the israeli-bank
  MCP server, including a separate Visa Cal login and a separate Max login for
  Ori and for Eti. Use when the user asks to add, connect, or update a bank
  or credit card password, username, or identification code for israeli-bank,
  Discount, Visa Cal, Max, or another company the scraper supports.
---

# Add a bank or card login

Read `/Users/ori/Documents/cursor-pa-tools/israeli-bank/README.md` and `run.sh` first. The README lists the keychain accounts the server exports. Follow that list; do not invent account names.

## Rules

- The person types each secret. Give them `security add-generic-password` with `-w` and no value, so macOS prompts. Do not pass a secret to `-w`, do not write a `.env`, and do not print a keychain value.
- Confirm storage with `security find-generic-password -s israeli-bank-mcp -a ACCOUNT` and no `-w`. Success is exit code 0.
- Do not change the keychain item's access control.
- A new company needs a keychain item for every login field and an export in `run.sh`. An item the script does not export is unused.

## Name each account

The company id is the `CompanyTypes` key (`visaCal`, `discount`, and the rest in the scraper's `definitions.js`). Login fields are that company's `loginFields`.

The account name is the env var: uppercase the company id and the field, with `_` inserted before each capital in the original spelling. `discount` + `num` is `DISCOUNT_NUM`.

Visa Cal is stored per person. Prefix that account name with `ORI_` or `ETI_`: `ORI_VISA_CAL_USERNAME`, `ETI_VISA_CAL_PASSWORD`. `run.sh` maps the chosen person's items onto `VISA_CAL_USERNAME` and `VISA_CAL_PASSWORD`. One process holds one Cal login. Ori's environment runs `run.sh ori` as `israeli-bank` and `run.sh eti` as `israeli-bank-eti`.

Max is one login per person. Ori's accounts are `MAX_USERNAME` and `MAX_PASSWORD`, with no person prefix. Eti's are `ETI_MAX_USERNAME` and `ETI_MAX_PASSWORD`. `run.sh ori` exports Ori's names as-is. `run.sh eti` maps Eti's items onto `MAX_USERNAME` and `MAX_PASSWORD`. Fetch Ori with `bankId` `max` on `israeli-bank`. Fetch Eti with `bankId` `max` on `israeli-bank-eti`.

Skip a field the person cannot type, such as `otpCodeRetriever`.

Discount's `id` is מספר זהות. Discount's `num` is קוד מזהה, not the bank account number. Discount is loaded only by `run.sh ori`. Max's `username` and `password` are the private password login on the Max site. Ori and Eti each have their own.

## Store

For each account name:

```bash
security add-generic-password -s israeli-bank-mcp -a ACCOUNT -U -w
```

`-U` replaces an existing item with the same service and account.

## Export

In `/Users/ori/Documents/cursor-pa-tools/israeli-bank/run.sh`, export every new account for the person that should use it.

Use `keychain_value` when that process must have the company. That stops startup when the item is missing. Use `keychain_optional` when the company may be absent.

After `run.sh` or `mcp.json` changes, the user reloads the Cursor window so both MCP processes start again.
