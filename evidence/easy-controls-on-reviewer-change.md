---
name: Run known-answer controls when a reviewer model or launcher changes
status: dropped
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Keep two known-answer fixtures, a clean change that must pass and a planted bug that must block, and run them whenever a reviewer's model or launcher changes, to catch a broken adapter.

## Sources
- notes/items/arxiv-org-abs-2610-33389.md: the note's application of the paper's easy controls; unmeasured

## History
- 2026-11-16 b34: created from OneCodeReviewBench
- 2026-11-16 f-b34: dropped (verifier b34, log 4505): known-green-known-red-harness-check already states a must-pass and a must-fail control; now a Sources line there
