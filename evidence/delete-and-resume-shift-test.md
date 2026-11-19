---
name: Validate a "removable" label by deleting the span and resuming
kind: technique
attached_to:
  - {to: shortened-context-keeps-next-action, as: technique}
---
Remove the spans a judge marked removable and resume the run. Sample the next action 16 times per condition, compare by Jaccard and energy distance in a 2,000-permutation test, with deletion of all reasoning as the positive control.

## Sources
- notes/items/arxiv-org-abs-2611-07238.md: §4

## History
- 2026-11-16 b20: created from the token-waste paper
- 2026-11-19 b169: moved from check-the-scoring-instrument to shortened-context-keeps-next-action (consolidation): compares the next action with and without removed spans
