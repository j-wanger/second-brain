---
name: "Mass-extracted rule checkers were often approximate and never fired"
kind: finding
attached_to:
  - {to: error-analysis-before-evaluators, as: evidence+}
---
Of rule checkers extracted in bulk from contributor docs, a human audit accepted 87.2%, 64% were approximate, and 37% of rules never triggered.

## Sources
- notes/items/arxiv-org-abs-2610-06193.md: the note's lesson: write a check after a recorded failure
- sources/repos/dangtruong01__swe-cc-arxiv.md: DATASHEET: model-written checkers, 150 of 823 audited by two annotators at 94.0% agreement, kappa 0.72; audit materials not released

## History
- 2026-11-16 b42: created from the repository-rule compliance benchmark
- 2026-11-17 b121: Sources line from the SWE-CC repo study
