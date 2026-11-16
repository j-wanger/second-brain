---
name: A significance library's code did not match its names
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Read in code, one significance library's function named Bonferroni computes a Holm-style form without the running maximum, so adjusted values can be non-monotone, and its power helper's docstring and code disagree about the test.

## Sources
- notes/items/gh-kaleidophon-deep-significance.md: deepsig correction.py and sample_size.py, inferred from reading the code, not run; its bootstrap test also resamples paired arrays independently

## History
- 2026-11-16 b22: created from deep-significance
