---
name: Decide each accepted risk family once, in a register reviews consult
kind: technique
attached_to:
  - {to: exceptions-retire-by-check, as: technique}
---
Record each accepted bypass family once in a residual-risk register, and sort every review finding in a fixed order (out of scope, never residual, matches a recorded family, realistic provenance, evidence invalid) so decided families are not reopened.

## Sources
- notes/items/gh-kenryu42-cc-safety-net.md: docs/residual-risk.md, 15 bypass families; REVIEW.md sort order; the note judges a one-line known-bug list cheaper (unmeasured); no retirement condition for an entry is described
- sources/repos/kenryu42__cc-safety-net.md: docs/residual-risk.md adjudicates each bypass family once so review converges; a new family needs agreement from an independent context-isolated classifier, and reviewer-constructed findings never trigger mechanism refinement

## History
- 2026-11-16 b37: created from CC Safety Net
- 2026-11-16 f-b37: moved from freeze-accepted-stages to exceptions-retire-by-check (verifier b37, logs 5022 and 5023): a register of accepted bypass families is an exception list, not a frozen pipeline stage; Sources notes no retirement condition is described
- 2026-11-18 b135: Sources line from the cc-safety-net repo study; statement unchanged
