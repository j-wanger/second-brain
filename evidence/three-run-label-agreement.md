---
name: "Keep a model-extracted label only if three runs agree"
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
When a model extracts ground-truth labels, run the extraction three times and keep an item only if all three runs agree.

## Sources
- notes/items/arxiv-org-abs-2509-01494.md: Sec 3.1 change-actions

## History
- 2026-11-16 b55: created, from the SWR-Bench paper note
