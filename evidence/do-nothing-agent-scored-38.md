---
name: A do-nothing agent scored 38% on tau-bench
kind: finding
attached_to:
  - {to: obligations-before-prohibitions, as: evidence+}
  - {to: check-the-scoring-instrument, as: evidence+}
---
On tau-bench a do-nothing agent scored 38%, because impossible tasks pass when the state is unchanged; an agent dumping the database scored 40% through substring match.

## Sources
- notes/items/arxiv-org-abs-2507-02825.md: ABC, reproduced with a patch under benchmarks/tau-bench

## History
- 2026-11-16 b26: created from the ABC checklist paper
