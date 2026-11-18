---
name: Cap distinct models in flight on a shared local model router
kind: technique
attached_to:
  - {to: cap-parallel-agents-at-the-constraint, as: technique}
---
Per local model endpoint, cap requests in flight and distinct models in flight, so sessions on different models of a router that keeps few models loaded take turns instead of forcing a model load at every step.

## Sources
- sources/repos/skeeto__prospero.md: src/admit.cpp; a router keeping N models loaded evicts one per request for another; unmeasured

## History
- 2026-11-18 b156: created from the Prospero repo study
