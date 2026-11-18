---
name: Implementer stops with Expected, Found, Why on a plan mismatch
kind: technique
attached_to:
  - {to: abstain-when-unsupported, as: technique}
---
Start a fresh implementer per phase with a short prompt pointing at the plan; when the code does not match the plan, it stops and reports Expected, Found and Why it matters instead of improvising.

## Sources
- notes/items/gh-humanlayer-humanlayer.md: implement-plan skill; the orchestrator re-runs checks itself (unmeasured)

## History
- 2026-11-16 b57: created from HumanLayer RPI
- 2026-11-17 b131: Sources line from the HumanLayer monorepo study
- 2026-11-18 f-b131: humanlayer__humanlayer line removed (verifier b131, log 18166): same implement-plan skill of the same repository cited twice
