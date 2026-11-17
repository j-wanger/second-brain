---
name: Static review could not tell working deliveries from dead ones
kind: finding
attached_to:
  - {to: run-the-change-to-verify, as: evidence+}
---
58% of traced held-out deliveries failed a validity gate when run, yet a static LLM code review scored zero-score deliveries about the same as the rest (44.2 against 45.8).

## Sources
- notes/items/arxiv-org-abs-2610-13361.md: AgentSWE hollow-runtime analysis

## History
- 2026-11-16 b52: created from AgentSWE
