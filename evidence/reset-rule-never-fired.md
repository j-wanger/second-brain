---
name: A prompt rule to reset its own chat never fired
kind: finding
attached_to:
  - {to: limits-outside-the-agent, as: evidence+}
---
A prompt rule telling an orchestrator to reset its own chat at round close fired 0 times in 696 turns, though a reset made a request about 75% cheaper; the owner moved the context cap into the gateway.

## Sources
- sources/repos/kirodotdev__KiroCrew.md: rfc-conductor-rolling-reset.md; one conductor session; RFC superseded, nothing built

## History
- 2026-11-18 b135: created from the KiroCrew repo study
