---
name: "Repair broken generated tests with rules first, then bounded model rounds"
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Fix broken generated tests with deterministic fix rules first, then a bounded number of model repair rounds, then drop what still fails to compile.

## Sources
- notes/items/arxiv-org-abs-2602-08146.md: Sec 3.2, 6 rules then up to 10 LLM rounds

## History
- 2026-11-16 b55: created, from the AdverTest paper note
