---
name: "A second model checks only the top retrieved fix, and rejection injects nothing"
kind: technique
attached_to:
  - {to: reading-is-a-stage, as: technique}
---
Scope retrieval of validated past repairs to the same repository, rank with a hybrid ranker, have a second relevance model check only the top candidate, and inject nothing if it rejects that candidate.

## Sources
- notes/items/neurips-cc-virtual-2026-169590.md: workshop poster abstract; whether a cheaper deterministic gate would do as well is not shown

## History
- 2026-11-16 b62: created, from a NeurIPS 2026 workshop poster
