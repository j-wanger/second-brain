---
name: Extract lessons by contrasting several attempts at one task
status: dropped
kind: technique
attached_to:
  - {to: induce-routines-from-successes, as: technique}
---
Run several attempts at the same task and give all trajectories to the extractor, asking what the successes share and what the failures got wrong, with at most 5 items.

## Sources
- notes/items/gh-google-research-reasoning-bank.md: induce_scaling.py, PARALLEL_SI; its cost is memory-test-time-scaling-cost

## History
- 2026-11-16 b60: created from the ReasoningBank repo study
- 2026-11-16 f-b60: dropped (verifier b60, log 9211): a rival of contrastive-pair-reflection, which already states contrasting better and worse runs of one input to derive a lesson; ReasoningBank moved there as a Sources line
