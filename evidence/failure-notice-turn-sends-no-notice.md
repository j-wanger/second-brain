---
name: A turn woken only by failure notices sends none
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
A turn woken only by failure notices sends no failure notice of its own, so a failure chain between agents, or an agent and itself, stops after one notice.

## Sources
- sources/repos/nanocoai__nanoclaw.md: poll-loop.ts; unmeasured

## History
- 2026-11-18 b143: created from the nanoclaw repo study
