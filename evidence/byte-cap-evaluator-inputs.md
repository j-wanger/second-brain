---
name: Cap evaluator inputs by bytes, both per example and per batch
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Drop evaluator examples whose exact JSON size exceeds a preregistered byte cap, and pack items into batches bounded by both item count and payload bytes, deterministically.

## Sources
- sources/repos/DreamFallenFlowers__OpenRQGM.md: examples/paper_coding/run.py context_eligible_rows and batch packing; read, not run

## History
- 2026-11-17 b92: created from the OpenRQGM repo study
