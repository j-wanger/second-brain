---
name: Unregularized search scored higher in-sample and lower out of distribution
kind: finding
attached_to:
  - {to: regularize-search-moves, as: evidence+}
  - {to: holdout-matches-the-claim, as: evidence+}
---
In one workspace domain, unregularized harness search reached 92.8 on the evolve set but 40.3 out of distribution, against 90.5 and 43.6 for regularized search, at 3.80M versus 2.42M tokens per trial.

## Sources
- notes/items/gh-google-research-rrsi.md: Table 2: 4 arms, one domain, apparently single runs; mechanisms not ablated one by one; text and table disagree on the sign of one effect

## History
- 2026-11-16 b21: created from RRSI
