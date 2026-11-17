---
name: Every fact in an agent's map carries evidence and a fail-fast validator
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Each node in a map handed to an agent carries evidence (a file:line or build call stack); a node without it is invalid. A fail-fast validator checks missing files, broken references, cycles and duplicate ids; any error blocks the write.

## Sources
- notes/items/arxiv-org-abs-2601-10112.md: RIG core/schemas.py and core/rig_validator.py

## History
- 2026-11-17 b74: created from RIG (2601.10112)
