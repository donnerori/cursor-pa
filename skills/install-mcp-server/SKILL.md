---
name: install-mcp-server
description: >-
  Installs a chosen MCP server as its own directory under cursor-pa-tools and
  points the environment at it. Use after suggest-mcp-server and an explicit
  choice. Does not search.
---

# Install an MCP server

Run this only after `suggest-mcp-server` and an explicit choice of one of those three. The choice names the registry server and the version that was shown.

Root: `/Users/ori/Documents/cursor-pa-tools/<id>/`

`<id>` is the short server name, lowercase, with no namespace. `io.github.example/weather` becomes `weather`. If that directory already exists, stop and say so.

## Directory

Create `<id>/`. Put a Source section at the top of `<id>/README.md`. Link `server.repository.url` as a markdown URL. If `server.websiteUrl` is a different page, link that too. Add the same repository link on a new row in `/Users/ori/Documents/cursor-pa-tools/README.md`.

Pin the version from the registry record in the README.

A package install lives in `<id>/vendor/` or `<id>/node_modules/`. `run.sh` is the program Cursor starts. It uses the pinned version, sources `<id>/.env` when that file exists, and execs the server on stdio. A secret stays in `.env` or the macOS keychain. Leave it out of the README, the environment file, and git.

A remote server has no local process. The directory still gets the README and the source link. The environment entry uses the remote URL from the registry record.

## Environment

Add one entry to the environment that should start it. The Mac login and `personal` are the default. A project's `.cursor/env` names another one. The file is `/Users/ori/Documents/cursor-pa-harness/users/<user>/envs/<env>/mcp.json`.

A local server:

```json
"<id>": {
  "command": "/Users/ori/Documents/cursor-pa-tools/<id>/run.sh",
  "args": []
}
```

A remote server uses `url` and the headers the registry record lists. Leave the other servers in that file as they are. The project `.cursor/mcp.json` does not get a second copy.
