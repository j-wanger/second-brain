---
name: Many claimed benchmark wins sit below what the test can detect
aliases: [underpowered comparisons, minimum detectable effect]
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
Leave-one-out estimates suggest only 46% of claimed GLUE wins would have reached significance; on WNLI, MRPC and SST-2, typical claimed gains sit below the minimum detectable effect at 80% power.

## Sources
- notes/items/arxiv-org-abs-2010-06595.md: Card et al. (EMNLP 2020), Section 3.3 and Table 2; NLP classifiers on fixed test sets, not agents

## History
- 2026-11-16 b7: created from With Little Power Comes Great Responsibility
