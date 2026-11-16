---
name: A check warns when it finds nothing to check
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
A boundary check warns when it finds no first-party imports at all, so a wrong source-root setting does not pass silently.

## Sources
- notes/items/gh-tach-org-tach.md: src/commands/check/check_internal.rs; a warning, not a failure

## History
- 2026-11-16 b38: created from tach
