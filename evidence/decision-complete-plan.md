---
name: A plan that leaves the executor no judgment calls
kind: technique
attached_to:
  - {to: single-writer-agents, as: technique}
---
Decision-complete plan: the planner makes every choice, so the executor makes no judgment calls of its own.

## Sources
- notes/items/arxiv-org-abs-2606-20629.md: AgentCARD Appendix C.2 framing; not measured as a separate arm
- sources/repos/Auto-CAP__AgentCAP.md: agent_cap/agents/strategies.py asks for a numbered decision-complete plan naming the tool for each step; the planner runs once with only a text summary of tools, no tool schemas

## History
- 2026-11-17 b84: created from AgentCARD
- 2026-11-17 b88: Sources line from the AgentCAP repo; statement unchanged
