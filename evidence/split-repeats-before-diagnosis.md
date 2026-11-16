---
name: Sort repeated runs into persistent, mixed and cost contrasts before diagnosis
kind: technique
attached_to:
  - {to: reflect-only-on-fixable-failures, as: technique}
---
Before the optimizer reads traces, split repeated runs of each task into persistent failures, mixed outcomes, and efficiency contrasts (all pass, cost differs).

## Sources
- notes/items/arxiv-org-abs-2611-02079.md: diagnosis input
- notes/items/gh-quqxui-rsi-flow.md: deterministic diagnosis counts recurrence by distinct (source, task), tags each task-version repeated failure, single failure, mixed outcomes or inconclusive, and states recurrence does not prove a shared cause

## History
- 2026-11-16 b19: created from ParetoSaddler
- 2026-11-16 b23: Sources line from RSI-Flow; statement unchanged
