---
name: An ask-expert tool with capped calls and pinned advice
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
A tool sends the problem statement, the last 5 to 10 messages and the agent's question to a stronger model, capped at 6 calls per task; tagged advice is exempt from old-observation hiding, so it stays visible.

## Sources
- notes/items/arxiv-org-abs-2602-22124.md: SWE-Protege ask_expert_llm in SWE-agent, App. C

## History
- 2026-11-17 b74: created from SWE-Protege
