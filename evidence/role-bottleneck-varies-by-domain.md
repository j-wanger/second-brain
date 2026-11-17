---
name: Which role earns the stronger model varied by domain
kind: finding
attached_to:
  - {to: small-model-for-narrow-helpers, as: evidence+}
---
In a planner-executor team, MedAgentBench was planner-critical (29.0 vs 3.0 points of gain), FinanceBench, IMO and MCP-Atlas executor-critical, and on SWE-bench at open-weight size only the planner upgrade helped.

## Sources
- notes/items/arxiv-org-abs-2606-20629.md: AgentCARD Sec. 6 Shapley split; thin one-shot plan-execute harness, small samples

## History
- 2026-11-17 b84: created from AgentCARD
