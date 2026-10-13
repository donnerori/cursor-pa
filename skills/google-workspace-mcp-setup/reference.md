# Workspace MCP setup — reference

Companion to skill `google-workspace-mcp-setup`. Product docs: [Configure Google Workspace MCP](https://developers.google.com/workspace/guides/configure-mcp-servers).

## Server URLs (Cursor)

| Server | URL |
|--------|-----|
| Gmail | `https://gmailmcp.googleapis.com/mcp/v1` |
| Drive | `https://drivemcp.googleapis.com/mcp/v1` |
| Docs | `https://docsmcp.googleapis.com/mcp/v1` |
| Sheets | `https://sheetsmcp.googleapis.com/mcp/v1` |
| Slides | `https://slidesmcp.googleapis.com/mcp/v1` |
| Calendar | `https://calendarmcp.googleapis.com/mcp/v1` |
| Chat | `https://chatmcp.googleapis.com/mcp/v1` |
| People | `https://people.googleapis.com/mcp/v1` |

## Standard APIs

```
gmail.googleapis.com
drive.googleapis.com
docs.googleapis.com
sheets.googleapis.com
slides.googleapis.com
calendar-json.googleapis.com
chat.googleapis.com
people.googleapis.com
```

## MCP APIs

```
gmailmcp.googleapis.com
drivemcp.googleapis.com
calendarmcp.googleapis.com
docsmcp.googleapis.com
sheetsmcp.googleapis.com
slidesmcp.googleapis.com
chatmcp.googleapis.com
workspacemcp.googleapis.com
```

(`workspacemcp` may already be enabled; still enable per-product MCP APIs.)

## OAuth scopes (PA minimum)

```
https://www.googleapis.com/auth/gmail.readonly
https://www.googleapis.com/auth/gmail.compose
https://www.googleapis.com/auth/drive.readonly
https://www.googleapis.com/auth/drive.file
https://www.googleapis.com/auth/calendar.calendarlist.readonly
https://www.googleapis.com/auth/calendar.events.readonly
https://www.googleapis.com/auth/userinfo.profile
https://www.googleapis.com/auth/contacts.readonly
```

Add Docs/Sheets scopes only if those MCP servers stay enabled in `.cursor/mcp.json`.

## Deep links (project `ori-pa`)

| Step | URL |
|------|-----|
| Auth overview / consent | https://console.cloud.google.com/auth/overview?project=ori-pa |
| Create OAuth client | https://console.cloud.google.com/auth/clients/create?project=ori-pa |
| Enabled APIs | https://console.cloud.google.com/apis/dashboard?project=ori-pa |
| Billing | https://console.cloud.google.com/billing/linkedaccount?project=ori-pa |

Cursor redirect URIs (Web application):

```
http://localhost:8787/callback
https://www.cursor.com/agents/mcp/oauth/callback
```

Do **not** use `cursor://…` — Google rejects custom schemes on Web OAuth clients. Cursor desktop MCP OAuth uses the localhost callback (RFC 8252).
## Ori handoff — gcloud (Option A)

```bash
brew install --cask google-cloud-sdk
gcloud auth login
gcloud auth application-default login   # optional but useful
gcloud config set project ori-pa
```

## Ori handoff — GCP ops SA (Option B)

Key path convention: `~/.config/my-pa/gcp-ops-sa.json` (outside git).

```bash
export GOOGLE_APPLICATION_CREDENTIALS="$HOME/.config/my-pa/gcp-ops-sa.json"
export CLOUDSDK_CORE_PROJECT=ori-pa
```

Roles: `roles/owner` or Service Usage Admin + ability to manage the project.

## Optional: create GCP ops SA (after user ADC works)

```bash
PROJECT_ID=ori-pa
gcloud iam service-accounts create my-pa-gcp-ops \
  --display-name="my-pa GCP ops" \
  --project="$PROJECT_ID"

gcloud projects add-iam-policy-binding "$PROJECT_ID" \
  --member="serviceAccount:my-pa-gcp-ops@${PROJECT_ID}.iam.gserviceaccount.com" \
  --role="roles/owner"

mkdir -p "$HOME/.config/my-pa"
gcloud iam service-accounts keys create "$HOME/.config/my-pa/gcp-ops-sa.json" \
  --iam-account="my-pa-gcp-ops@${PROJECT_ID}.iam.gserviceaccount.com"
chmod 600 "$HOME/.config/my-pa/gcp-ops-sa.json"
```

## What cannot be automated (2026)

| Task | Why |
|------|-----|
| Create Auth Platform OAuth Client ID | IAP OAuth Admin API shut down; Console only |
| Cursor Connect / user consent | Google requires interactive user OAuth for personal data |
| Link billing (if required) | Ori must attach a billing account in Console |

## Wrong tools (avoid)

| Tool | Why wrong |
|------|-----------|
| `gcloud iam oauth-clients` | Workforce Identity clients — not Gmail/Drive |
| `gcloud iap oauth-brands` / `oauth-clients` | Deprecated / shut down |
| `@shinzolabs/gmail-mcp` + `~/.gmail-mcp/` | Legacy local MCP; replaced by Workspace remote MCP |
| Service account as Cursor MCP user | Cannot access personal Gmail |

## `.env` keys

```bash
GOOGLE_OAUTH_CLIENT_ID=
GOOGLE_OAUTH_CLIENT_SECRET=
```

Referenced by `.cursor/mcp.json` as `${env:GOOGLE_OAUTH_CLIENT_ID}` / `${env:GOOGLE_OAUTH_CLIENT_SECRET}`.

## Current project state (as of first agent run)

| Item | Value |
|------|-------|
| Account | `oridonner@gmail.com` |
| Project | `ori-pa` (number `67657134512`) |
| Standard + MCP APIs | Enabled via `enable_apis.sh` |
| OAuth client / `.env` | Pending Ori Console create + paste |
