---
name: A pull-request verification instrument failed its own calibration
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Scoring four build-verify pairs in pull requests, the instrument agreed with adjudicated labels 4%, 32%, 60% and 44% per pair against its own 80% bar; rater kappa was 0.154.

## Sources
- notes/items/arxiv-org-abs-2610-29143.md: Section 5; the first author built the instrument and adjudicated labels

## History
- 2026-11-16 b65: created from the VeeReview build-verify pairs paper
