---
name: A model judge missed most constraint breaks humans saw
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Humans found 61 of 486 items stretched or violated against the judge's 26, a judge sensitivity of 16.7%. Two model judges differed by 34 points on one model.

## Sources
- notes/items/arxiv-org-abs-2604-28031.md: DriftBench section 3.7
- sources/repos/kruthof__driftbench.md: dataset card, violation-only cut: blind raters marked 5.6% of the 486 items violated, the structured judge 0; raters did not see the closing constraint checklist the judge saw

## History
- 2026-11-16 b12: created from DriftBench
- 2026-11-18 f-b136: Sources line from the DriftBench repo study (verifier b136, log 18696): the violation-only cut of the same 486-item audit
