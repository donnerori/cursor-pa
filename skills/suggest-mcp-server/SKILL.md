---
name: suggest-mcp-server
description: >-
  Searches the official MCP registry and returns the top three servers for a
  request, ranked by OpenSSF Scorecard. Use when choosing an MCP server to
  add. Does not install.
---

# Suggest an MCP server

Search only. Installing the chosen server is `install-mcp-server`.

## Search

Query the official registry. `search` needs at least three characters. `version=latest` keeps one record per server.

```bash
curl -fsS "https://registry.modelcontextprotocol.io/v0.1/servers?search=QUERY&version=latest"
```

Follow `metadata.nextCursor` with the same `search` and `version` until the matches are collected or thirty active servers are in hand. Keep a server whose official status is `active`. The registry orders by name. That order is not the rank.

Read `server.repository.url`, `server.name`, `server.title`, `server.description`, and `server.version`.

## Rank

Score each candidate whose repository is a public `github.com` repo:

```bash
curl -fsS "https://api.scorecard.dev/projects/github.com/OWNER/REPO"
```

Rank by the aggregate `score`, highest first. The score is 0–10. A `404` means the weekly scan has no result. Leave that candidate unscored and place it after every scored candidate. Do not invent a score, and do not treat a missing score as zero.

Take the first three after that sort. If the registry returned fewer than three active servers, show those.

## Show

For each of the three, show the rank, the title, the registry name, the version, the repository URL, the Scorecard score, and one line from the description. Wait for the person to choose one. Do not install from this skill.
