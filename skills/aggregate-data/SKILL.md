---
name: aggregate-data
description: >-
  Totals the classified transaction rows by category. Use after classify-data
  has written etl/reports/expenses/<YYYY-MM>/classified.json. Does not fetch, merge, or
  relabel a row.
---

# Aggregate data

Read `rows` in `etl/reports/expenses/<YYYY-MM>/classified.json`. Leave that file unchanged. Do not change `people/`, `accounts/`, `cards/`, `payment-methods/`, or `etl/raw/`.

Write `etl/reports/expenses/<YYYY-MM>/aggregated.json`. Group `rows` by `category`, `category_id`, `category_label`, and `type`. One group per distinct combination.

Each group has `category`, `category_id`, `category_label`, `type`, `count`, and `total_ils`. `count` is the number of rows. `total_ils` is the sum of their `amount_ils`. Income and expense stay in separate groups.

A row with no `category` is not given one. Add its amount to `unmatched` instead of a category group. `unmatched` has `count` and `total_ils` for expense and for income.

Do not include `dropped`. Those transactions are already out of the unit. Do not pay anything and do not move money.
