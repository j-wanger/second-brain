---
type: feature
name: "Signed-off text cannot change silently"
project: second-brain
status: built
implemented_in: ["consumption/agreed.json", "scripts/lint.py"]
governed_by:
  - {concept: bind-check-to-hash, status: met, how: "Sign-off is bound to the exact statement text; any change shows as a diff and resets it.", check: "scripts/lint.py; Atlas diff"}
  - {concept: propagate-invalidation, status: partial, how: "Signed-off children and features of a reworded idea are flagged; attached evidence is not.", check: "scripts/lint.py"}
  - {concept: drop-stale-before-exposure, status: partial, how: "agreed.json is a cache pulled by hand before each batch; it can be stale.", check: "none"}
---
A copy of the sign-off state lets code fail any unlogged change to a signed-off statement and flag what depends on it.

## Gaps
- propagate-invalidation: Signed-off children and features of a reworded idea are flagged; attached evidence is not.
- drop-stale-before-exposure: agreed.json is a cache pulled by hand before each batch; it can be stale.

## History
- 2026-11-16 s2: created from the process audit
