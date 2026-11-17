---
name: Evidence reuse only when no declared dependency changed
kind: technique
attached_to:
  - {to: propagate-invalidation, as: technique}
---
Each evidence item declares the dependencies whose change invalidates it; after a change, reuse it only when none of its declared dependency kinds changed and coverage is complete, otherwise widen revalidation.

## Sources
- sources/repos/Agile-V__agile_v_skills.md: docs/agile-v-runtime/10_CHANGE_AWARE_REVALIDATION.md and contracts/semantics.py; an UNCHANGED verdict that contradicts a declared dependency is rejected

## History
- 2026-11-17 b87: created from the Agile V skills repo note
