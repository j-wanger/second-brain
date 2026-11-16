---
name: A harness defect and a raw gate on model tests blocked correct programs
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
  - {to: measure-checker-on-a-panel, as: evidence+}
---
A harness defect failed every parametrized test, causing 282 of 323 invalid tests, found after the runs. A raw gate on model-written tests blocked a correct program in 14 of 15 units, 8 after rescoring, 2 with valid tests only.

## Sources
- notes/items/arxiv-org-abs-2610-28667.md: Table IV and scoring.py; the builder's program was correct in all 15 units

## History
- 2026-11-16 b27: created from the independent verifier study
