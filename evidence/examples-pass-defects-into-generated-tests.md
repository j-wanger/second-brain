---
name: "Models copied a flaky assertion from example tests into most outputs"
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
A coin-flip assertion planted in example tests appeared in 69% (GPT-4o) and 78% (Mistral) of generated HANA tests and 42% and 58% of MySQL tests: defects in context examples get copied.

## Sources
- notes/items/arxiv-org-abs-2601-08998.md: RQ3; higher HANA rate attributed to closed code, untested

## History
- 2026-11-16 b55: created, from the DBMS generated-test flakiness note
