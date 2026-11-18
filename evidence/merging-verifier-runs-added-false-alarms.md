---
name: Merging two verifier runs added false alarms, not catches, at a ceiling
kind: finding
attached_to:
  - {to: rerun-one-checker-and-merge, as: evidence-}
---
Merging two verifier runs (wrong if either says so) caught 20 of 20 plants against 0.975 for single runs, at a ceiling, but raised flagged unplanted lines from 0.243 to 0.395 and false alarms from 1.25 to 2.17 per batch.

## Sources
- sources/runs/exp-verifier-one-vs-two.md: own run, preregistered; one batch, 20 easy plants, one model; cannot show what a second run adds on harder errors

## History
- 2026-11-18 b166: created from own run exp-verifier-one-vs-two
