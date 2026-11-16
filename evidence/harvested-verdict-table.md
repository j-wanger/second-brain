---
name: Replay a harvested verdict table instead of many small tests
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Harvest the inputs scattered across a guard's old tests into one table, 6,983 commands each with an expected verdict for every place and mode, and replay it in batches with a few named anchors.

## Sources
- notes/items/gh-kenryu42-cc-safety-net.md: tests/fixtures/gate/harvested-verdicts.jsonl, replayed 250 per test

## History
- 2026-11-16 b37: created from CC Safety Net
