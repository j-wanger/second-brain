---
name: Whether a model may clear a deny is fixed once; unclear means hard
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Decide once at registration whether a model may clear a code guard's deny; anything absent, malformed or naming an unknown reviewer resolves to hard, and a reviewable deny clears only through named checks that were all asked.

## Sources
- sources/repos/FailproofAI__failproofai.md: policy-authority.ts; an always-on policy is always hard; unmeasured

## History
- 2026-11-17 b93: created from the failproofai repo study
