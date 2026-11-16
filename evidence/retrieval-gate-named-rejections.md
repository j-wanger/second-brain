---
name: Gate retrieved memories by rule, naming the reason for each rejection
kind: technique
attached_to:
  - {to: memory-fit-for-use, as: technique}
---
Before ranking, reject a memory with a named reason if it is inactive or expired, out of repo, file, symbol or task scope, has an active superseder, is over a risk or staleness threshold, or lacks grounded provenance.

## Sources
- notes/items/arxiv-org-abs-2608-20664.md: retrieval.py hard_gates; the paper could not isolate any operator's effect, and its typed pipeline did not beat a verbatim store

## History
- 2026-11-16 b18: created from DreamBench-SWE
