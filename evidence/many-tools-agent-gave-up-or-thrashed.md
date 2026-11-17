---
name: A single agent with many tools gave up or thrashed on over a third of tasks
kind: finding
attached_to:
  - {to: fan-out-only-for-separable-work, as: evidence+}
---
With many tools, a single GLM-5.1 agent gave up with 0 tool calls on 9 of 60 tasks (15%) and hit the 30-turn limit on 14 (23%); plan-execute fixed 8 of 9 and 11 of 14.

## Sources
- sources/repos/Auto-CAP__AgentCAP.md: docs/ANALYSIS.md; one model, 60 MCP-Atlas tasks, failure modes labelled by the authors from trajectories

## History
- 2026-11-17 b88: created from the AgentCAP repo
