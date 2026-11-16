---
name: Every agent loop tested broke units it had already passed
kind: finding
attached_to:
  - {to: score-final-state, as: evidence+}
---
Across 112 dependency-graph tasks, the best setup resolved 25.0% and every loop tested showed regressions of units it had passed; one agent wrote 28 tests per task yet regressed at 7.11%, another at 4.83%.

## Sources
- notes/items/arxiv-org-abs-2608-00267.md: LoopsBench Table 3; regressions are counted with no re-run, so flaky tests inflate them (inferred from code); the loop comparison mixes models

## History
- 2026-11-16 b13: created from LoopsBench
