---
name: Label each tool by mutability and stage its state for replay
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Each eval datapoint carries its slice of state. Label tools settled (staged clock), current (frozen payload) or write (seeded, then read back), and grade writes on end state, not transcript text.

## Sources
- notes/items/arxiv-org-abs-2610-31972.md: Sec. 2.2; a call escaping the staged scope hits live state and shows only as an ordinary wrong answer

## History
- 2026-11-16 b19: created from the reproducible offline eval paper
