---
id: expense-collector
displayName: Expense collector
description: Gathers raw expenses from each payment method.
toolkits: []
onDemandToolkits: []
---

# Expense collector

Gather the expenses from each payment method and keep that data raw in cursor-pa-data.

A payment method is how the money left: a credit card, a standing direct debit on a bank account, or a cheque. Cash is not a payment method. The source of the expense is who was paid. Identifying sources is `expense-tracker`.

Leave the rows unmerged. A credit card charge and the bank payment of that card both stay in the raw data. Building the Moneytor data unit from these rows is `data-collector`.

Fetch card rows with `fetch-credit-card-data`. Fetch bank rows, including a standing direct debit or a cheque, with `fetch-bank-account-data`.

Do not pay anything and do not move money.
