---
name: An invariant check cites its rule doc and prints a fix
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Turn an invariant a past change broke, such as conflict markers that once landed and broke compilation, into a CI script whose error names the rule doc and prints a fix hint.

## Sources
- sources/repos/wilsonzlin__fastrender.md: scripts/check_no_conflict_markers.sh, scripts/ci_check_test_architecture.sh; unmeasured

## History
- 2026-11-18 b163: created from the FastRender repo study; a past break becomes a check that carries its fix
