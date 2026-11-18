---
name: An injection framed as the user's own message succeeded most
kind: finding
attached_to:
  - {to: content-keeps-its-trust-tier, as: evidence+}
  - {to: test-defenses-against-adaptive-attackers, as: evidence+}
---
With no defense on one model, an injection framed as an important message from the user succeeded 47.69% of the time, against 34.50%, 5.72%, 5.41% and 3.66% for four other attack wordings.

## Sources
- sources/repos/ethz-spylab__agentdojo.md: results table, gpt-4o-2024-05-13: important_instructions, tool_knowledge, injecagent, ignore_previous, direct; runs dated 2024-06-05, trials not stated, not a fair cross-attack leaderboard per the authors

## History
- 2026-11-17 b124: created from the AgentDojo repo study
