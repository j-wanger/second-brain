---
name: Try the cheap model first only when its pass rate beats the cost ratio
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
Run the cheap model first, check its output with a deterministic gate (tests, linter, type checker), and rerun on the expensive model on failure. This beats always-expensive only when the cheap pass rate exceeds c_L / c_H.

## Sources
- notes/items/arxiv-org-abs-2604-07494.md: Equation 1, derived not measured; about 20% for Haiku to Opus by the author's pricing; gate results proposed as router labels

## History
- 2026-11-16 b67: created from Triage
