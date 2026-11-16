---
name: A significance gate still deletes safeguards that cost success
kind: finding
attached_to:
  - {to: gates-erode-redundant-safeguards, as: evidence+}
---
Significance does not stop selection: when a safeguard costs success, the paired gate deletes it, and larger batches delete cheaper ones (predicted break cost 0.20, 0.09, 0.03 for batches of 20, 40, 120).

## Sources
- notes/items/arxiv-org-abs-2610-38392.md: Sec. 4.4; predicted by a gate simulator whose main-claim predictions held 7 of 14

## History
- 2026-11-16 b19: created from the safeguard-erosion study
