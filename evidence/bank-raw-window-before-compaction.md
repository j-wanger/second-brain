---
name: Bank the raw window before compaction, harvest later
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Before harness compaction, a hook writes the raw window since the last boundary to a content-addressed, secret-scanned segment file within its 3s deadline, before any other work; facts are harvested from it later, and links are re-injected after compaction.

## Sources
- sources/repos/garrytan__gbrain.md: docs/guides/checkpoint-compaction.md and src/core/context/corpus-segments.ts

## History
- 2026-11-17 b126: created from the gbrain repo study
