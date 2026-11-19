---
name: Predictive test selection halved machine cost at high change recall
kind: finding
attached_to:
  - {to: validate-test-selection-against-full-suite, as: evidence+}
---
At test recall above 0.95, change recall above 0.999 and selection rate below 0.33, predictive selection cut machine cost twofold; the top two tests alone caught 70% of faulty changes.

## Sources
- notes/items/arxiv-org-abs-1810-05286.md: Fig. 7; acceptable only because a later stage running every test caught misses cheaply; a Java replication matched the ranking result but feared overfitting

## History
- 2026-11-16 b32: created from Predictive Test Selection
- 2026-11-19 b170: moved from cost-beside-accuracy to validate-test-selection-against-full-suite (consolidation): member of the new idea validate-test-selection-against-full-suite: measured recall and saving, acceptable because a later stage ran every test
