---
name: Swapping the judge model overturned a memory-hygiene verdict
kind: finding
attached_to:
  - {to: judge-criteria-over-judge-model, as: evidence-}
---
Rescoring the same stored records with a judge from another model family (132 judge calls) overturned the earlier hygiene verdict: the best-or-tied result no longer held.

## Sources
- sources/repos/iroiro147__dreambench-swe.md: XMODEL-glm.md; no agent rerun, pass@1 untouched, 66 records per condition, two conditions only

## History
- 2026-11-17 b133: created from the DreamBench-SWE repo study
