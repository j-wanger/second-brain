---
name: Predictive test selection halved machine cost at high change recall
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
At test recall above 0.95, change recall above 0.999 and selection rate below 0.33, predictive selection cut machine cost twofold; the top two tests alone caught 70% of faulty changes.

## Sources
- notes/items/arxiv-org-abs-1810-05286.md: Fig. 7; acceptable only because a later stage running every test caught misses cheaply; a Java replication matched the ranking result but feared overfitting

## History
- 2026-11-16 b32: created from Predictive Test Selection
