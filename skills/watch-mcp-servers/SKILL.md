---
name: watch-mcp-servers
description: >-
  Runs the MCP sanity watch every five minutes. Use when starting, stopping,
  or checking the watch. Does not repair a server.
---

# Watch MCP servers

The watch is the launchd job `com.cursor-pa.mcp-watch`. Every 300 seconds it runs `/Users/ori/Documents/cursor-pa-harness/scripts/mcp-watch.py` and writes `/Users/ori/Documents/cursor-pa-harness/var/mcp-watch/latest.json`.

The check does not start an MCP server. A local server must have its command file, and that file must be executable. A shell script must pass `bash -n`. A remote server gets one HTTP request. `401` and `403` are `auth`. A connection failure is `fail`.

Reading the report is `mcp-server-status`. Repairing a `fail` row is `repair-mcp-server`.

## Start

Copy `scripts/com.cursor-pa.mcp-watch.plist` to `~/Library/LaunchAgents/com.cursor-pa.mcp-watch.plist`, then:

```bash
launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/com.cursor-pa.mcp-watch.plist
```

`RunAtLoad` writes a report immediately. The next check is five minutes later.

## Stop

```bash
launchctl bootout gui/$(id -u)/com.cursor-pa.mcp-watch
```
