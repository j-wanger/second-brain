---
name: Score an oracle by the share of object fields it reads
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
State field coverage: count the fields, and loop-traversed iterable fields, that any statement reachable from an oracle reads, over all reachable fields, and name the unread ones. About 6 s per assertion against more than 300 h of mutation analysis.

## Sources
- notes/items/arxiv-org-abs-2510-03071.md: Molina, Gorla and Aguirre, static, Java only; return values and stateless classes score 0%; static and dynamic variants agreed exactly in 40% of cases; the paper's cost totals do not fully reconcile

## History
- 2026-11-17 b79: created from the State Field Coverage paper
