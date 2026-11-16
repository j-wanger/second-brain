---
name: An outer loop asks for one item per round, with checks as back pressure
aliases: [Ralph loop]
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
A shell loop pipes the same prompt into the agent round after round, asks for one item per round, and lets fast tests and type checks push back on each round's work.

## Sources
- notes/items/lucumr-pocoo-org-2026-6-23-the-coming-loop.md: Huntley's Ralph post, followed by the note; the loop runs forever, with no stated cap; unmeasured

## History
- 2026-11-16 b15: created from Ronacher's The Coming Loop
