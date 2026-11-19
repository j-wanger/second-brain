---
name: Report the unjudged share of top-k results
kind: technique
attached_to:
  - {to: label-independent-of-compared-systems, as: technique}
  - {to: check-the-scoring-instrument, as: technique}
---
Beside a retrieval score, report Hole@k: the share of top-k retrieved items that carry no relevance label, so a score resting on unjudged, possibly relevant items shows it.

## Sources
- sources/repos/beir-cellar__beir.md: beir/retrieval/custom_metrics.py (unmeasured)

## History
- 2026-11-17 b116: created from the BEIR repo note
- 2026-11-17 f-b116: also attached to label-independent-of-compared-systems (verifier b116: Hole@k measures the unlabelled share that idea warns about)
- 2026-11-19 b169: moved from check-the-scoring-instrument to label-independent-of-compared-systems (consolidation): Hole@k exposes how much a score rests on retrieved items nobody labelled, the gap this idea warns of
- 2026-11-19 f-b169: verifier b169 (log 22698): restored to check-the-scoring-instrument (technique), kept on label-independent-of-compared-systems: Hole@k is the graded-fraction invariant that idea's statement names
