---
name: Pruning an agent's trajectory reportedly cut input tokens by about half
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
AgentDiet trajectory pruning reported 40-60% fewer input tokens; the survey reporting it says such gains are self-reported on different setups, not comparable or verified.

## Sources
- notes/items/gh-icyfeather233-awesome-llm-agent-trajectory-analysis.md: survey Section 4.3, secondhand

## History
- 2026-11-16 b66: created from the trajectory-analysis survey
