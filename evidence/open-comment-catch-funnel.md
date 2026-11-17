---
name: Score a reviewer by opened, commented, caught
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
Score each review run on three judge-free steps: did it open the bug's file, did it write about that file, did it catch the bug; this splits never looked from looked but missed.

## Sources
- notes/items/arxiv-org-abs-2610-13668.md: the note's reading of Section 4.5 as a metric

## History
- 2026-11-16 b65: created from the code review agent bug-detection benchmark
