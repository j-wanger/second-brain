---
name: Accepting every edit beat a strict gate on the strongest target
kind: finding
attached_to:
  - {to: regularize-search-moves, as: evidence-}
  - {to: select-changes-with-the-deployed-agent, as: evidence-}
---
In a 499-run descriptive sweep, accepting every skill edit beat the fully gated baseline for the strongest target in 3 of 3 and 3 of 4 comparisons, but won only 1 of 4 for a weak target.

## Sources
- sources/repos/microsoft__SkillOpt.md: blog/gating-reflection-safe-updates; raw runs not public, no intervals for every cell, and the arms also change the slow-update policy, so the gate effect is not isolated; scores use max(best-on-val, final), an oracle diagnostic

## History
- 2026-11-18 b141: created from the SkillOpt repo study
- 2026-11-18 f-b141: verifier b141 (log 19199): the source's stated oracle-scoring limit added to the Sources line
