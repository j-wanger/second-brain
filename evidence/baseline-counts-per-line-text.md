---
name: A lint baseline counts known violations by path, kind and line text
kind: technique
attached_to:
  - {to: exceptions-retire-by-check, as: technique}
---
A committed baseline counts existing violations per path, kind and trimmed line text; each match uses up one count and CI fails only on violations beyond it, used for panics and for global-state mutation in tests.

## Sources
- sources/repos/wilsonzlin__fastrender.md: xtask/src/lint_no_panics.rs, xtask/src/lint_test_global_state.rs; unmeasured

## History
- 2026-11-18 b163: created from the FastRender repo study; a baseline keyed so moved lines still match
