---
name: Agent code bugs inflated published scores
aliases: [scores above five reruns]
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
  - {to: small-gaps-need-intervals, as: evidence+}
---
Two published agents' code counted some wrong answers as right and silently dropped 1 and 8 tasks; many published scores sat above the maximum of five independent reruns.

## Sources
- notes/items/arxiv-org-abs-2407-01502.md: Section 6; eval scripts also assumed one agent design and run order mattered under a rate limit

## History
- 2026-11-16 b9: created from AI Agents That Matter
