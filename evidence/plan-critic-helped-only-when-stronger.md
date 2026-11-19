---
name: A plan critic helped only when it was the better planner
kind: finding
attached_to:
  - {to: independent-verifier, as: mixed}
---
A plan critic helped only when the verifier model was a better planner than the planner model (83.8 vs 80.4 on MCP-Atlas).

## Sources
- notes/items/arxiv-org-abs-2606-20629.md: AgentCARD Sec. 7; one benchmark; verifier code absent from the public repo

## History
- 2026-11-17 b84: created from AgentCARD
- 2026-11-17 f-b84: also attached as evidence- to independent-verifier (verifier b84, log 12796): a critic not stronger at the task did not help, so independence alone did not pay
- 2026-11-18 x: attached both for and against independent-verifier; now one mixed attachment (owner ruling: mixed type)
