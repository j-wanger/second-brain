---
name: Model-check the reward-relevant phases of an eval run
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Write a finite model of only the reward-relevant lifecycle phases and check it for safety, non-vacuity (an honest path exists) and a counterexample per isolation switch.

## Sources
- notes/items/arxiv-org-abs-2609-11028.md: sec 4.2, TLA+ checked by TLC; heavy, part of 34k lines on top of a benchmark framework (the note's count)

## History
- 2026-11-16 b18: created from BenchShield
