---
name: Refuse harness changes that could tune on the benchmark
kind: technique
attached_to:
  - {to: holdout-matches-the-claim, as: technique}
---
Before recording a proposed change to the reviewer, refuse it if it edits the benchmark's truth folders, adds a line naming a benchmark case, or branches on a model or provider name; each change touches only its lever's files.

## Sources
- sources/repos/openqodex__openqodex.md: benchmark/loop/leak-check.mjs and levers.json; no model is used (unmeasured)

## History
- 2026-11-18 b147: created from the OpenQodex repo study
