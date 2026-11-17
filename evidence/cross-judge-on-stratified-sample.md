---
name: Re-label a stratified sample with a second judge model
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Check a model judge by rerunning only the judge, with a second model, comment by comment on a stratified sample of tasks (8, 8 and 4 per difficulty type, seed 42), and compare its labels with the primary judge's.

## Sources
- sources/repos/FoundryHQ-AI__swe-prbench.md: cross_judge_validation.py; agreement figures are in the paper, not the repo

## History
- 2026-11-17 b94: created from the SWE-PRBench repo note
