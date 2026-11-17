---
name: Simulation code shielded hidden-test-passing candidates from pruning
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
In an interactive code-generation study's oracle mode, the pruning code never removed a candidate that passed the hidden validation tests, so grading data protected correct code from wrong answers.

## Sources
- notes/items/arxiv-org-abs-2404-10100.md: read in code by the note, not run; whether the paper's runs used it is unverified

## History
- 2026-11-16 b49: created from TiCoder
