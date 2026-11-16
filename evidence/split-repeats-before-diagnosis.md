---
name: Sort repeated runs into persistent, mixed and cost contrasts before diagnosis
kind: technique
attached_to:
  - {to: reflect-only-on-fixable-failures, as: technique}
---
Before the optimizer reads traces, split repeated runs of each task into persistent failures, mixed outcomes, and efficiency contrasts (all pass, cost differs).

## Sources
- notes/items/arxiv-org-abs-2611-02079.md: diagnosis input

## History
- 2026-11-16 b19: created from ParetoSaddler
