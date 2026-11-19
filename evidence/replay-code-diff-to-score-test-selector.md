---
name: Score a test selector by replaying past changes without their test edits
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
  - {to: validate-test-selection-against-full-suite, as: technique}
---
Measure a test selector's recall from history: apply only a past change's non-test diff to its base, run the full suite, and check the selector picked every failing test file.

## Sources
- notes/items/arxiv-org-abs-2605-06125.md: adapted from TEBench's V-0.5 version (commit minus test-file changes); proposed, not run
- notes/items/docs-datadoghq-com-tests-test-impact-analysis-setup-javascript.md: before building a selector change, replay rounds lost to a test outside the change and count the misses it would have selected; build nothing if none (the note's rule, unmeasured)
- notes/items/doi-org-10-1109-icse-seip-2017-16.md: replay a selector against recorded failures and count those it would have skipped, as the paper's Figure 12 replay does

## History
- 2026-11-16 b33: created from TEBench
- 2026-11-16 b35: Sources line added from the Datadog Test Impact Analysis docs
- 2026-11-16 b35: Sources line added from the TAP paper
- 2026-11-19 b170: also attached to validate-test-selection-against-full-suite as technique (consolidation): member of the new idea validate-test-selection-against-full-suite: measures a selector's misses against the full suite from history; it stays on measure-checker-on-a-panel
