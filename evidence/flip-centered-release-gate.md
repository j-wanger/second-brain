---
name: Gate an agent release on flipped cases, regressions first
kind: technique
attached_to:
  - {to: no-weighted-composite-score, as: technique}
---
A release pipeline for agent changes ranks cases that flipped, regressions first, before accepting a change; one such pipeline reported 15% to 30% on SWE-bench Verified, self-reported and not comparable.

## Sources
- notes/items/gh-icyfeather233-awesome-llm-agent-trajectory-analysis.md: AgentDevel in survey Section 4.3, secondhand

## History
- 2026-11-16 b66: created from the trajectory-analysis survey
