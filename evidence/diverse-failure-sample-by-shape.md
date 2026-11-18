---
name: Pick shown failures by how different their inputs look
kind: technique
attached_to:
  - {to: reflect-only-on-fixable-failures, as: technique}
---
Choose the failures to show the proposer without labels: take the first failure, then repeatedly add the one whose input shape (digits mapped to one symbol, letter runs to another) is farthest by edit distance from those already picked.

## Sources
- sources/repos/shangliy__lineage-is-memory.md: benchmarks/evolution/anchoring.py, the diverse operator; needs only the failing inputs

## History
- 2026-11-18 b155: created from the lineage-is-memory repo study
