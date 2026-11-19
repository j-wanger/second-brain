---
name: The rule of three matches the exact zero-count bound above n=30
kind: finding
attached_to:
  - {to: zero-count-bounds-the-rate, as: evidence+}
---
Above n=30 the 3/n rule matches the exact one-sided 95% bound to the nearest percentage point; below 30 it overestimates slightly (n=10: exact 26%, rule 30%).

## Sources
- notes/items/doi-org-10-1001-jama-1983-03330370053031.md: Table 2 of the zero-numerators paper

## History
- 2026-11-16 b12: created from the zero-numerators paper
- 2026-11-19 b170: moved from small-gaps-need-intervals to zero-count-bounds-the-rate (consolidation): it measures how accurate the 3/n bound is, a finding about the zero-count-bounds-the-rate technique itself
