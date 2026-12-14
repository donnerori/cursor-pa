---
name: fetch-camscanner-data
description: >-
  Fetches documents from the CamScanner MCP and stages each download in
  etl/raw/artifacts/camscanner. Use when listing, searching, or downloading CamScanner
  scans. Does not write an OKF concept.
---

# Fetch CamScanner data

Source: [CamScanner MCP](https://www.camscanner.com/agent-docs/platforms/for-agents/mcp/).

The server is `camscanner` on Ori's personal environment. Cursor signs in through the browser the first time a tool is called. Do not paste a token, do not read a token, and do not write one into a file.

## Call

Use the tools that server lists. Search and the folder list come before a download. Show the matching documents and wait before a download, a move, or a cloud save, unless the person already named the document and the action.

A missing login is that browser sign-in. Do not invent a document, a folder, or a file. Do not move or delete a cloud document unless the person asked for that document.

## Land

Follow `stage-raw-data`. The download lands in `/Users/ori/Documents/cursor-pa-data/etl/raw/artifacts/camscanner/`. Office files keep the format CamScanner returned. An image document is the PDF or the JPG zip the tool returned.

This skill does not write a concept. Indexing the staged file into the OKF bundle is `data-indexer`.
