---
name: Label each failed run's error type and repair to fit it
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Label each test run as pass, runtime error, wrong answer or time limit exceeded, and write a repair strategy fitted to that error type before the next attempt.

## Sources
- notes/items/arxiv-org-abs-2409-05001.md: Sec 3.3; per-type tailoring not isolated
- sources/repos/nju-websoft__PairCoder.md: pair_programming.py; the navigator writes what went wrong and fixed steps, then the driver edits, within max_coding_count 10

## History
- 2026-11-16 b49: created from PairCoder
- 2026-11-18 b144: Sources line from the PairCoder repo
