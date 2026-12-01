---
name: mcp-server-status
description: >-
  Reports the latest sanity status of the MCP servers the personal environment
  starts. Use when asked whether an MCP server is up, failing, or waiting on
  sign-in. Does not repair a server.
---

# MCP server status

Read `/Users/ori/Documents/cursor-pa-harness/var/mcp-watch/latest.json`.

The file is missing, or `checked_at` is older than ten minutes, when the watch is not running. Run `/Users/ori/Documents/cursor-pa-harness/scripts/mcp-watch.py` once, then read the file.

Show `checked_at`, the environment, and one row per server: id, kind, status, detail.

`ok` means the command file is present or the remote endpoint answered. `auth` means the endpoint answered and needs a sign-in. `fail` means the check did not pass. A failed server is repaired with `repair-mcp-server`. An `auth` row waits for the person to sign in.

This skill does not start a server and does not change one.
