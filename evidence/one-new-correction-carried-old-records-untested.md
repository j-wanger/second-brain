---
name: One new correction carried across sessions in an emulated test; existing records went untested
kind: finding
attached_to:
  - {to: evaluate-memory-over-time, as: evidence+}
---
In one emulated three-session test of two simplified memory designs, both carried one newly saved, scoped correction into a fresh session that applied it unprompted. The test added one fact; one design left 47 existing records undelivered.

## Sources
- sources/runs/exp-navigation.md: own run, preregistered, one run per arm; no network, no model API, no model-based memory steps, hooks did not fire

## History
- 2026-11-25 b190: created from own run exp-navigation
- 2026-11-25 f-b190: verifier b190 (log 23633): evidence+ not mixed (the untested existing records support the evaluation rule; the carried correction is a result about the systems, not a limit on it); Sources gloss aligned with the source
- 2026-11-25 f-b190: completion check (log 23636, unclear in both runs): Sources gloss keeps both qualifiers; run 2's should_be had asked for the source's wording, run 1's for the old gloss
