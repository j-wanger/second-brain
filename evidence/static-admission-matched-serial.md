---
name: A pre-write admission gate bought only what serial execution buys
kind: finding
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: evidence+}
  - {to: fan-out-only-for-separable-work, as: evidence+}
---
Static pre-write admission raised pair pass from 23.3% to 50.0% and integration from 65.6% to 96.7%, but serialized 96.7% of runs (93.3% of clean pairs) and matched always-serial in every cluster.

## Sources
- notes/items/arxiv-org-abs-2608-00947.md: Claim Plane section 4; 30 CooperBench pairs in seven clusters, intervals 9.6 to 60.0 points; oracle-localized context; one coder model
- sources/repos/SkeinRank__claim-plane.md: the repo README's 360-run table, declarations frozen across arms and seeds; the authors state the gain came largely from serializing and claim no wall-clock speedup

## History
- 2026-11-17 b84: created from Claim Plane
- 2026-11-17 f-b84: attached as evidence+ to fan-out-only-for-separable-work in place of b84's Implementations line there (verifier b84, log 12820)
- 2026-11-17 b105: Sources line from the Claim Plane repo study
- 2026-11-17 b105: conflicts line added; the preliminary six-pair check had admission above always-serial
- 2026-11-17 f-b105: conflicts line removed (verifier b105, log 15050): in the six-pair check both arms serialized all pairs, so its 2-pair gap on one seed does not contradict this finding
