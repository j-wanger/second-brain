---
name: Drop constraint sets that judges do not all find satisfied
kind: technique
attached_to:
  - {to: score-each-demand, as: technique}
---
Screen combined constraint sets for contradictions: keep a set-task pair only when all three judges agree a sampled response satisfies every constraint, then apply the 70 threshold filter.

## Sources
- sources/repos/deep-spin__SEQUOR.md: pipeline/combine_phases (unmeasured)

## History
- 2026-11-17 b121: created from the SEQUOR repo study
