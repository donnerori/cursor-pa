# Run local MCP servers from one folder, in Docker

Cursor does not start Docker. Each environment file has a `command`, and Cursor runs that program on the host when the window opens. The programs are scattered today, and the environment files point at whatever repo happened to grow them.

## Where things live now

`users/<user>/envs/<env>/mcp.json` is only the choice: which servers start for that person and environment. The Mac login picks the user. A project with no `.cursor/env` gets `personal`. A line like `eti/shlosha-bonim` pins someone else's environment, which is how Ori can develop Eti's projects from this Mac without loading her servers into his own windows.

The programs themselves are not in that file.

| Server | Started today by | Lives in |
|---|---|---|
| gmail | `mcp-servers/gmail/run.sh` | `@shinzolabs/gmail-mcp` installed in `gmail/`; OAuth files in that folder. `~/.gmail-mcp` still used by vat-collector scripts |
| sumit | `vat-collector/mcps/sumit/run.sh` | walks up to `vat-collector/.env` and `vat-collector/vendor/sumit-mcp` |
| whatsapp | `vat-collector/mcps/whatsapp/run.sh` | same walk, then `uv run python`. A Docker container, `whatsapp-bridge`, must already be up on port 8180. Cursor does not start that container |
| outlook-graph | `mcp-servers/outlook/run.sh` | ori tandemg, `status: inactive`. Microsoft credentials sit in `outlook/.env` |
| priority | `python3` on `priority-agent/tools/priority_mcp_proxy.py` | `priority-agent/.cursor/mcp.json`, using `${workspaceFolder}` and that repo's `.env` (`PRIORITY_PAT`). Not wired into `users/eti/envs/shlosha-bonim` yet |

Drive, Calendar, Docs, Sheets, and People are Google URLs. There is no local process. They stay URL entries in the environment file.

Sumit and WhatsApp cannot be moved by copying `run.sh`. Both scripts find the repo by walking up from their own path. A new folder needs its own `.env` and its own vendor checkout.

## Target

One directory next to `users/`, one folder per local server:

```
mcp/gmail
mcp/sumit
mcp/whatsapp
mcp/outlook
mcp/priority
```

Each folder holds the program, its vendor checkout, and its own `.env`. Secrets do not get copied into every environment file, and they do not sit in `vat-collector` or `priority-agent` just because that repo was open when the server was first added.

The environment file only points at the new command. `users/ori/envs/personal/mcp.json` starts Gmail, Sumit, and WhatsApp. `users/ori/envs/tandemg/mcp.json` starts Outlook. `users/eti/envs/shlosha-bonim/mcp.json` starts Priority. Ori and Eti do not share a server list.

Cursor still launches a `command`. That command should be the thing that talks to a container, not `npx`, `node`, or `python3` on the host. For WhatsApp the bridge container already exists; the stdio process should join that setup instead of running through `uv` on the host. Google URL servers are unchanged.

After a server moves, delete the old project entry so the window does not start it twice (`vat-collector` no longer has a project `mcp.json`; `priority-agent/.cursor/mcp.json` still does).

## Work

- [ ] Add `mcp/gmail`, `mcp/sumit`, `mcp/whatsapp`, `mcp/outlook`, and `mcp/priority`, each with its own `.env` and a Docker-backed command.
- [ ] Point ori personal at Gmail, Sumit, and WhatsApp. Point ori tandemg at Outlook. Point eti shlosha-bonim at Priority, and set Priority Agent's `.cursor/env` to `eti/shlosha-bonim`.
- [ ] Remove `priority-agent/.cursor/mcp.json` once the environment entry is the one Cursor starts.
- [ ] Leave Drive, Calendar, Docs, Sheets, and People as URL servers.
