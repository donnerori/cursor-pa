# Invoice link fetch (portal / no-attachment mails)

Many Israeli suppliers email a **view/download link** instead of attaching a PDF. Gmail MCP auth does **not** federate into vendor portals. For most of these vendors, the mail link itself resolves to a **signed PDF URL** — extract the href from HTML and download with HTTPS.

## When to use

After attachment download (Step 2B/3), for any message that:

- Mentions חשבונית / invoice / סיכום חודש / חשבון חודשי
- Has **no** usable PDF/image attachment
- Contains a CTA like `לצפייה בחשבונית`, `קישור לצפייה במסמכים`, `לחצו כאן`

Do **not** ask Ori to “log into the portal” until link-fetch fails.

## Procedure

1. `get_message` with `includeBodyHtml: true` (or equivalent) for the message ID
2. Extract `href` from the primary invoice CTA (ignore marketing banners / unsubscribe)
3. Prefer the **final** PDF URL:
   - Follow SendGrid / tracking redirects: `curl -sIL -A 'Mozilla/5.0' --max-redirs 10 '<url>'`
   - Or open in Cursor browser → read final `location.href` when it ends in `.pdf`
4. Download: `curl -fsSL -A 'Mozilla/5.0' -L -o invoices-output/{period}/expenses/{date}-{supplier}-{hint}.pdf '<url>'`
5. Verify with `file` → must be `PDF document`
6. Manifest: `"source": "mail-link"`, `"status": "downloaded"`, note original `messageId`

### Network notes

- Sandbox curl may 403 vendor CDNs — retry with full network / outside sandbox
- Some hosts need a `Referer` header (e.g. `https://invoice.pango.co.il/`)
- HEAD may return `405` while GET still returns the PDF — always try GET `-L`

## Known vendors (proven May–Jun 2026)

| Supplier | Mail pattern | Link behavior | Auth if link fails |
|----------|--------------|---------------|--------------------|
| **Pango** parking | `פנגו - סיכום חודש…` · `DoNotReply@pango.co.il` | SendGrid → `invoice.pango.co.il/…Sign.pdf` | App / personal area |
| **Moovit–Pango** transit | `החשבון שלך בתחבורה ציבורית` · `@moovit-pango.co.il` | SendGrid → `mcpsmartphonews.4500.co.il/ShowStatementRedirect/…` → PDF | App |
| **Pazomat** fuel | `חשבונית חודשית לקוח … \| פזומט` · `oper@pazomat.co.il` | SendGrid → signed `docs.fuelpic.com/paz-invoices-prod/….pdf` | Pazomat portal |
| **כביש 6** | `החשבונית החודשית שלך מכביש 6` · `kvish6@printernet.co.il` | Tokenized `service.kvish6.co.il/#/website/invoice?id=…` — **expires ~1 month** | Personal area = **SMS OTP** (not Google) |

## What is *not* federation

| Have | Unlocks |
|------|---------|
| Gmail MCP OAuth | Read mail / attachments via Gmail API |
| Browser Google cookies | Only if vendor uses Sign-in-with-Google *and* browser is logged in |
| Mail magic / signed PDF link | Direct download — **preferred path** |

Do not claim Gmail API tokens can complete vendor Google redirects. Prefer link extract → curl.

## Failure → needs Ori

Mark `needs_review` / portal when:

- Magic link expired (כביש 6: “מייל ישן מידי”)
- Page demands SMS OTP, password, or CAPTCHA
- Redirect lands on HTML login, not PDF
- Download is not a PDF (`file` check fails)

Document blockers in `_PORTAL-AUTH.md` or Gaps section of `_PERIOD-SUMMARY.md`.

## Discovery search (include link-only)

Attachment-only searches miss these. Also run:

```
(סיכום חודש OR "לצפייה בחשבונית" OR "קישור לצפייה" OR "החשבונית החודשית")
(from:pango.co.il OR from:moovit-pango.co.il OR from:pazomat.co.il OR from:kvish6 OR from:printernet.co.il)
after:YYYY/MM/DD before:YYYY/MM/DD
```

Ignore marketing (`marketing-email.pango.co.il`, פרסומת).
