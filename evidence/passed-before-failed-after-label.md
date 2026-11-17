---
name: Label a red at a commit that already passed before merge as its own class
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
When a commit fails after merge though the same commit passed before merge, label it as its own class and record it per test file; those files are the place-dependent tests to fix in source.

## Sources
- notes/items/blog-exe-dev-replace-your-ci.md: proposed by the note; a lookup in records CI already uploads, about 20 lines (estimate)

## History
- 2026-11-16 b64: created from the exe.dev merge-queue post and the note's CI records
