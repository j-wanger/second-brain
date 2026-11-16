---
name: A secret scan that could not run reported no leaks
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
When the underlying git log failed on a bad range, a secret scanner printed "no leaks found" and exited 0, so a hook built on it passed a scan that never ran.

## Sources
- notes/items/gh-gitleaks-gitleaks-issues-2218.md: PR #2252, issue #1464; read in code

## History
- 2026-11-16 b36: created from gitleaks #2218
