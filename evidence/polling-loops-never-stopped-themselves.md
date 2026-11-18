---
name: Model-driven polling loops never ended themselves
kind: finding
attached_to:
  - {to: limits-outside-the-agent, as: evidence+}
---
Polling loops that needed a later model turn to recognize their exit condition and call the stop tool never did: all four observed loops stopped at their cap, with no agent stop reason recorded.

## Sources
- sources/repos/kirodotdev__KiroCrew.md: rfc-token-efficient-monitors.md; four loops

## History
- 2026-11-18 b135: created from the KiroCrew repo study
