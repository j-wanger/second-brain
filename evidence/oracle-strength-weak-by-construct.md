---
name: Generated assertions were weakest on collections, exceptions and object fields
kind: finding
attached_to:
  - {to: behaviour-coverage-against-intent, as: evidence+}
---
When return values or thrown exception types were mutated, generated assertions caught collections 0.710, exceptions 0.625 and object fields replaced by a default-constructed object only 0.325.

## Sources
- notes/items/arxiv-org-abs-2610-32548.md: section 4.5 and 6; only assertion failures count as kills

## History
- 2026-11-16 b56: created from ObligBench
