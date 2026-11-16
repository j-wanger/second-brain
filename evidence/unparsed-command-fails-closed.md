---
name: Mark unparsed commands opaque and fail closed
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Split each shell command into file and network operands with a per-program grammar; anything the grammar cannot parse is marked opaque and fails closed.

## Sources
- notes/items/arxiv-org-abs-2609-11028.md: sec 4.4; the grader's own crash, timeout, malformed output, skipped execution and unknown events must also fail closed (dimension I5)

## History
- 2026-11-16 b18: created from BenchShield
