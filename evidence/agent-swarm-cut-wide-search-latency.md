---
name: A vendor's trained agent swarm cut wide-search latency and beat its single agent on BrowseComp
kind: finding
attached_to:
  - {to: reward-critical-path-parallelism, as: evidence+}
---
In wide-search scenarios, the trained Agent Swarm reduced inference latency by up to 4.5×; on BrowseComp it scored 78.4%, a 17.8-point absolute gain over the single-agent K2.5 (60.6%).

## Sources
- sources/web/arxiv-2602-02276.md: vendor technical report; the comparison is swarm against single agent, so it credits the parallel orchestration and the orchestrator training together, not the reward terms alone; no subagent count reported

## History
- 2026-11-24 b184: created; evidence+ on the technique reward-critical-path-parallelism (how the trained swarm performed)
