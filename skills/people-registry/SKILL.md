---
name: people-registry
description: >-
  Look up or update Ori's cross-project people registry (RB Lock, TandemG,
  freelance). Use when asked who someone is, contact emails, ownership,
  bookkeeper/CEO, or to add people to the PA contact list.
---

# People registry

## SSOT

```
$MY_PA_HOME/data/contacts/people.md    # human
$MY_PA_HOME/data/contacts/known.json   # machine
```

Default `MY_PA_HOME=/Users/ori/my-pa`.

## When to use

- “Who is …?”, “email for …”, “RB Lock stakeholders”
- Add bookkeeper / CEO / client contacts
- Ownership cheat-sheet (budget, security, infra)

## How to update

1. Edit **both** `people.md` (readable) and `known.json` (structured)
2. Set `contexts`: `rb-lock`, `freelance`, or both
3. Link `organization_id` to an org in `known.json`
4. Do **not** create a divergent copy under RB Lock `architecture/docs/people.md` — that file should only point here

## RB Lock

All RB Smart Locks people (Rav Bariach, TandemG delivery, CyberIntegrity, Sciener) live in this registry under project `rb-lock`. The Cursor plugin makes them available while working in the RB Lock repo.
