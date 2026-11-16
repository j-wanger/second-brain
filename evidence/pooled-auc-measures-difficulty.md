---
name: A task-difficulty proxy scores high pooled and at chance within task
aliases: [task-rate oracle]
kind: finding
attached_to:
  - {to: judge-run-monitors-within-task, as: evidence+}
---
A task-rate oracle reached pooled AUC 0.966 but within-task AUC 0.500 at 5k tokens; issue-text counts gave 0.577 pooled and 0.497 within-task.

## Sources
- notes/items/arxiv-org-abs-2610-35971.md: Fig. 2; open-weight models, Python SWE-bench-style tasks

## History
- 2026-11-16 b10: created from the continue-or-restart paper
