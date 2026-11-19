---
name: Named checks gave an other-family verifier lower catch and far lower precision
kind: finding
attached_to:
  - {to: scope-model-reviewer-to-narrow-checks, as: evidence-}
---
Given the same named checks, other-family verifier runs caught 14 to 17 of 20 plants (mean 0.79; same-family lens runs 0.90) with 4 to 8 rechecked false alarms per run (same family 0 to 1), mostly from the scope check.

## Sources
- sources/runs/exp-verifier-lens-cross-family.md: own run, preregistered; two batches, two runs each, one planting model; the other family had grep, not the store's search, so a weaker duplicate check, and a brief with files instead of git; prediction (at least 0.80, at most 1 false alarm per run) was wrong

## History
- 2026-11-19 b172: created from own run exp-verifier-lens-cross-family
