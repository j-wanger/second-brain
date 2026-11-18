---
name: Renaming a memory rewrites every reference to it
kind: technique
attached_to:
  - {to: propagate-invalidation, as: technique}
---
When a memory is renamed, rewrite every reference to its old name in all writable memories; references in read-only memories are left and reported as stale by an integrity check.

## Sources
- sources/repos/oraios__serena.md: src/serena/memories/memory_manager.py (unmeasured)

## History
- 2026-11-18 b147: created from the Serena repo study
