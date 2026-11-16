---
name: Repeated runs on few tasks were about 40 effective samples, not 712
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
Repeated runs of the same tasks correlated within task (intraclass correlation 0.37 to 0.55), so 712 runs per arm carried about 40 effective tasks; the task, not the run, is the sampling unit.

## Sources
- notes/items/arxiv-org-abs-2607-12161.md: Section 5; 103 tasks, 2,848 analyzed runs

## History
- 2026-11-16 b18: created from Token Reduction Is Not Cost Reduction
