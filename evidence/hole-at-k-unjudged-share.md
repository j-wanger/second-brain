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
