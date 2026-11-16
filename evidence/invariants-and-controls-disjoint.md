---
name: Oracle invariants and known-answer controls caught different defects
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
  - {to: measure-checker-on-a-panel, as: evidence+}
---
On injected oracle defects, always-pass and database-blind oracles passed every invariant and only known-answer controls caught them; a module-level cache was caught only by the order check. Together they caught 54 of 57 combinations.

## Sources
- notes/items/arxiv-org-abs-2610-16067.md: section 4.1; 21 variants on three targets, the author's own injected faults, so not a general detection rate

## History
- 2026-11-16 b18: created from When Agent Evaluation Becomes Unreliable
