---
name: Skip unchanged re-reads and send changed files as diffs
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Cache file reads by path and modification time. Warn, not deny, an unchanged re-read, since a deny breaks edits needing a prior read; return a changed file as a diff of at most 40 lines; clear the cache on compaction.

## Sources
- sources/repos/Bande-a-Bonnot__Boucle-framework.md: tools/read-once hook.sh and compact.sh; entries expire after 1200 s; unmeasured

## History
- 2026-11-17 b89: created from the Boucle repo note
