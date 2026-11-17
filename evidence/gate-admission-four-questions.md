---
name: Four questions decide whether a gate blocks, advises or goes
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Keep a blocking gate only if a real failure happened, its consequence is irreversible or outside version control, no later gate catches it, and it costs less (code, model steps) than its expected loss; else demote or delete it.

## Sources
- sources/repos/MicTx__spec-harness.md: references/engineering-philosophy.md, the defense admission test (unmeasured)

## History
- 2026-11-17 b99: created from the spec-harness repo study
