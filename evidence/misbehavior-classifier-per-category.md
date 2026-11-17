---
name: Build a misbehavior taxonomy from disliked runs, one classifier per category
kind: technique
attached_to:
  - {to: error-analysis-before-evaluators, as: technique}
---
Build the misbehavior taxonomy bottom-up from trajectories users rated down, then give each category its own few-shot binary model classifier using real complaints, accepted only above an 80% precision bar.

## Sources
- notes/items/arxiv-org-abs-2602-17037.md: Wink sections 2.1-2.2

## History
- 2026-11-16 b50: created from Wink
