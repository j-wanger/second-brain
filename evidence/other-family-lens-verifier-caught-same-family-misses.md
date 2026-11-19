---
name: An other-family verifier with named checks caught what same-family runs missed
kind: finding
attached_to:
  - {to: union-of-checkers-catches-more, as: mixed}
---
With the same named checks, other-family verifier runs caught a plant no same-family run ever caught, 3 of 4 single-run same-family misses and 3 real production errors, but raised 4 to 8 rechecked false alarms per run.

## Sources
- sources/runs/exp-verifier-lens-cross-family.md: own run, preregistered; one other-family model (gpt-6-astra); two batches, two runs each, one planting model; the same-family lens pairs caught 19-20 of 20, so a pair gain could not be measured; using the other family as an extra finder filtered by a cheap recheck was not tested

## History
- 2026-11-19 b172: created from own run exp-verifier-lens-cross-family
- 2026-11-19 f-b172: verifier b172 (log 22988): Sources line names the one other-family model (gpt-6-astra)
