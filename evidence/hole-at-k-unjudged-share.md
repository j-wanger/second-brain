---
name: Report the unjudged share of top-k results
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Beside a retrieval score, report Hole@k: the share of top-k retrieved items that carry no relevance label, so a score resting on unjudged, possibly relevant items shows it.

## Sources
- sources/repos/beir-cellar__beir.md: beir/retrieval/custom_metrics.py (unmeasured)

## History
- 2026-11-17 b116: created from the BEIR repo note
