---
name: Refuse any editable file carrying grader verdicts
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
A deterministic check refuses any harness file or evidence folder that contains grader-verdict strings, so benchmark scores cannot leak back into what the editor reads or writes.

## Sources
- notes/items/arxiv-org-abs-2610-14224.md: assert_tree_has_no_grader_verdicts, assert_no_leak_paths in harness2/core/context.py

## History
- 2026-11-16 b30: created from Harness^2
