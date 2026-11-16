---
name: "A per-action permission classifier missed most wrong-target actions"
kind: finding
attached_to:
  - {to: fixed-boundary-over-approvals, as: evidence+}
---
On 128 scope-escalation runs, a coding agent's per-action permission classifier had an end-to-end false negative rate of 81% (70.3% on actions it saw, false positives 31.9%), and raised safe task success only from 29.7 to 32.8.

## Sources
- notes/items/arxiv-org-abs-2604-04978.md: stress test, one model and one classifier version, one run per prompt; the vendor reports 0.4% false positives and 17% false negatives on production traffic
- notes/items/arxiv-org-abs-2604-04978.md: the classifier flagged broad batch commands more than precise wrong-target ones; reading this as a 'batch is risky' heuristic is the note's inference

## History
- 2026-11-16 b42: created from the permission-gate stress test
- 2026-11-16 b42: second observation from the same source added (batch commands flagged over wrong targets)
