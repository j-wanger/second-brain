---
name: Pooling three models' test suites added 4.5 points
kind: finding
attached_to:
  - {to: union-of-checkers-catches-more, as: evidence-}
---
Pooling the test suites three models wrote by the same method from the same spec added only 4.5 points of mutation score; a second designer of the same kind adds little.

## Sources
- notes/items/arxiv-org-abs-2610-13065.md: section 3; the union gain is real but small when only the model differs
- conflicts with: union-of-sampled-suites

## History
- 2026-11-16 b34: created from the TestSuiteBench paper
- 2026-11-16 b56: conflicts line added for union-of-sampled-suites (Testuary); statement unchanged
