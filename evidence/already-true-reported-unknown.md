---
name: A consequence that already held before the action is unknown, not a pass
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Evaluate a declared consequence's state predicates before the action too; if it already held, report unknown with that reason instead of a pass, and attach a caveat to a green that rests only on hidden elements.

## Sources
- sources/repos/reticlehq__reticle.md: engine/src/evidence/already-true.ts; one extra query on the act path (unmeasured)

## History
- 2026-11-18 b152: created from the Reticle repo study
