---
name: An evaluator prompt of exhaustive prohibitions scored worse
kind: finding
attached_to:
  - {to: remove-false-cue-before-adding-instruction, as: evidence+}
---
Revising a model evaluator's prompt one version at a time, a final version with exhaustive prohibitions scored worse than the moderate version before it.

## Sources
- notes/items/arxiv-org-abs-2606-26300.md: The Verification Horizon Section 5.3, Table 6

## History
- 2026-11-16 b17: created from The Verification Horizon
- 2026-11-19 b169: moved from keep-loaded-context-small to remove-false-cue-before-adding-instruction (consolidation): adding prohibitions to model-facing text scored worse
