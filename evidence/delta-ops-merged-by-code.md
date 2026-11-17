---
name: The model emits small delta operations; code merges them
kind: technique
attached_to:
  - {to: append-only-memory, as: technique}
---
A curator model emits a small JSON list of delta operations, and deterministic code merges them into an itemized context, appending new bullets to their section with fresh IDs; no model rewrites the whole context.

## Sources
- notes/items/arxiv-org-abs-2510-04618.md: ACE playbook_utils.py apply_curator_operations; only ADD is implemented in the released code
- sources/repos/ace-agent__ace.md: a second ACE repo study; the curator prompt forbids regenerating the playbook and code ignores proposal types other than ADD, though the README claims de-duplication and pruning

## History
- 2026-11-16 b29: created from ACE
- 2026-11-17 b110: Sources line from the ACE repo study
