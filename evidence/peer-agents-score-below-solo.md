---
name: Peer coding agents scored about half their solo rate
kind: finding
attached_to:
  - {to: single-writer-agents, as: evidence+}
---
Leading models scored about 25% when two agents split overlapping features, about half their solo rate. With 2, 3 and 4 agents, success fell from 68.6% to 46.5% to 30.0%.

## Sources
- notes/items/arxiv-org-abs-2601-13295.md: CooperBench sections 4-6, 652 tasks; the gap was largest at middle difficulty; the agent-count sweep used 46 tasks only
- notes/items/gh-cooperbench-cooperbench.md: the repo README restates the headline: two cooperating agents score about half of one agent on the same workload
- sources/repos/cooperbench__CooperBench.md: the deeper repo study: README restates about 25% for two cooperating agents, roughly half of one agent on both tasks; sample and setup not stated in the repo

## History
- 2026-11-16 b13: created from CooperBench
- 2026-11-16 b27: Sources line from the CooperBench repo
- 2026-11-17 b120: Sources line from the CooperBench repo study; statement unchanged
