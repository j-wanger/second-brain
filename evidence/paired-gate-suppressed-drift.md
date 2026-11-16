---
name: A paired exact test stopped drift but rarely passed real gains
kind: finding
attached_to:
  - {to: gates-erode-redundant-safeguards, as: evidence+}
  - {to: small-gaps-need-intervals, as: evidence+}
---
A paired exact test accepted 0.04 of neutral deletions against about half for greedy acceptance, and 0 of 6 paired loops ended unprotected against 5 of 6 greedy; it passed a real +0.075 edit in only 8% of decisions.

## Sources
- notes/items/arxiv-org-abs-2610-38392.md: Sec. 4.3; conservative

## History
- 2026-11-16 b19: created from the safeguard-erosion study
