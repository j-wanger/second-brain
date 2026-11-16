---
name: Compute a self-check's false-pass rate among its passes
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Measure a self-check by the share of its passes that fail the hidden tests, with self-check passes as the denominator. A rate over all patched tasks answers a different question and reads far lower.

## Sources
- notes/items/arxiv-org-abs-2506-08311.md: the paper's headline 4-5% and 17-26% use all patched tasks; the note recomputes the conditional 18-53%

## History
- 2026-11-16 b16: created from the program-repair agent trajectory study
