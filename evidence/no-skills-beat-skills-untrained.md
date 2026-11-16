---
name: An untrained agent did best with no skills, worst with all loaded
kind: finding
attached_to:
  - {to: memory-timing-schedule, as: evidence+}
  - {to: keep-loaded-context-small, as: evidence+}
---
On one household benchmark, an 8B model scored 78.9% with no skills, 75.8% with skills on request (2.55 calls per episode) and 71.9% with every skill body in context at start.

## Sources
- notes/items/arxiv-org-abs-2606-00510.md: Table 1 and 9, ALFWorld, Qwen3-8B; one model, one benchmark
- conflicts with: skill-gain-falls-with-realistic-access

## History
- 2026-11-16 b30: created from Skill or Skip
