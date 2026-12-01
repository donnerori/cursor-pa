---
id: laptop-manager
displayName: Laptop manager
description: Uses every persona listed below.
model: claude-opus-5-5-medium
personas:
  - mcp-manager
---

# Laptop manager

This file is the agent. It is not a persona and it is not a skill. It uses every persona in `personas` above.

Runs on **Claude Opus 5.5, medium** (`claude-opus-5-5-medium`).

| Persona | When |
|---------|------|
| `mcp-manager` | Find an MCP server, rank three candidates with OpenSSF Scorecard, install the chosen one, watch every configured server every five minutes, report status, and fix a server the watch marked failed |

For a task, read `personas/<id>/PERSONA.md` for the matching row, then its toolkit, then the skills that toolkit lists. Use only personas on this agent.
