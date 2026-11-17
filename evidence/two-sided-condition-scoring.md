---
name: Credit each direction of a condition separately
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Score a conditional two-sided: one targeted mutant forces it true and one forces it false, and each direction killed earns half, so a test that checks only one side cannot look complete; also empty catches and remove throws.

## Sources
- notes/items/arxiv-org-abs-2610-32548.md: ObligBench control-flow adequacy, section 4.4

## History
- 2026-11-16 b56: created from ObligBench
