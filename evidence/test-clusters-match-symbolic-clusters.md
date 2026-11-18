---
name: Test-based program clusters matched symbolic-execution clusters
kind: finding
attached_to:
  - {to: find-ambiguity-by-divergent-readings, as: evidence+}
---
Clustering sampled programs by their outputs on generated tests agreed with clustering by symbolic execution at Rand index 0.947 on MBPP.

## Sources
- notes/items/gh-msv-lab-specfix.md: the SpecFix artifact's side study README; number not rerun

## History
- 2026-11-16 b46: created from the SpecFix repo
- 2026-11-18 b143: Sources line from the SpecFix repo study
- 2026-11-18 f-b143: msv-lab__SpecFix line removed (verifier b143, log 19343): the same repository's same claim is already cited on this item (gh-msv-lab-specfix); one Rand-index result counted twice
