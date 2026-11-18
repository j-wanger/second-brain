---
name: "Pinning constraints by type cost beliefs"
kind: finding
attached_to:
  - {to: learn-the-context-policy, as: evidence+}
  - {to: type-memory-by-distortion-tolerance, as: evidence-}
---
At compaction ratio 0.5, fixed type budgets kept constraints at 1.0 but beliefs at only 0.4933, while two model compactors kept beliefs at 0.7008 and 0.7574 and constraints at 0.5304 and 0.4468.

## Sources
- sources/repos/searchsim-org__cikm26-knowledge-triage.md: results/compression_curves.json; 20 configs; lexical per-type preservation checks; the belief cost is absent from the README headline table

## History
- 2026-11-18 b154: created from the knowledge-triage repo study; a fixed policy wins on one type and loses on another
- 2026-11-18 b154: also attached to type-memory-by-distortion-tolerance as evidence-
- 2026-11-18 f-b154: verifier b154 (log 20520): the only constraint result here is the typed compactor's 1.0, which the source says holds by construction, and the measured part is the belief cost of pinning, so nothing supports persist-state-before-context-loss; that evidence+ removed; statement unchanged
