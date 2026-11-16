---
name: Test a trace metric with the agent fixed and with the task fixed
kind: technique
attached_to:
  - {to: judge-run-monitors-within-task, as: technique}
---
Compare resolved and failed runs two ways: fix the agent and compare across tasks, then fix the task and compare agents within it. Where the two disagree, the metric is confounded by difficulty.

## Sources
- notes/items/arxiv-org-abs-2604-02547.md: Algorithm 1; Mann-Whitney across tasks, Wilcoxon signed-rank within 416 contested tasks

## History
- 2026-11-16 b17: created from Beyond Resolution Rates
