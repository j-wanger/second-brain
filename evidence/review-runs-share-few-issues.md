---
name: "Five runs of one reviewer shared few found issues"
kind: finding
attached_to:
  - {to: rerun-one-checker-and-merge, as: evidence+}
---
Across five runs of one model reviewer on the same PRs, only 27 found issues were shared, so one run says little about what the reviewer finds.

## Sources
- notes/items/arxiv-org-abs-2509-01494.md: RQ3

## History
- 2026-11-16 b55: created, from the SWR-Bench paper note
- 2026-11-19 b170: moved from small-gaps-need-intervals to rerun-one-checker-and-merge (consolidation): reruns of one model reviewer found different issues, the rerun-one-checker-and-merge claim; it reports no score spread
