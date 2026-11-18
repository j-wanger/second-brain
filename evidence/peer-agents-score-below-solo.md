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

## History
- 2026-11-16 b13: created from CooperBench
- 2026-11-16 b27: Sources line from the CooperBench repo
- 2026-11-17 b120: Sources line from the CooperBench repo study; statement unchanged
- 2026-11-17 f-b120: verifier b120 (log 16784): CooperBench repo Sources line removed; notes/items/gh-cooperbench-cooperbench.md already cites the same README headline
- 2026-11-18 b143: Sources line from the pi-extensions repo study
- 2026-11-18 f-b143: narumiruna__pi-extensions line removed (verifier b143, log 19385): a third-party catalog restating the CooperBench result already sourced from its paper and repo adds no independent observation
