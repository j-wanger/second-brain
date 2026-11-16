---
name: Admit a planted item only if it needs what it tests
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Admit a test item only if the run without the tested ingredient fails it, the reference solution passes, the oracle is hidden, and the prompt does not leak the answer.

## Sources
- notes/items/arxiv-org-abs-2608-20664.md: validate_trap.py: the no-memory run must fail the scored session

## History
- 2026-11-16 b18: created from DreamBench-SWE
