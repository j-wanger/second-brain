---
name: A tool's headline error rate came from a fixed guess, not a model
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A repository's headline that models are 97% wrong came from a script applying one fixed guess blind, not from any model run, so it measures a prior, not model behaviour.

## Sources
- notes/items/gh-2akouwu-reverify.md: prologue_prior.py, read in code
- sources/repos/2akouwu__reverify.md: BENCHMARK.md, prior wrong 69/71; the note itself says the prior is a fixed textbook answer applied blind to entry points, not a live model

## History
- 2026-11-16 b44: created from the reverify repo; the scoring code printed a plausible number that did not measure what it claimed
- 2026-11-17 b86: Sources line from a second reverify note
