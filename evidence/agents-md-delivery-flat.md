---
name: Delivering a repo's context file left pass rates flat
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Across no file, always-on and on-request delivery of a repository's AGENTS.md, pass rates were 53.3, 55.6, 55.6% for one agent and 58.8, 56.9, 52.9% for another; it never flipped a near-miss to a pass in a 36-cell probe.

## Sources
- notes/items/arxiv-org-abs-2607-27250.md: 15-17 tasks, 3 runs per strategy; minimum detectable effect over 30 points; generic style guidance, task-specific context untested
- sources/repos/codeprakhar25__context-files-coding-agents.md: the paper's code and data: permutation p = 1.000 for one agent, equivalence bounds of 10 and 15 points; in the probe, context was read and rated useful but on one task pass fell from 2/3 to 0/3

## History
- 2026-11-16 b30: created from the two-agent context-file ablation
- 2026-11-17 b119: Sources line from the context-files-coding-agents repo study; statement unchanged
