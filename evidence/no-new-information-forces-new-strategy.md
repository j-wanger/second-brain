---
name: A correction round with no new information forces a new strategy
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
When a correction round fails without producing new information, the next round must use a new strategy; a second such round goes to the owner.

## Sources
- notes/items/gh-mictx-spec-harness.md: ADR 0006; the no-new-information judgment rests on the model's own claim
- sources/repos/MicTx__spec-harness.md: repo study of ADR 0006; the shipped correction-log check returns no errors, so the rule is advisory in code (the case to avoid)

## History
- 2026-11-16 b37: created from spec-harness
- 2026-11-17 b99: Sources line from the spec-harness repo study
