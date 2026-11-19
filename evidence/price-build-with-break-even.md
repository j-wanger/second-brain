---
name: Price a precomputed context element's build with its uses
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
  - {to: memory-must-beat-raw-history, as: technique}
---
Price the build of any precomputed context element, such as summaries or a memory store, together with the rollouts that use it, and state the break-even number of uses.

## Sources
- notes/items/arxiv-org-abs-2610-29823.md: the note's cost-accounting rule drawn from MemoryTax's memory tax

## History
- 2026-11-16 b59: created from MemoryTax
- 2026-11-19 b168: attached to memory-must-beat-raw-history as technique (promotion pass): how to price the cost side of the build-or-not decision
