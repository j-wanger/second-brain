---
name: Strong systems' solved tasks nest inside each other
aliases: [nesting coefficient]
kind: finding
attached_to:
  - {to: failures-correlate-across-models, as: evidence+}
---
The share of a weaker frontier system's solves that a stronger one also solves had a median of 0.935, against 0.774 for random allocation at the same scores, so few items separate them and combining systems gains little.

## Sources
- notes/items/arxiv-org-abs-2609-17394.md: Sec. 3.2, p6_convergence.py

## History
- 2026-11-16 b7: created from the SWE-bench convergence audit
- 2026-11-19 b170: moved from small-gaps-need-intervals to failures-correlate-across-models (consolidation): nesting against random allocation at the same scores measures models solving and failing the same tasks beyond independence, the comparison failures-correlate-across-models names; it reports no score spread
