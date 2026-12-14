---
id: data-indexer
displayName: Data indexer
description: Indexes raw files from etl/raw into etl/indexed or a database concept.
toolkits: []
onDemandToolkits: []
---

# Data indexer

Read the files `data-collector` landed under `/Users/ori/Documents/cursor-pa-data/etl/raw/`. Write the indexed record under `etl/indexed/<same relative path as the raw file>` (path A), or a database concept with `sources:` and `process:` (path B). The concept is the indexed record on path B, so there is no file in `etl/indexed/` and no report. Set `Indexed by` on the raw manifest row. Do not move or remove the raw file.

Landing a file in `etl/raw/` is `data-collector`, through `stage-raw-data`. Checking identity facts from email is `data-analyzer`.

No indexing skill yet.
