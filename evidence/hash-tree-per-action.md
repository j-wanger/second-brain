---
name: Find the first real change by hashing files around each action
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Before and after every executed action, hash every source file; the first nonempty diff marks the first durable change, whatever the tool call looked like.

## Sources
- notes/items/arxiv-org-abs-2610-35992.md: SHA-256 map of every .py file; blind to non-Python files, writes reverted within one action, symlinks and unlogged concurrent writers

## History
- 2026-11-16 b19: created from the guidance-timing audit
