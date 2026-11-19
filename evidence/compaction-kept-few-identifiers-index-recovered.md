---
name: A compacted real session kept 1.8% of identifiers; a span index recovered them
kind: finding
attached_to:
  - {to: raw-value-summary-key, as: evidence+}
---
One real 868 KB session compacted 79:1 kept 1.8% of its identifiers; graph-based selection raised that only to 2.2%. A span index over the log retrieved deleted literals 40/40, about 2.8 KB per call.

## Sources
- sources/repos/icyaaaww__dsh-soul.md: RELEASE-1.5.md; one session; the index does nothing if the model does not choose to retrieve; no end-to-end multi-turn task measured

## History
- 2026-11-17 b132: created from the dsh-soul repository
- 2026-11-19 b169: moved from keep-loaded-context-small to raw-value-summary-key (consolidation): summary kept 1.8% of identifiers; a raw span index retrieved them
