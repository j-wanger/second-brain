---
name: Cut a CI log at the test runner's own failure marker
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Cut a CI log around the test runner's own failure marker and the failed step's output, not a generic error regex, which test names containing "error" or "fails" inflate.

## Sources
- notes/items/arxiv-org-abs-2605-28876.md: the note's reading of the paper's density-inflation failure mode (section 4.6); benefit inferred, not measured

## History
- 2026-11-17 b84: created from LogDx-CI
- 2026-11-19 b169: moved from keep-loaded-context-small to feedback-names-the-failure (consolidation): cutting a CI log at the runner's failure marker returns the named failure; it is per-call output, not the standing loaded layer
