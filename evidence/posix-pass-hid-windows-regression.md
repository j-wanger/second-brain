---
name: A parallel-cleanup test passed on POSIX and flaked only on Windows
kind: finding
attached_to:
  - {to: pass-on-one-platform-not-another, as: evidence+}
---
Vitest's guarding test, 4 CLI processes clearing 1,000 stale cache files, passes on POSIX, so a cleanup regression showed only as a Windows flake, failing 3 of 10 runs there.

## Sources
- notes/items/gh-vitest-dev-vitest-issues-11901.md: test/e2e/test/fs-module-cache-resiliency.test.ts; Windows rate from one reporter

## History
- 2026-11-17 b78: created from Vitest issue 11901
