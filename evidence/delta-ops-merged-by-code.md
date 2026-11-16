---
name: The model emits small delta operations; code merges them
kind: technique
attached_to:
  - {to: append-only-memory, as: technique}
---
A curator model emits a small JSON list of delta operations, and deterministic code merges them into an itemized context, appending new bullets to their section with fresh IDs; no model rewrites the whole context.

## Sources
- notes/items/arxiv-org-abs-2510-04618.md: ACE playbook_utils.py apply_curator_operations; only ADD is implemented in the released code

## History
- 2026-11-16 b29: created from ACE
