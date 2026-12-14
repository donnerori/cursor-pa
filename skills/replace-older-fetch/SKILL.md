---
name: replace-older-fetch
description: >-
  After a fresh fetch of transactions lands in etl/raw/fetched/<source>,
  checks the new file and then deletes the older fetch of the same source,
  account or card, and period. Use right after any fetch that writes a
  transactions dump (fetch-transactions or a later source). Never deletes before the new file is verified, and never
  touches etl/raw/artifacts.
---

# Replace an older fetch

Ori prefers an older dump to no dump. The older file goes only after the new one is saved and checked. When any check fails, nothing is deleted.

## A fetch is a snapshot, not a continuation

A fetch asks for everything from `startDate` to now. The next fetch does not continue where the last one stopped. It returns the whole window again, with newer rows added, pending rows posted, and some rows changed or gone. A new file with the same window or a wider one therefore holds everything the older file had, and the older file can go. A new file with a later `startDate` does not, so the older file stays.

## Scope

Any transactions dump under `etl/raw/fetched/<source>/`. Today that is `etl/raw/fetched/open-banking/<YYYY-MM>/banks/**` and `credits/**`. The same steps apply to any source added later. Not `etl/raw/artifacts/`, not another period, not another account or card, not `legacy-runs/`, not a file that is not a transactions dump (a tag list, a log, a reading).

The older version of a file is another dump from the **same source**, with the **same `concept`** (account or card) and the **same period** (`month`), and an earlier `fetchedAt`. A card with two dumps in `2026-12` has one older version. A card in `2026-11` is another period and stays.

## Order

For open-banking dumps, `cursor-pa-tools/israeli-bank/save-dump.mjs` does steps 2 to 5 (see `fetch-transactions`). The steps below are what it checks, and what to do by hand for a source that has no script.

1. Fetch with the source's fetch skill (`fetch-transactions`, or the later one). A failed or partial fetch ends this skill. Keep everything and say what failed.
2. Save the new file next to the old one as `transactions-<YYYY-MM-DD>.json` (the fetch date). The wrapper carries `fetchedAt`, `concept`, `month`, and `startDate` (the `startDate` passed to the tool). Never overwrite the older file to write the new one.
3. Check each new file:
   - it parses as JSON, and `txns` is a list;
   - its `concept` and account or card number match the older file;
   - it loses nothing the older file had: its `startDate` is on or before the older file's `startDate` (or the first day of the month when the older file has none), and every older row appears in it, matched on the date (day), `chargedAmount`, and `description`. Two kinds of older row may be missing: a `status: pending` row (it posts later with a new identifier), and a Discount temporary hold (`חיוב זמני למפתח מזומן`), which the bank replaces when it settles. Any other missing row means keep the older file and list the rows;
   - for a bank account or card, `balance` is present when the older file had one. When the person says to delete anyway, a lost balance is theirs to waive. Do not waive it on your own.
4. For each new file that passes, delete the older file of the same source, `concept`, and period. Delete exact paths, never a glob. Do not delete a file that fails a check. Tell the person which check failed.
5. Update that source's `about.md` manifest: add a row for the new file (size, sha256, origin, empty `Indexed by`), and remove the row of each deleted file. Update the file count in the description.
6. Tell the person which files you deleted and which you kept, and the reason for each kept one.

## Lineage

A file in `etl/indexed/` or a report's `enriched.json` may list a deleted file in `inputs:` (path and sha256). That record is stale after the delete. Do not edit it. Say which records name the deleted path, and leave the re-index to `data-indexer`. Run `python3 etl/check.py` from `cursor-pa-data` to see broken `inputs:` entries.

## Do not

- Delete before the new file is on disk and checked.
- Delete when the fetch was partial, empty where the older file had rows, or for a shorter window.
- Delete an artifact, a PDF, or a file that is not a transactions dump.
- Merge two dumps into one. `merge-data` reads one file per account or card and period, so after this skill there is exactly one.
