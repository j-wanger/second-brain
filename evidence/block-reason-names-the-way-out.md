---
name: A block message names the way out
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
When a guard holds a call, its reason tells the agent what to do next: do not retry unchanged; take a recoverable path, or stop and tell the user what cannot be undone.

## Sources
- notes/items/gh-devmortimer-pi-warden.md: steerReason in src/guard.ts; unmeasured
- notes/items/gh-eunomia-bpf-actplane.md: format_payload writes the rule, operation, reason, whether a retry can work, and a next step
- notes/items/gh-nizos-tdd-guard.md: TDD Guard maps each test failure class to the allowed next step: unresolved import means stub only, signature mismatch adjust the signature, assertion failure implement logic, no output run tests first

## History
- 2026-11-16 b36: created from pi-warden
- 2026-11-16 b45: Sources line from the ActPlane study
- 2026-11-16 b53: Sources line from TDD Guard
