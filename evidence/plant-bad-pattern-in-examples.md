---
name: "Plant a known bad pattern in examples and count copies"
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Measure defect transfer by planting a known bad pattern, such as a coin-flip assertion, in the example tests shown before generation and counting how often generated tests carry it.

## Sources
- notes/items/arxiv-org-abs-2601-08998.md: RQ3 injection

## History
- 2026-11-16 b55: created, from the DBMS generated-test flakiness note
