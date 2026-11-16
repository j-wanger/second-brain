---
name: Delivering a repo's context file left pass rates flat
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Across no file, always-on and on-request delivery of a repository's AGENTS.md, pass rates were 53.3, 55.6, 55.6% for one agent and 58.8, 56.9, 52.9% for another; it never flipped a near-miss to a pass in a 36-cell probe.

## Sources
- notes/items/arxiv-org-abs-2607-27250.md: 15-17 tasks, 3 runs per strategy; minimum detectable effect over 30 points; generic style guidance, task-specific context untested

## History
- 2026-11-16 b30: created from the two-agent context-file ablation
