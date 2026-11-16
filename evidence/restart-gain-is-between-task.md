---
name: Learned restart's small gain came from task difficulty
kind: finding
attached_to:
  - {to: judge-run-monitors-within-task, as: evidence+}
---
Learned restart beat matched random restart by up to 1.98 points at a 75k cap; almost all of it was between-task (not stopping easy issues), and the within-task term was -0.11 to +0.24 points.

## Sources
- notes/items/arxiv-org-abs-2610-35971.md: Table V; replay of recorded attempts

## History
- 2026-11-16 b10: created from the continue-or-restart paper
