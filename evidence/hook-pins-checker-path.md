---
name: Write the checker's absolute path into the hook at install
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Write the checker's absolute path into the pre-push hook at install time, so repository content cannot swap the checker, and have it read the pushed revision through a temporary index rather than a worktree.

## Sources
- notes/items/gh-mictx-spec-harness.md: hooks/pre-push and scripts/check_all_spec_packages.py (read-tree plus checkout-index)

## History
- 2026-11-16 b37: created from spec-harness
