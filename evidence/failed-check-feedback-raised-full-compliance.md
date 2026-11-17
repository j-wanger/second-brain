---
name: Feeding failed rule checks back raised full compliance 7-17 points
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence+}
---
Feeding the failed checks back to the agent as explicit constraints raised the share of instances keeping every rule by 7-17 points. There was no plain-retry control.

## Sources
- notes/items/arxiv-org-abs-2601-10343.md: OctoBench; the missing plain-retry control is the note's caveat

## History
- 2026-11-17 b80: created from OctoBench
