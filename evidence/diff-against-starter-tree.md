---
name: Enforce file boundaries by diffing against the starter tree
kind: technique
attached_to:
  - {to: passing-code-still-erodes, as: technique}
---
Diff the agent's output tree against the starter tree, with allowlists for files it may create, delete and modify, and fail any change outside them.

## Sources
- notes/items/arxiv-org-abs-2603-27745.md: NITR baseline_diff_module.py

## History
- 2026-11-16 b26: created from NITR
