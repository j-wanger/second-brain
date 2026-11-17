---
name: Pass the platform in to test Windows path logic anywhere
kind: technique
attached_to:
  - {to: pass-on-one-platform-not-another, as: technique}
---
Take the platform as a parameter and pick path.win32 or path.posix from it, so Windows path-logic cases (second drive, network share, drive-letter case) run on macOS and Linux as a fast check.

## Sources
- notes/items/gh-eslint-rewrite-pull-59.md: ESLint picked the library from the input path's shape, which forced several default changes; the note prefers an injected platform value; covers pure path logic, not filesystem behaviour

## History
- 2026-11-17 b77: created from ESLint rewrite PR 59
