---
name: Nudge an idle worker on a time ladder, then escalate
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
A duty loop nudges an idle worker at 10 and 20 minutes, escalates to the lead at 40 and marks a vanished one lost; a worker reporting waiting is left alone, and a stop file kills the loop.

## Sources
- notes/items/gh-sisyphuslabs-dori-superagent.md: dutyTick() with NUDGE_MINUTES; time-based, not feedback-based, unmeasured

## History
- 2026-11-16 b47: created from the dori-superagent study
