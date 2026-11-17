---
name: "Confined attention-targeted bugs were harder for learned detectors and repair"
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Detectors trained on two learned mutators' bugs had a false-negative rate about 23 points higher on attention-targeted model-written bugs; a repair model fixed 28-29% of them against 36% and 49%.

## Sources
- notes/items/arxiv-org-abs-2310-02407.md: BugFarm RQ2-RQ3; measured against learned detectors and repair models, not test suites or test-writing agents

## History
- 2026-11-17 b69: created from BugFarm
