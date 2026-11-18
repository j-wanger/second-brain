---
name: "Errors in a team's benchmark of its own tool tend to flatter it"
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Errors that flatter it are easy to accept unchecked. Re-derive published figures after the code changes, grade each claim by its evidence, and publish each correction.

## Sources
- sources/repos/reticlehq__reticle.md: the authors keep a per-claim confidence table generated from artifacts (high: repeated and controlled; medium: once or uncontrolled; low: argued; none: tried and could not), and record a planned feature measured and dropped (unmeasured)

## History
- 2026-11-18 c: demoted from idea own-benchmark-errors-flatter: Statement opens 'Applied to benchmarking your own tool' and prescribes re-deriving published figures after code changes, a specific way to carry out 'check it with invariants before trusting scores' on the instrument that 'can fail silently yet print a plausible number'.
