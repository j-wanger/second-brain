---
name: "Have the model write an input generator, not inputs"
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Ask the model for a function that samples inputs respecting the stated constraints, then run it to produce inputs, separating constraint reasoning from sampling. Random sampling may catch fewer bugs than targeted edge cases.

## Sources
- notes/items/arxiv-org-abs-2404-10304.md: Section 4.2, sample_one() with CYaRon

## History
- 2026-11-16 b55: created, from the TrickCatcher paper note
