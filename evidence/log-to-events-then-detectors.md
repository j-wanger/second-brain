---
name: Map a log to ordered events, then run thresholded defect detectors
kind: technique
attached_to:
  - {to: score-process-from-the-log, as: technique}
---
Map each agent log by code into ordered events with dependency links, then score each defect from counts, similarity or the dependency graph; a finding fires past a threshold unless an exemption applies, such as a rerun after an edit.

## Sources
- notes/items/arxiv-org-abs-2605-20251.md: ProcCtrlBench Sections 3.2-3.3 and Appendix A; exemptions also cover persistent rule text and memory

## History
- 2026-11-17 b76: created from ProcCtrlBench
