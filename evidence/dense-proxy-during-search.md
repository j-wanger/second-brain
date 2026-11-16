---
merged_into: search-on-denser-proxy
name: Search on a denser proxy, score the strict metric at the end
aliases: [training signal vs promotion metric]
kind: technique
attached_to:
  - {to: search-from-an-archive, as: technique}
---
When the strict metric is too sparse to reward small changes, optimise a denser proxy during search and score the strict metric only at the end.

## Sources
- notes/items/arxiv-org-abs-2610-12289.md: TestHelix optimised the fail-then-pass rate during search because joint success was too sparse, and scored joint success only at the end

## History
- 2026-11-16 b7: created from TestPrism (TestHelix)
2026-11-16 f-b7: promoted to the idea search-on-denser-proxy (verifier b7: wrong kind, and search-from-an-archive is about parents, not the metric)
