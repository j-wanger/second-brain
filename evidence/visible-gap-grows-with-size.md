---
name: The visible-to-hidden gap grew with project size
kind: finding
attached_to:
  - {to: refine-to-green-overfits, as: evidence+}
---
Every model saturated the visible suite; the 90th-percentile gap to hidden tests rose about 27-28 points per tenfold increase in reference size. Weaker models had larger gaps, and more search steps did not close it.

## Sources
- notes/items/arxiv-org-abs-2605-21384.md: SpecBench section 3, 30 tasks; the fit is weak (R² 0.21)

## History
- 2026-11-16 b13: created from SpecBench
