---
name: A stop control that starts stopped and fails closed
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
  - {to: guard-fails-closed, as: technique}
---
Give scheduled agents a stop control that starts stopped and is checked before every write; an unreadable control means stop. Test each control in live runs before schedules turn on.

## Sources
- notes/items/arxiv-org-abs-2610-36254.md: BOOTSTRAP.md Controls; the bootstrap is unevaluated

## History
- 2026-11-16 b65: created from the Instant Software Factories case study
