---
name: Route between context reducers by token budget, failing closed
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Use the precise reducer's output if it fits the token budget, else a second reducer only if its input was not truncated and its output fits, else a bounded tail; a candidate of unknown size never passes the gate.

## Sources
- sources/repos/eyuansu62__LogDx.md: hybrid-grep-120k-rtk-tail-v3 config and run_hybrid_baseline.py, budget 120000 tokens

## History
- 2026-11-17 b124: created from the LogDx repo study
