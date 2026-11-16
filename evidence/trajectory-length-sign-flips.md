---
name: Whether failed runs are longer depends on the comparison
kind: finding
attached_to:
  - {to: judge-run-monitors-within-task, as: evidence+}
---
Per agent across tasks, failed runs were 14-112% longer; within the same task, resolved runs were 10% longer and longer on 63% of tasks. A pooled length signal measured task difficulty.

## Sources
- notes/items/arxiv-org-abs-2604-02547.md: 9,374 SWE-bench Verified trajectories, section 4.2.1; one run per agent per task, observational

## History
- 2026-11-16 b17: created from Beyond Resolution Rates
