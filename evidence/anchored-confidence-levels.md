---
name: Discrete anchored confidence levels replaced false-precision floats
kind: finding
attached_to:
  - {to: confidence-from-outcome-records, as: evidence+}
---
Replacing self-reported 0.0-1.0 confidence with five behaviour-anchored levels collapsed scores from 7-12 distinct values per document to 2-3 anchors; over four documents with no labelled corpus, anchor calibration stayed unmeasured.

## Sources
- sources/repos/EveryInc__compound-engineering-plugin.md: the authors say the model cannot calibrate self-reported confidence that finely; a later correction found a permissive gate once produced a 34-finding review

## History
- 2026-11-17 b93: created from the compound-engineering plugin repo study
