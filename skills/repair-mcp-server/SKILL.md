---
name: repair-mcp-server
description: >-
  Fixes an MCP server the watch marked fail. Use when a sanity check failed
  and the person wants that server repaired. Does not search, install, or
  sign in.
---

# Repair an MCP server

Read `/Users/ori/Documents/cursor-pa-harness/var/mcp-watch/latest.json`. Repair a server whose status is `fail`. Leave `ok` alone.

`auth` is a sign-in. Ask the person to sign in. Do not write a token into a file, and do not print a secret from `.env` or the keychain.

Read that server's `run.sh` and `README.md` under `/Users/ori/Documents/cursor-pa-tools/<id>/`. Fix the check that failed: a missing command file, a script that is not executable, a syntax error, or a remote URL that does not match the README.

Run `/Users/ori/Documents/cursor-pa-harness/scripts/mcp-watch.py` again. Show that server's new row. A row that is still `fail` stays failed. Say what is still wrong.

Installing a new server is `install-mcp-server`. This skill does not add one and does not remove one.
