---
name: Label each failed run's error type and repair to fit it
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Label each test run as pass, runtime error, wrong answer or time limit exceeded, and write a repair strategy fitted to that error type before the next attempt.

## Sources
- notes/items/arxiv-org-abs-2409-05001.md: Sec 3.3; per-type tailoring not isolated

## History
- 2026-11-16 b49: created from PairCoder
