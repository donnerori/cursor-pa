# Expense subjects

SSOT: `$MY_PA_HOME/data/subjects/categories.json` (default `/Users/ori/my-pa/data/subjects/categories.json`)

## List

| id | Label | Aliases | Includes |
|----|-------|---------|----------|
| `transportation` | Transportation | `vehicle`, `transport` | Fuel, parking, tolls, car insurance, maintenance, leasing |
| `electricity` | Electricity | `power` | Home/office power bills (IEC, etc.) |
| `communication` | Communication | `telecom`, `phone`, `internet` | Mobile, internet, landline |
| `office` | Office | `workspace`, `admin` | Rent, coworking, supplies, furniture, accountant |
| `other` | Other / uncategorized | — | Clear invoice, wrong bucket — Ori reviews |

## Outgoing (not an expense subject)

| id | Label |
|----|-------|
| `outgoing-sumit` | Outgoing client invoices via Sumit |

## Gmail search hints (combine with period `after:` / `before:`)

### Transportation
```
(דלק OR חניה OR ביטוח OR ליסינג OR fuel OR parking OR toll OR פנגו OR פזומט OR "כביש 6")
(חשבונית OR invoice OR "סיכום חודש" OR "לצפייה בחשבונית")
```
Many of these are **link-only** (no `has:attachment`) — run link-fetch after search.

### Electricity
```
(חשמל OR "חברת החשמל" OR IEC OR electricity) has:attachment
```

### Communication
```
(סלולר OR אינטרנט OR cellcom OR partner OR pelephone OR hot OR bezeq) has:attachment
```

### Office
```
(שכירות OR משרד OR accountant OR "רואה חשבון" OR coworking) (חשבונית OR invoice) has:attachment
```

### Broad discovery
```
(has:attachment) (חשבונית OR "חשבונית מס" OR invoice OR receipt)
(סיכום חודש OR "לצפייה בחשבונית" OR "קישור לצפייה" OR "החשבונית החודשית")
```

## Excluded by default

AWS, GCP, GitHub, domain registrars, DevOps SaaS — unless Ori explicitly asks.
