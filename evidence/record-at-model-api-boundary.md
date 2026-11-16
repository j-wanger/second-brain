---
name: Record memory as delivered at the model API, with placement proofs
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
Record what the model actually received with a pass-through recorder at the model-API boundary, tag each memory entry placed in a request with a placement proof, and drop episodes failing proof checks before any judging.

## Sources
- notes/items/arxiv-org-abs-2611-01718.md: Sec 3.2, A.1; catches text a harness inserts but never saves

## History
- 2026-11-16 b30: created from MemUse
