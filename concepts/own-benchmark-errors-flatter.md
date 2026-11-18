---
name: Errors in a team's benchmark of its own tool tend to flatter it
aliases: [self-benchmark bias, corrections in the open]
kind: principle
parent: check-the-scoring-instrument
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: label-independent-of-compared-systems, type: overlaps, why: "shared: a comparison run by an interested party favours that party; differs: that idea is about labels drawn from one system, this about uncaught harness and pricing errors"}
status: dropped
demoted_to: own-benchmark-errors-flatter
---
Applied to benchmarking your own tool: errors that flatter it are easy to accept unchecked. Re-derive published figures after the code changes, grade each claim by its evidence, and publish each correction.

## Implementations
- sources/repos/reticlehq__reticle.md: the authors keep a per-claim confidence table generated from artifacts (high: repeated and controlled; medium: once or uncontrolled; low: argued; none: tried and could not), and record a planned feature measured and dropped (unmeasured)

## History
- 2026-11-18 b152: created from the Reticle repo study (no idea covered the direction of a self-benchmark's errors; check-the-scoring-instrument is its general case)
- 2026-11-18 c: demoted to technique own-benchmark-errors-flatter on check-the-scoring-instrument: Statement opens 'Applied to benchmarking your own tool' and prescribes re-deriving published figures after code changes, a specific way to carry out 'check it with invariants before trusting scores' on the instrument that 'can fail silently yet print a plausible number'.
