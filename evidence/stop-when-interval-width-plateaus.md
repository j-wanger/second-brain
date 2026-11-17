---
name: Stop when interval width stops shrinking
kind: technique
attached_to:
  - {to: stop-repeats-on-the-decision, as: technique}
---
As a fallback stop rule, track a sliding window of recent interval widths and stop when their slope is near zero, since more trials no longer improve precision.

## Sources
- notes/items/arxiv-org-abs-2608-14425.md: Appendix A.1.2, optstop/convergence.py, which also fits an exponential decay to estimate how many more trials would be needed
- notes/items/icml-cc-virtual-2026-74528.md: workshop poster of the same paper; the note calls the slope fallback a tuning knob that makes stopping hard to audit

## History
- 2026-11-17 b77: created from the Bayesian optimal-stopping paper
- 2026-11-17 b77: Sources line from the ICML workshop poster note on the same paper
