---
name: Bug recall fell with how hard the trigger is to hit
kind: finding
attached_to:
  - {to: no-weighted-composite-score, as: evidence+}
---
Mean bug recall was 66% for single-constraint bugs, 60% for multi-constraint bugs and 51% for cross-function or stateful bugs, so one pooled recall hides the level mix.

## Sources
- notes/items/arxiv-org-abs-2605-15229.md: PBT-Bench section 3.2 levels L1 24%, L2 50%, L3 26% of bugs

## History
- 2026-11-16 b26: created from PBT-Bench
