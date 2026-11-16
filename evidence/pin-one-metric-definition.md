---
name: Pin one written definition of a reported measure
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Write one definition of a reported measure where it is read: base commit, folders, exclusions, line kind, and whether tests and fixtures count. Two definitions in force make the number unreproducible.

## Sources
- notes/items/gh-boyter-scc.md: the note's first recommendation, after finding two written definitions and no script computing the measure
- notes/items/gh-ctrf-io-github-test-reporter.md: baseline and current flaky rates use different denominators, so their delta is not meaningful (code reading)

## History
- 2026-11-16 f-b11: created from the scc study (verifier b11: the brain layer keeps only the general technique; the project recount moved to consumption)
- 2026-11-16 b21: Sources line from ctrf github-test-reporter; statement unchanged
