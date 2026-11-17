---
name: One executor model stopped early instead of persisting through tool errors
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
With the same GPT planner on MCP-Atlas, a Claude executor scored 0.354 in 7.2 turns on average against 0.695 in 13.6 for a GPT executor, stopping with a summary after 2-5 partial tool calls.

## Sources
- sources/repos/Auto-CAP__AgentCAP.md: docs/ANALYSIS.md; the same executor ranks first on MedAgentBench, so the authors call the effect domain-specific; GPT to GPT is 0.707 in the accuracy matrix

## History
- 2026-11-17 b88: created from the AgentCAP repo
