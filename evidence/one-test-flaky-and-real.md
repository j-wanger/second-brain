---
name: One test produced both flaky and real failures
kind: finding
attached_to:
  - {to: exceptions-retire-by-check, as: evidence+}
---
In an industrial failure history, one test produced both flaky and real failures, so marking a whole test or file flaky would excuse a real failure in it.

## Sources
- notes/items/arxiv-org-abs-2310-06298.md: Figure 2; the second clause is the note's reading

## History
- 2026-11-16 b41: created from the SAP HANA flaky-symptom matching paper
