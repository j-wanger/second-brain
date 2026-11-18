---
name: A subagent review loop on plans doubled time without raising quality
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence-}
---
A fresh subagent review loop on specs and plans doubled execution time (about 25 minutes) with identical quality scores across 5 versions by 5 trials; an inline self-review checklist caught 3-5 real bugs per run in about 30 seconds.

## Sources
- sources/repos/obra__superpowers.md: RELEASE-NOTES.md; model and scoring not stated; later releases brought back a fresh-subagent check of designs

## History
- 2026-11-18 b145: created from the superpowers repo study
