---
name: merge-data
description: >-
  Merges raw bank-account and credit-card transactions into one data unit.
  Use after fetch-credit-card-data and fetch-bank-account-data have landed
  etl/raw/fetched/open-banking/<YYYY-MM>/. Does not classify and does not aggregate.
---

# Merge data

Until a transaction indexing stage exists, read the fetched dump `etl/raw/fetched/open-banking/<YYYY-MM>/` (bank files under `banks/`, card files under `credits/`). Leave those files unchanged. Do not change `people/`, `accounts/`, `cards/`, or `payment-methods/`.

Write one JSON object to `etl/reports/expenses/<YYYY-MM>/merged.json`. `rows` is the data unit: one transaction from the bank result and one from each card result. Do not add a category.

Each row has `source_id`, `date`, `amount_ils`, `type`, `payment_method`, `notes`, and `concept_id`. `source_id` is the concept id, the transaction identifier, and the date, joined so the same raw transaction merges to the same id. `date` is `YYYY-MM-DD`. `amount_ils` is the positive shekel amount. `notes` is the raw description.

A card row has `type` `expense` and `payment_method` `אשראי`. A bank row that brings money in has `type` `income`. A bank row that sends money out has `type` `expense`. A cheque the description states uses `צ'יק`. A standing direct debit has no Moneytor payment method. Leave `payment_method` empty and set `review_required` true. Do not use `העברה` or `מזומן`.

A bank row that pays a credit-card bill is not a second transaction when that card's charges are in this same fetched dump. Leave it out of `rows`. Put its `source_id` in `dropped`.

An installment, a refund, a reversal, or a foreign-currency amount stays in `rows` with `review_required` true. Do not pay anything and do not move money. Classifying the unit is `classify-data`.
