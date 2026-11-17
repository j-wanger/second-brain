---
name: Which role earns the stronger model varied by domain
kind: finding
attached_to:
  - {to: small-model-for-narrow-helpers, as: evidence+}
---
In a planner-executor team, MedAgentBench was planner-critical (29.0 vs 3.0 points of gain), FinanceBench, IMO and MCP-Atlas executor-critical, and on SWE-bench at open-weight size only the planner upgrade helped.

## Sources
- notes/items/arxiv-org-abs-2606-20629.md: AgentCARD Sec. 6 Shapley split; thin one-shot plan-execute harness, small samples
- sources/repos/Auto-CAP__AgentCAP.md: docs/FINDINGS.md, Qwen-3.5 9B and 27B: a planner upgrade moved MedAgentBench 60.0% to 92.0% and an executor upgrade FinanceBench 20.0% to 57.3%; no repeated runs stated

## History
- 2026-11-17 b84: created from AgentCARD
- 2026-11-17 b88: Sources line from the AgentCAP repo; statement unchanged
