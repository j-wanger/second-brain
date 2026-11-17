---
name: Long unconsolidated chains and unused steps tracked task failure
kind: finding
attached_to:
  - {to: score-process-from-the-log, as: evidence+}
---
Among 11 process defects scored from coding-agent logs, Long Chain (growth without consolidation) and Dead Step (a result nothing later uses) correlated most with task failure.

## Sources
- notes/items/arxiv-org-abs-2605-20251.md: ProcCtrlBench Section 4

## History
- 2026-11-17 b76: created from ProcCtrlBench
