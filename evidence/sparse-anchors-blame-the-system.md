---
name: Too few or too rarely sampled anchors blamed judge drift on the system
kind: finding
attached_to:
  - {to: anchors-separate-judge-drift, as: evidence-}
---
With under-provisioned anchors (k=50, sampled at rate 1/20), 48-50 of 60 judge drifts were blamed on the system; anchors must be sampled often enough to out-run the main monitor.

## Sources
- notes/items/arxiv-org-abs-2606-15474.md: Section 5, replayed cached scores

## History
- 2026-11-17 b76: created from the judge-drift attribution paper
