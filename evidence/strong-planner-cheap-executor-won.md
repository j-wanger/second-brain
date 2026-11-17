---
name: A strong planner with a cheap executor beat the all-strong team at a fraction of the cost
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
Planning was under 8% of a plan-execute run's cost, so a GPT planner with a MiniMax executor scored 0.804 at about $0.18 per task, against 0.707 at $0.83 for GPT in both roles.

## Sources
- sources/repos/Auto-CAP__AgentCAP.md: docs/ANALYSIS.md, costs estimated from list prices; FINDINGS.md gives about $0.10 per task for the same configuration; 60 MCP-Atlas tasks

## History
- 2026-11-17 b88: created from the AgentCAP repo
