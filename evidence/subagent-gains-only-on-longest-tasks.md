---
name: Parallel sub-agents gained only on the longest tasks
kind: finding
attached_to:
  - {to: fan-out-only-for-separable-work, as: evidence+}
  - {to: single-writer-agents, as: evidence-}
---
Against the same agents forced sequential, self-spawned parallel sub-agents gained only on the longest tasks, by up to 14.3 points; bounded tasks lost.

## Sources
- notes/items/arxiv-org-abs-2610-10263.md: one run per cell, so per-benchmark gains are single runs

## History
- 2026-11-16 b43: created from the dynamic-concurrency study
- 2026-11-18 f-assess: attached to single-writer-agents as evidence- (assessment item 6): parallel sub-agents writing in one shared workspace gained on the longest tasks, a condition where several writers paid off
