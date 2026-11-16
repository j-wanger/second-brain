---
name: Confirm the grader passes the known-good input before mutating
merged_into: reference-solution-run
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Before mutating, confirm the grader passes the unmutated known-good input, and report a red baseline by name instead of scoring mutants against it.

## Sources
- notes/items/gh-egnaro9-evalmut.md: evalmut/runner.py; no sampling and no model, so runs reproduce exactly

## History
- 2026-11-16 b27: created from evalmut
- 2026-11-16 f-b27: merged into reference-solution-run (verifier b27, log 3531): that item already states the known-good run through the same grader, and this one was a duplicate
