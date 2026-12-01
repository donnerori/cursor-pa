---
name: switch-google-mailbox
description: >-
  Temporarily switches Cursor's Google MCP plugins (Gmail, and the same
  pattern for Calendar/Drive/Docs/Sheets when they share one Google login)
  from Ori's default mailbox to another household Google account such as
  Eti's, then switches back. Use when mail, invoices, or Google files live
  in etidonner@gmail.com or another person concept's google_account, when
  the user asks to connect Eti's Gmail, switch Google account, or grant
  access to someone else's inbox, and when forwarding into Ori's mail is
  not enough.
---

# Switch Google mailbox

Cursor's Gmail plugin (and other Google Workspace MCP plugins that share that OAuth) hold **one Google account at a time**. The personal environment default is Ori. To read another person's mailbox, switch, do the work, then restore Ori.

Do not take a password. Auth is Google OAuth in the browser, with the account owner present.

## Known household accounts

Read the person concept for the address. Do not invent an email.

| Person concept | `google_account` | Role |
|---|---|---|
| `people/family/nuclear-family/ori/about` | `oridonner@gmail.com` | Default for the personal PA. Restore here when done. |
| `people/family/nuclear-family/eti/about` | `etidonner@gmail.com` | HOT mobile invoices and other mail that lands with Eti. |

A new person needs `google_account` on their concept before this skill can name them.

## Prefer forward when it is enough

If only a few known messages are needed (for example HOT invoices Eti already receives):

1. Ask Eti to search her Gmail and **forward** those threads to `oridonner@gmail.com`.
2. Search Ori's mailbox. Do not switch.

Switch only when a **full search** of the other inbox is required, or the user explicitly asks for option 2 / temporary connect.

## Switch procedure

1. **Confirm the target** with the user: which person / which `google_account`, and what to find or do there.
2. **Warn clearly:** Ori's Gmail tools pause until the session is restored. Do not send mail as Ori while Eti (or another account) is connected.
3. **Ask the account owner to complete OAuth** on this Mac (or whatever machine runs Cursor):
   - Cursor Settings → Plugins → **Gmail** (and any other Google plugin that must follow the same login).
   - Disconnect / Sign out the current Google account if the UI offers it.
   - Authorize / Sign in with the **target** Google account.
   - Approve the Gmail (and related) scopes Google shows.
4. **Verify** before real work: call Gmail `search_threads` with a trivial query (for example `newer_than:7d`) and check that a returned `toRecipients` or `viewUrl` `authuser=` matches the target address. If tools report `needsAuth` / 401, call `mcp_auth` for that namespace and retry once.
5. **Do only the agreed work** in that mailbox (search, read, optionally draft). Prefer read over send. If sending is required, say which address will appear as From.
6. **Restore Ori immediately after:**
   - Same Plugins → Gmail flow → authorize `oridonner@gmail.com` again.
   - Verify with a short search that `authuser=oridonner@gmail.com` (or that subjects/recipients match Ori's mail).
7. **Record** in the chat (and in any report you write) which mailbox was used, for how long, and that Ori was restored.

If restore fails, stop and tell the user Gmail is still on the other account. Do not continue as if Ori were connected.

## Other Google plugins

Calendar, Drive, Docs, and Sheets may share the same Google login. When the user needs those for the same person:

- Switch Gmail (or the Google plugin that owns the OAuth) with this skill first.
- Then use those tools.
- Restore Ori at the end the same way.

If a plugin supports a true second account later, prefer that over disconnecting Ori. Until then, treat one-at-a-time as the rule.

## What not to do

- Do not ask Eti (or anyone) to type her Google password into chat or into a shell.
- Do not leave the session on Eti's account overnight or across unrelated tasks.
- Do not invent a second Gmail MCP server name unless one is installed under `cursor-pa-tools` and wired in `mcp.json`.
- Do not use this skill for bank or Max/Cal logins — that is `israeli-bank-credentials` and `run.sh ori` / `run.sh eti`.

## Example prompts this skill covers

- "Connect Eti's Gmail so you can find HOT invoices."
- "Switch Google to etidonner, search for Golan bills, then switch back."
- "I need her Drive/Gmail for this; use the mailbox switch skill."
