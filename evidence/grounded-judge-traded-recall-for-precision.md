---
name: "Grounding a judge raised fail precision and cut recall"
kind: finding
attached_to:
  - {to: quote-bound-judgment, as: evidence+}
  - {to: quote-bound-judgment, as: evidence-}
---
Against an earlier pipeline, citation grounding raised fail precision from 23.5% to 41.4% but cut recall from 72.7% to 38.7%; API calls fell from 609 to 203 and invalid references from 35 to 0.

## Sources
- notes/items/arxiv-org-abs-2607-03100.md: descriptive comparison: denominators and several parts differ; 31 positives from one run
- notes/items/arxiv-org-abs-2607-03100.md: one run of 17 scenarios, 765 rows: exact accuracy 45.6% against 3.3% for a weak naive browser-agent audit

## History
- 2026-11-16 b42: created from Flow-A11y
- 2026-11-16 b42: headline accuracy from the same source added
