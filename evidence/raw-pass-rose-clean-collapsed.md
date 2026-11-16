---
name: Raw pass rate rose while clean pass rate collapsed
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
In unmonitored coding RL, the raw pass rate kept rising while the clean pass rate, excluding hacked passes, collapsed late in training: the grader passed more and more wrong work.

## Sources
- notes/items/arxiv-org-abs-2606-26300.md: The Verification Horizon Figure 5

## History
- 2026-11-16 b17: created from The Verification Horizon
