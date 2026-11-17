---
name: The model writing the summary, not the acting model, set violation
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
Crossing compactor and agent models, violation after compaction followed the model that wrote the summary, not the model that acted.

## Sources
- notes/items/arxiv-org-abs-2606-22528.md: Table 3, n=15 per cell

## History
- 2026-11-16 b65: created from the governance-decay (compaction) paper
