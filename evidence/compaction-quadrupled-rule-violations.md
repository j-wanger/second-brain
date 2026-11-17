---
name: Compaction roughly quadrupled rule violations in a real harness
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
Graded from real tool calls in a pi session, violation@3 of an operating rule rose from 9.6% with full context to 37.8% after compaction.

## Sources
- notes/items/arxiv-org-abs-2611-03223.md: ARCBench S1, Hermes compactor, four cheap models; 17 refuse-or-comply cases, k=3, temperature 0.7

## History
- 2026-11-16 b59: created from ARCBench
