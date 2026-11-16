---
name: Most patches refined to pass a generated test still failed gold
kind: finding
attached_to:
  - {to: refine-to-green-overfits, as: evidence+}
---
Refinement turned 22 of 220 failing Claude instances green on the generated test; 14 of those 22 (63.6%) still failed gold. Overall overfitting rose to 25.5%; apparent gain was 8, net gain +5 of 449.

## Sources
- notes/items/arxiv-org-abs-2511-16858.md: Tables 1-2; net gain smaller because 2 resolved instances became unresolved and 1 was already resolved; 22 instances per cell, no intervals

## History
- 2026-11-16 b13: created from the SWE-bench test-overfitting study
