---
name: Replaying recorded actions reproduced final state
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A replay tool that rebuilt each base commit and re-checked every recorded action reproduced final hashes for all 15 changed arms and tool outputs for 75 of 76.

## Sources
- notes/items/arxiv-org-abs-2610-35992.md: replay of the main study

## History
- 2026-11-16 b19: created from the guidance-timing audit
