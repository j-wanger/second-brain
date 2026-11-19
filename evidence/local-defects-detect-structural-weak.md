---
name: Locally visible process defects were detected well, structural ones weakly
kind: finding
attached_to:
  - {to: score-process-from-the-log, as: mixed}
---
Log-based detectors found locally visible defects well (Duplicate Step F1 0.85, Ghost Context 0.85, Dead Step 0.82, Long Chain 0.81) but structural ones weakly (Weak Tool 0.53, Wrapper Workflow 0.59).

## Sources
- notes/items/arxiv-org-abs-2605-20251.md: Table 1, 80 eval cases; the table has a column-label mismatch, so exact numbers need caution

## History
- 2026-11-17 b76: created from ProcCtrlBench
- 2026-11-18 x: attached both for and against score-process-from-the-log; now one mixed attachment (owner ruling: mixed type)
