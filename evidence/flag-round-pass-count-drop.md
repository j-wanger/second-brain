---
name: Flag any round whose pass count drops
kind: technique
attached_to:
  - {to: score-final-state, as: technique}
---
Log the test pass count after each round of a multi-round run and flag any round where it drops, a code-computed regression signal needing no model judge.

## Sources
- notes/items/arxiv-org-abs-2603-03823.md: the note's proposal from SWE-CI's zero-regression metric

## History
- 2026-11-16 b50: created from SWE-CI
