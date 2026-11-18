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
- sources/repos/mikolalysenko__instant-factory.md: BOOTSTRAP.md; the bootstrap prompt itself: only writes that disable automation are allowed while stopped, and unproven automation stays disabled; unmeasured

## History
- 2026-11-16 b65: created from the Instant Software Factories case study
- 2026-11-18 b142: Sources line from the instant-factory repo; statement unchanged
