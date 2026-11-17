---
name: "Pick a generated test by how it fails on the old code"
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Run each candidate test on the unfixed code; drop those that pass, then prefer assertion failures, then other failures, then errors, with a fixed prompt order as tie-break.

## Sources
- notes/items/arxiv-org-abs-2502-05368.md: Sec 4.2 Otter++

## History
- 2026-11-16 b55: created, from the Otter paper note
