---
name: "A key-token preservation metric over-credited compaction"
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Of 58 cases an automated key-token metric marked preserved, human annotators judged 27.6% weakened or lost; for truncation-style baselines human preserved rates were 0.409 to 0.5 against automated 0.636 and 0.65.

## Sources
- sources/repos/searchsim-org__cikm26-knowledge-triage.md: results/human_verification.json; 80 items from two annotators, kappa 0.7689; the model compactors were not audited

## History
- 2026-11-18 b154: created from the knowledge-triage repo study
