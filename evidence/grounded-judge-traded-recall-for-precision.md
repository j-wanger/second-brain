---
name: "A grounded judge pipeline had higher fail precision and lower recall than an earlier one"
status: dropped
kind: finding
attached_to:
  - {to: quote-bound-judgment, as: mixed}
---
Against an earlier pipeline that differed in several parts, fail precision rose from 23.5% to 41.4% and recall fell from 72.7% to 38.7%; the authors call the comparison descriptive.

## Sources
- notes/items/arxiv-org-abs-2607-03100.md: descriptive comparison: denominators and several parts differ; 31 positives from one run
- notes/items/arxiv-org-abs-2607-03100.md: one run of 17 scenarios, 765 rows: exact accuracy 45.6% against 3.3% for a weak naive browser-agent audit

## History
- 2026-11-16 b42: created from Flow-A11y
- 2026-11-16 b42: headline accuracy from the same source added
- 2026-11-16 f-b42: causal attribution removed (verifier b42, log 5917): the authors call the comparison descriptive, with several parts changed; attachments left as they were, since the verifier's "context" line on quote-bound-judgment does not fit its 250-word cap
- 2026-11-16 f-fix-b43: dropped (verifier fix-b43, log 6881, applying verifier b42 log 5917): a descriptive comparison is neither evidence+ nor evidence- on quote-bound-judgment; held as a context line there (the 10th, uncounted)
- 2026-11-18 x: attached both for and against quote-bound-judgment; now one mixed attachment (owner ruling: mixed type)
