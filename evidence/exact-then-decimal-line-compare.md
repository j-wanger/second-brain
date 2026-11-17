---
name: Compare output lines exactly, then per token as Decimal
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Compare program output line by line: an exact match first, then a Decimal comparison of each token, since a float closeness check treats 5e16 and 5e16+1 as equal.

## Sources
- notes/items/gh-livecodebench-livecodebench.md: LiveCodeBench testing_util.py, an edited APPS checker; the comment names np.isclose

## History
- 2026-11-17 b77: created from LiveCodeBench
