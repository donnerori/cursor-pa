---
name: google-workspace-mcp-setup
description: >-
  Provision and authenticate Google Workspace MCP (Gmail, Drive, Calendar, etc.):
  enable GCP APIs via gcloud, OAuth client/.env, Cursor Connect, and smoke-test.
  Use when Ori says run Workspace MCP agent setup, Connect Gmail MCP, verify
  Workspace MCP, fix MCP auth failures, dynamic client registration errors, or
  first-time personal Google account wiring.
---

# Google Workspace MCP — setup + auth

One skill for **provision** (GCP) and **Connect** (Cursor). Ori hands off `gcloud` once; agent enables APIs and writes credentials; Ori completes browser Connect.

Config SSOT: `$MY_PA_HOME/mcps/google-workspace/MCP.md`  
Pointer: `$MY_PA_HOME/mcps/google-workspace/AGENT-SETUP.md`  
Scripts: this skill's `scripts/` under the **ori-personal-pa** plugin (not my-pa).

Default project: **`ori-pa`**.
Skill root: `~/.cursor/plugins/local/ori-personal-pa/skills/google-workspace-mcp-setup`

## Triggers

| Ori says | You do |
|----------|--------|
| `run Workspace MCP agent setup` | Full provision checklist |
| `verify Workspace MCP` / `test gmail mcp` | § Connect + verify |
| `Connect Gmail` / auth failed / DCR error | § Connect + § Failures |
| Pastes Client ID/Secret or JSON path | Write `.env` + inject `mcp.json` auth if needed |
| `use SA at ~/.config/my-pa/gcp-ops-sa.json` | Export creds, then provision |

## Auth model

| Credential | Purpose |
|------------|---------|
| `gcloud auth login` / ADC / GCP ops SA | Enable APIs only |
| Cursor **Connect** (user OAuth) | Gmail/Drive/Calendar **data** |
| Service account as MCP identity | **Never** for personal `@gmail.com` |

Cursor desktop GUI often **does not** resolve `${env:…}` from project `.env` for remote MCP. After writing `.env`, also put `CLIENT_ID` / `CLIENT_SECRET` in `.cursor/mcp.json` `auth` blocks (file is gitignored; template: `mcp.json.example`).

Redirect URIs (Web application client):

- `http://localhost:8787/callback` (**required**)
- `https://www.cursor.com/agents/mcp/oauth/callback` (optional, Cloud Agents)

Do **not** use `cursor://…` — Google rejects it. Do **not** use `gcloud iam oauth-clients` or deprecated `gcloud iap oauth-*`.

---

## A — Provision (GCP)

### 0. Preconditions

```bash
command -v gcloud || { echo "Install: brew install --cask google-cloud-sdk"; exit 1; }
gcloud auth list
PROJECT_ID="${PROJECT_ID:-$(gcloud config get-value project 2>/dev/null)}"
# Prefer ori-pa
```

Billing block on API enable → Ori links billing, then resume.

### 1–2. Enable APIs

```bash
SKILL_ROOT="${ORI_PA_PLUGIN:-$HOME/.cursor/plugins/local/ori-personal-pa}/skills/google-workspace-mcp-setup"
bash "$SKILL_ROOT/scripts/enable_apis.sh" "$PROJECT_ID"
```

### 3–4. Consent + OAuth client (Console — Ori)

No public API to create Auth Platform clients (2026).

1. Consent: `https://console.cloud.google.com/auth/overview?project=PROJECT_ID`  
   External → test user → scopes in [reference.md](reference.md)
2. Client: `https://console.cloud.google.com/auth/clients/create?project=PROJECT_ID`  
   Web application · name `Ori Personal PA (Cursor)` · redirects above

### 5. Write credentials

```bash
SKILL_ROOT="${ORI_PA_PLUGIN:-$HOME/.cursor/plugins/local/ori-personal-pa}/skills/google-workspace-mcp-setup"
# writes to $MY_PA_HOME/.env (default /Users/ori/my-pa/.env)
bash "$SKILL_ROOT/scripts/write_oauth_env.sh" \
  --client-id '....apps.googleusercontent.com' \
  --client-secret '...'
# or: --from-json /path/to/client_secret_*.json
```

Then ensure `$MY_PA_HOME/.cursor/mcp.json` has literal `auth.CLIENT_ID` / `CLIENT_SECRET` on each Workspace `url` server (Desktop Cursor). Never commit that file. Report **credentials written** — do not echo secrets.

### 6. Optional GCP ops SA

Only if Ori asks — [reference.md](reference.md).

### 7. Handoff

```markdown
## Workspace MCP provisioning

| Step | Status |
|------|--------|
| Project | `PROJECT_ID` |
| APIs | enabled |
| `.env` + `mcp.json` auth | written / waiting |

**Needs you:** Reload Window → Tools & MCP → Connect `gmail` (then drive/calendar as needed).
```

---

## B — Connect + verify (Cursor)

1. **Cmd+Shift+P → Reload Window** (after `mcp.json` / credential changes)
2. **Settings → Tools & MCP** → each Workspace server → **Connect**
3. Browser: approve scopes; callback hits `http://localhost:8787/callback` (Cursor listens — Ori does not host this)
4. Repeat per server if needed (same OAuth client)

### Smoke tests (agent)

| Server | Test |
|--------|------|
| Gmail | `search_threads` · `query: newer_than:7d` or `has:attachment newer_than:30d` |
| Drive | `search_files` for a known name |
| Calendar | `list_calendars` |
| People | `get_user_profile` |

Report: **Workspace MCP · auth OK** — list connected servers.

Server ids look like `project-0-my-pa-gmail`. Use `GetMcpTools` for live tool names.

---

## Failures

| Symptom | Fix |
|---------|-----|
| `does not support dynamic client registration` | Static client missing in live config — put CLIENT_ID/SECRET in `.cursor/mcp.json` `auth`, Reload, Connect |
| Server `loading` / Connect timeout | Finish browser consent; check Tools & MCP shows Connected |
| `invalid_client` / redirect mismatch | Redirect must include `http://localhost:8787/callback` |
| Access blocked | Add email as Test user on consent screen |
| `${env:GOOGLE_OAUTH_*}` empty | Desktop Cursor: use literals in `mcp.json` (gitignored), not only `.env` |
| Tool / API not found | Enable standard **and** MCP API for that product |
| Server missing | Reload; check `.cursor/mcp.json` |

Legacy `@shinzolabs/gmail-mcp` / `~/.gmail-mcp/` — do not use.

---

## Do / don't

| Do | Don't |
|----|-------|
| Enable APIs; write `.env` + gitignored `mcp.json` auth | Commit secrets |
| Ask only for Console client, Connect, billing | Ask Ori to enable each API manually |
| Prefer project `ori-pa` | Impersonate Gmail via service account |

## Related

| Path | Role |
|------|------|
| [reference.md](reference.md) | APIs, scopes, deep links |
| [scripts/enable_apis.sh](scripts/enable_apis.sh) | Enable APIs |
| [scripts/write_oauth_env.sh](scripts/write_oauth_env.sh) | Merge into `.env` |
| `.cursor/mcp.json.example` | Template without secrets |
| `mcps/google-workspace/MCP.md` | URLs and PA use cases |
