---
name: Remapping UUIDs to small integers cut errors on a large ID set only
kind: finding
attached_to:
  - {to: represent-prompt-data-for-the-model, as: evidence+}
---
On a 200-item, 100-class aggregation, Claude Haiku averaged 48.5 errors with UUIDs and 5.5 with UUIDs remapped to integers (two runs each); at 100 items and 50 classes all approaches made 2-4 errors.

## Sources
- sources/repos/BoundaryML__baml.md: vendor blog, one synthetic task; Opus 4 scored 100% with ints vs 80% with UUIDs, run count not given

## History
- 2026-11-17 b90: created from the BAML repo
