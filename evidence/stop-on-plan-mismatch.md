---
name: Implementer stops with Expected, Found, Why on a plan mismatch
kind: technique
attached_to:
  - {to: abstain-when-unsupported, as: technique}
---
Start a fresh implementer per phase with a short prompt pointing at the plan; when the code does not match the plan, it stops and reports Expected, Found and Why it matters instead of improvising.

## Sources
- notes/items/gh-humanlayer-humanlayer.md: implement-plan skill; the orchestrator re-runs checks itself (unmeasured)
- sources/repos/humanlayer__humanlayer.md: second study: a short prompt sends one phase to the implementer, which stops after automated verification; a person verifies manually before the next phase

## History
- 2026-11-16 b57: created from HumanLayer RPI
- 2026-11-17 b131: Sources line from the HumanLayer monorepo study
