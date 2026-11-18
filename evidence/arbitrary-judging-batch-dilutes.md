---
name: Batching arbitrary criteria into one judging pass lowered F1
kind: finding
attached_to:
  - {to: batch-judgments-by-shared-evidence, as: evidence+}
---
In batch-size sweeps of a verifier judging rubric criteria, a fixed batch over an arbitrary set of criteria paid in diluted attention: a batch size of 1 had the best F1.

## Sources
- sources/repos/rsanayei__Sauron.md: clustering.py docstring; sweep sizes and F1 values not given

## History
- 2026-11-18 b153: created from the Sauron repo study
