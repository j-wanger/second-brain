---
name: Map each cleanup failure code to its cause
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Group failed deletes by error code, since each points at a different cause and remedy: EBUSY after the test exits points at a surviving child, EPERM at a read-only file, ENOTEMPTY at delete-pending entries.

## Sources
- notes/items/gh-isaacs-rimraf.md: rimraf sends EPERM to a chmod-and-retry-once remedy and ENOTEMPTY to move-remove, never to the busy retry
- notes/items/gh-vitest-dev-vitest-issues-11901.md: a reporter turned a 3-in-10 Windows cleanup flake into a diagnosis by counting EPERM, ENOENT and ENOTEMPTY per code branch

## History
- 2026-11-16 b37: created from rimraf
- 2026-11-17 b78: Sources line from Vitest issue 11901
