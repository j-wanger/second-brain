---
name: Offered a single tool, a model still answered in text
kind: finding
attached_to:
  - {to: durable-writes-run-by-the-harness, as: evidence+}
---
Narrowing the choice to one tool did not make the model act: all six failures were one small model answering in text instead of calling the single tool offered; the runner never forced tool choice.

## Sources
- notes/items/arxiv-org-abs-2606-06284.md: results/task_metrics_main.csv, Claude 3.5 Haiku; that forcing would fix it is the note's inference

## History
- 2026-11-17 b84: created from the causal minimal tool filtering paper
