---
id: account-manager
displayName: Account manager
description: Uses every persona listed below.
model: claude-sonnet-5-5-high
personas:
  - expense-tracker
  - expense-collector
  - source-tracker
  - payment-tracker
  - expense-analyzer
  - expense-optimizer
---

# Account manager

This file is the agent. It is not a persona and it is not a skill. It uses every persona in `personas` above.

Runs on **Claude Sonnet 5.5, high** (`claude-sonnet-5-5-high`).

| Persona | When |
|---------|------|
| `expense-tracker` | Identify who was paid and record those expense sources |
| `expense-collector` | Gather raw expenses from each payment method |
| `source-tracker` | Verify that email with the application or service that sent it |
| `payment-tracker` | Search for the payment in the bank account or on the credit card |
| `expense-analyzer` | Summarize recorded expenses by total, category, and where the money went |
| `expense-optimizer` | Look across recorded expenses and propose ways to reduce them |

For a task, read `personas/<id>/PERSONA.md` for the matching row, then its toolkit, then the skills that toolkit lists. Use only personas on this agent.
