---
name: Send every failure in one resume, capped by the launcher
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
When checks may conflict, run all of them, send every failure to the builder in one resume, and stop after it; the launcher, not the builder, holds the resume cap.

## Sources
- notes/items/gh-yujunzhou-tellonce.md: the note's proposal from the 333-repair ping-pong; unmeasured

## History
- 2026-11-16 b47: created from the tellonce repository study
