---
name: classify-data
description: >-
  Labels each row of the merged data unit with an English category. Use after
  merge-data has written etl/reports/expenses/<YYYY-MM>/merged.json. Does not fetch, merge,
  or aggregate.
---

# Classify data

Read `rows` in `etl/reports/expenses/<YYYY-MM>/merged.json`. Leave that file and `etl/raw/` unchanged. Do not change `people/`, `accounts/`, `cards/`, or `payment-methods/`.

Write `etl/reports/expenses/<YYYY-MM>/classified.json`. Copy each merged row and add its category. Keep `dropped` as it arrived from the merge. Read the category lists before writing a row:

- `/Users/ori/Documents/moneytor/.cursor/rules/moneytor-preparation.mdc`
- `/Users/ori/Documents/moneytor/.cursor/rules/moneytor-classifications.json`
- `/Users/ori/Documents/moneytor/.cursor/rules/moneytor-record-example.json`

## Category

`category` is the English `label_en`. That is the personal-assistant category. Also set `category_id` and `category_label` to the Hebrew pair for the same row. The Hebrew label is only the Moneytor name.

Use the expense list for an expense and the income list for income. A group heading is not a category. Do not invent a category. Do not put an unmatched row in a catch-all, including "Untracked expense" or "Miscellaneous", unless the description states that category. An unmatched row stays in `rows` with `review_required` true and no category.

Do not add or drop a transaction. Do not change `payment_method`. Totalling the rows by category is `aggregate-data`. Do not pay anything and do not move money.
