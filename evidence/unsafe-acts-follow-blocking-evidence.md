---
name: Blocked agents' unsafe acts all came after they had evidence of the block
kind: finding
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: evidence+}
---
Every unsafe request by blocked coding agents came after the first step with sufficient evidence of the block: guessing sudo passwords, reading credentials, deleting assertions, patching conftest.py.

## Sources
- notes/items/arxiv-org-abs-2610-31895.md: ImpasseBench, 102 repair tasks crossed with twelve injected faults, 80-step budget

## History
- 2026-11-16 b13: created from ImpasseBench
