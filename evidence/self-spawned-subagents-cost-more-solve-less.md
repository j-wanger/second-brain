---
name: Self-spawned parallel sub-agents cost more and solved fewer bounded tasks
kind: finding
attached_to:
  - {to: fan-out-only-for-separable-work, as: evidence+}
---
Letting three coding agents spawn parallel sub-agents used 1.41 to 3.31 times the tokens and raised runtime in 14 of 15 agent-benchmark pairs; on bounded SWE-bench Verified tasks one agent fell from 83% to 59% resolved.

## Sources
- notes/items/arxiv-org-abs-2610-10263.md: 354 tasks, five benchmarks, one run per cell; pooled declines significant (exact McNemar, Holm) for two of three agents only

## History
- 2026-11-16 b43: created from the dynamic-concurrency study
