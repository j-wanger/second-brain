---
name: "Plant a known bad pattern in examples and count copies"
kind: technique
attached_to:
  - {to: examples-obey-their-rules, as: technique}
---
Measure defect transfer by planting a known bad pattern, such as a coin-flip assertion, in the example tests shown before generation and counting how often generated tests carry it.

## Sources
- notes/items/arxiv-org-abs-2601-08998.md: RQ3 injection

## History
- 2026-11-16 b55: created, from the DBMS generated-test flakiness note
- 2026-11-19 b169: moved from keep-loaded-context-small to examples-obey-their-rules (consolidation): measures how far a bad pattern in example tests is copied into generated tests, a direct probe of examples teaching their own flaws
