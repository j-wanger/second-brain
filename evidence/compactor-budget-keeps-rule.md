---
name: Selective compactors and small summary budgets dropped the rule
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
A first-in-first-out compactor lost the operating rule in every run; summary budgets of 750 tokens and up kept the rule, while 300 and 200 dropped it.

## Sources
- notes/items/arxiv-org-abs-2611-03223.md: ARCBench strategy and budget factors; 17 cases, k=3

## History
- 2026-11-16 b59: created from ARCBench
