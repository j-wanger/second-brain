---
name: A reference significance-test script had an inverted p-value
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Read in code, a paper's reference significance script counted the permutation p-value the wrong way (a clear win gives p near 1), mutated the caller's data in place, miscounted a McNemar cell, and mixed one- and two-sided tests.

## Sources
- notes/items/aclanthology-org-p18-1128.md: testSignificance.py, found by reading the code, none of it run

## History
- 2026-11-17 b76: created from the Hitchhiker's Guide to significance testing
